/* SPDX-License-Identifier: BSD-3-Clause
 * Copyright(c) 2010-2017 Intel Corporation
 */

#include "utils.h"
#include <stdlib.h>
#include <inttypes.h>
#include <unistd.h>
#include <signal.h>
#include <getopt.h>

#include <rte_eal.h>
#include <rte_ethdev.h>
#include <rte_cycles.h>
#include <rte_malloc.h>
#include <rte_debug.h>
#include <rte_prefetch.h>
#include <rte_distributor.h>
#include <rte_pause.h>
#include <rte_power.h>
#include <rte_log.h>

#include <pcap.h>
#include <stdio.h>
#include <ifaddrs.h>
#include <arpa/inet.h>
#include <net/if.h>
#include <string.h>
#include <cjson/cJSON.h>

#define RX_RING_SIZE 1024
#define TX_RING_SIZE 4096
#define NUM_MBUFS 65536
#define MBUF_CACHE_SIZE 256
#define MAX_NUM_INPUTFILE               3
#define SNAPSHOT_CACHE_RING_SIZE        (1 << 2)   // 2^2, it must be a power of two
#define NUM_ELT_IN_PKT_MEM_POOL         SNAPSHOT_CACHE_RING_SIZE
#define SNAPSHOT_DATA_SIZE              (SNAPSHOT_SIZE * RTE_ETHER_MAX_LEN)
#define PKT_MEM_POOL_NAME_PREFIX        "PKT_MEM_POOL_"
#define CACHE_RING_NAME_PREFIX          "PKT_CACHE_RING_"
#define NUM_BYTES_IN_GB     (1024 * 1024 * 1024UL)
#define RTE_LOGTYPE_REPLAY  RTE_LOGTYPE_USER1

#define ANSI_COLOR_RED     "\x1b[31m"
#define ANSI_COLOR_GREEN   "\x1b[32m"
#define ANSI_COLOR_YELLOW  "\x1b[33m"
#define ANSI_COLOR_BLUE    "\x1b[34m"
#define ANSI_COLOR_MAGENTA "\x1b[35m"
#define ANSI_COLOR_CYAN    "\x1b[36m"
#define ANSI_COLOR_RESET   "\x1b[0m"

/* mask of enabled ports */
static uint32_t enabled_port_mask;
static volatile bool quit_signal = false;
static bool enable_lcore_rx_distributor;
static char *filenames[MAX_NUM_INPUTFILE];
static uint8_t num_files = 0;
static uint8_t num_workers;
static volatile bool is_ready[MAX_NUM_INPUTFILE];
static volatile bool is_cache_end[MAX_NUM_INPUTFILE];
static char ipAddr[INET_ADDRSTRLEN];
static char control_ip[64];
static char *ip_port = "10.163.233.56:5555";

typedef struct packet_cache_s {
    struct pcap_pkthdr pkthdr;
    uint8_t *pktdata;
    uint16_t segIndex;
    uint16_t sfn;
    uint16_t txBeamIndex;
    uint16_t pulseIndex;
    uint16_t pulseSymIndex;
    uint16_t antIndex;
} packet_cache_t;

typedef struct snapshot_packet_cache_s {
    // struct rte_mbuf *packets[SNAPSHOT_SIZE] __rte_cache_aligned;
    packet_cache_t **packets;
    int index;
    int firstAllocSfn;
    int snapshot_counter;
    struct snapshot_packet_cache_s *next;
} snapshot_packet_cache_t __rte_cache_aligned;

static volatile struct app_stats {
    struct {
        uint64_t rx_pkts;
        uint64_t returned_pkts;
        uint64_t enqueued_pkts;
        uint64_t enqdrop_pkts;
    } rx __rte_cache_aligned;
    int pad1 __rte_cache_aligned;

    struct {
        uint64_t in_pkts;
        uint64_t ret_pkts;
        uint64_t sent_pkts;
        uint64_t enqdrop_pkts;
    } dist __rte_cache_aligned;
    int pad2 __rte_cache_aligned;

    struct {
        uint64_t dequeue_pkts;
        uint64_t tx_pkts;
        uint64_t enqdrop_pkts;
    } tx __rte_cache_aligned;
    int pad3 __rte_cache_aligned;

    uint64_t worker_pkts[64] __rte_cache_aligned;

    int pad4 __rte_cache_aligned;

    uint64_t worker_bursts[64][8] __rte_cache_aligned;

    int pad5 __rte_cache_aligned;

    uint64_t port_rx_pkts[64] __rte_cache_aligned;
    uint64_t port_tx_pkts[64] __rte_cache_aligned;
    uint64_t port_tx_drop_pkts[64] __rte_cache_aligned;
} app_stats;

struct app_stats prev_app_stats;

static const struct rte_eth_conf port_conf_default = {
    .rxmode = {
        .mq_mode = RTE_ETH_MQ_RX_RSS,
    },
    .txmode = {
        .mq_mode = RTE_ETH_MQ_TX_NONE,
    },
    .rx_adv_conf = {
        .rss_conf = {
            .rss_hf = RTE_ETH_RSS_IP | RTE_ETH_RSS_UDP |
                RTE_ETH_RSS_TCP | RTE_ETH_RSS_SCTP,
        }
    },
};


/*
 * Initialises a given port using global settings and with the rx buffers
 * coming from the mbuf_pool passed as parameter
 */
static inline int
port_init(uint16_t port, struct rte_mempool *mbuf_pool)
{
    struct rte_eth_conf port_conf = port_conf_default;
    const uint16_t rxRings = 1, txRings = 1;
    int retval;
    uint16_t q;
    uint16_t nb_rxd = RX_RING_SIZE;
    uint16_t nb_txd = TX_RING_SIZE;
    struct rte_eth_dev_info dev_info;
    struct rte_eth_txconf txconf;

    if (!rte_eth_dev_is_valid_port(port))
        return -1;

    retval = rte_eth_dev_info_get(port, &dev_info);
    if (retval != 0) {
        printf("Error during getting device (port %u) info: %s\n",
                port, strerror(-retval));
        return retval;
    }

    if (dev_info.tx_offload_capa & RTE_ETH_TX_OFFLOAD_MBUF_FAST_FREE)
        port_conf.txmode.offloads |=
            RTE_ETH_TX_OFFLOAD_MBUF_FAST_FREE;

    port_conf.rx_adv_conf.rss_conf.rss_hf &=
        dev_info.flow_type_rss_offloads;
    if (port_conf.rx_adv_conf.rss_conf.rss_hf !=
        port_conf_default.rx_adv_conf.rss_conf.rss_hf) {
        printf("Port %u modified RSS hash function based on hardware support,"
               "requested:%#"PRIx64" configured:%#"PRIx64"\n",
               port,
               port_conf_default.rx_adv_conf.rss_conf.rss_hf,
               port_conf.rx_adv_conf.rss_conf.rss_hf);
    }

    retval = rte_eth_dev_configure(port, rxRings, txRings, &port_conf);
    if (retval != 0)
        return retval;

    retval = rte_eth_dev_adjust_nb_rx_tx_desc(port, &nb_rxd, &nb_txd);
    if (retval != 0)
        return retval;

    for (q = 0; q < rxRings; q++) {
        retval = rte_eth_rx_queue_setup(port, q, nb_rxd,
                        rte_eth_dev_socket_id(port),
                        NULL, mbuf_pool);
        if (retval < 0)
            return retval;
    }

    txconf = dev_info.default_txconf;
    txconf.offloads = port_conf.txmode.offloads;
    for (q = 0; q < txRings; q++) {
        retval = rte_eth_tx_queue_setup(port, q, nb_txd,
                        rte_eth_dev_socket_id(port),
                        &txconf);
        if (retval < 0)
            return retval;
    }

    retval = rte_eth_dev_start(port);
    if (retval < 0)
        return retval;

    struct rte_eth_link link;
    do {
        retval = rte_eth_link_get_nowait(port, &link);
        if (retval < 0) {
            printf("Failed link get (port %u): %s\n",
                port, rte_strerror(-retval));
            return retval;
        } else if (link.link_status)
            break;

        printf("Waiting for Link up on port %"PRIu16"\n", port);
        sleep(1);
    } while (!link.link_status);

    if (!link.link_status) {
        printf("Link down on port %"PRIu16"\n", port);
        return 0;
    }

    struct rte_ether_addr addr;
    retval = rte_eth_macaddr_get(port, &addr);
    if (retval < 0) {
        printf("Failed to get MAC address (port %u): %s\n",
                port, rte_strerror(-retval));
        return retval;
    }

    printf("Port %u MAC: %02"PRIx8" %02"PRIx8" %02"PRIx8
            " %02"PRIx8" %02"PRIx8" %02"PRIx8"\n",
            port, RTE_ETHER_ADDR_BYTES(&addr));

    retval = rte_eth_promiscuous_enable(port);
    if (retval != 0)
        return retval;

    return 0;
}

static inline int port_uninit(const uint16_t port)
{
    int ret;
    ret = rte_eth_dev_stop(port);
    if (ret < 0) {
        return ret;
    }

    ret = rte_eth_dev_close(port);
    if (ret < 0) {
        return ret;
    }

    return 0;
}

typedef struct{
    uint8_t worker_id;
    uint8_t port_id;
    struct rte_mempool *mbuf_pool;
    struct rte_mempool *pkt_mem_pool;
    struct rte_ring *pkt_cache_ring;
}lcore_sendingWorker_params_t;

typedef struct{
    uint8_t worker_id;
    uint8_t port_id;
    struct rte_mempool *pkt_mem_pool;
    struct rte_ring *pkt_cache_ring;
}lcore_cachingWorker_params_t;

static void
int_handler(int sig_num)
{
    printf("Exiting on signal %d\n", sig_num);
    /* set quit flag for rx thread to exit */
    quit_signal = true;
}

static void
print_stats(void)
{
    struct rte_eth_stats eth_stats;
    unsigned int i, j;

    RTE_ETH_FOREACH_DEV(i) {
        rte_eth_stats_get(i, &eth_stats);
        app_stats.port_rx_pkts[i] = eth_stats.ipackets;
        app_stats.port_tx_pkts[i] = eth_stats.opackets;
    }
#if 0
    printf("\n\nRX Thread:\n");
    RTE_ETH_FOREACH_DEV(i) {
        printf("Port %u Pktsin : %5.2f\n", i,
                (app_stats.port_rx_pkts[i] -
                prev_app_stats.port_rx_pkts[i])/1000000.0);
        prev_app_stats.port_rx_pkts[i] = app_stats.port_rx_pkts[i];
    }
    printf(" - Received:    %5.2f\n",
            (app_stats.rx.rx_pkts -
            prev_app_stats.rx.rx_pkts)/1000000.0);
    printf(" - Returned:    %5.2f\n",
            (app_stats.rx.returned_pkts -
            prev_app_stats.rx.returned_pkts)/1000000.0);
    printf(" - Enqueued:    %5.2f\n",
            (app_stats.rx.enqueued_pkts -
            prev_app_stats.rx.enqueued_pkts)/1000000.0);
    printf(" - Dropped:     %s%5.2f%s\n", ANSI_COLOR_RED,
            (app_stats.rx.enqdrop_pkts -
            prev_app_stats.rx.enqdrop_pkts)/1000000.0,
            ANSI_COLOR_RESET);

    if (!enable_lcore_rx_distributor) {
        printf("Distributor thread:\n");
        printf(" - In:          %5.2f\n",
                (app_stats.dist.in_pkts -
                prev_app_stats.dist.in_pkts)/1000000.0);
        printf(" - Returned:    %5.2f\n",
                (app_stats.dist.ret_pkts -
                prev_app_stats.dist.ret_pkts)/1000000.0);
        printf(" - Sent:        %5.2f\n",
                (app_stats.dist.sent_pkts -
                prev_app_stats.dist.sent_pkts)/1000000.0);
        printf(" - Dropped      %s%5.2f%s\n", ANSI_COLOR_RED,
                (app_stats.dist.enqdrop_pkts -
                prev_app_stats.dist.enqdrop_pkts)/1000000.0,
                ANSI_COLOR_RESET);
    }
#endif
    printf("TX thread:\n");
    printf(" - Dequeued:    %5.2f\n",
            (app_stats.tx.dequeue_pkts -
            prev_app_stats.tx.dequeue_pkts)/1000000.0);
    RTE_ETH_FOREACH_DEV(i) {
        // printf("Port %u Pktsout: %5.2f\n",
        // 		i, (app_stats.port_tx_pkts[i] -
        // 		prev_app_stats.port_tx_pkts[i])/1000000.0);
        printf("Port %u Pktsout: %lu\n", i, app_stats.port_tx_pkts[i]);
        prev_app_stats.port_tx_pkts[i] = app_stats.port_tx_pkts[i];
    }
    // printf(" - Transmitted: %5.2f\n",
    // 		(app_stats.tx.tx_pkts -
    // 		prev_app_stats.tx.tx_pkts)/1000000.0);
    printf(" - Transmitted: %lu\n", app_stats.tx.tx_pkts);
    RTE_ETH_FOREACH_DEV(i) {
        printf("Port %u Pktsdrop: %lu\n", i, app_stats.port_tx_drop_pkts[i]);
    }
    printf(" - Dropped:     %s%5.2f%s\n", ANSI_COLOR_RED,
            (app_stats.tx.enqdrop_pkts -
            prev_app_stats.tx.enqdrop_pkts)/1000000.0,
            ANSI_COLOR_RESET);

    prev_app_stats.rx.rx_pkts = app_stats.rx.rx_pkts;
    prev_app_stats.rx.returned_pkts = app_stats.rx.returned_pkts;
    prev_app_stats.rx.enqueued_pkts = app_stats.rx.enqueued_pkts;
    prev_app_stats.rx.enqdrop_pkts = app_stats.rx.enqdrop_pkts;
    prev_app_stats.dist.in_pkts = app_stats.dist.in_pkts;
    prev_app_stats.dist.ret_pkts = app_stats.dist.ret_pkts;
    prev_app_stats.dist.sent_pkts = app_stats.dist.sent_pkts;
    prev_app_stats.dist.enqdrop_pkts = app_stats.dist.enqdrop_pkts;
    prev_app_stats.tx.dequeue_pkts = app_stats.tx.dequeue_pkts;
    prev_app_stats.tx.tx_pkts = app_stats.tx.tx_pkts;
    prev_app_stats.tx.enqdrop_pkts = app_stats.tx.enqdrop_pkts;

    for (i = 0; i < num_workers; i++) {
        printf("Worker %02u Pkts: %5.2f. Bursts(1-8): ", i,
                (app_stats.worker_pkts[i] -
                prev_app_stats.worker_pkts[i])/1000000.0);
        for (j = 0; j < 8; j++) {
            printf("%"PRIu64" ", app_stats.worker_bursts[i][j]);
            app_stats.worker_bursts[i][j] = 0;
        }
        printf("\n");
        prev_app_stats.worker_pkts[i] = app_stats.worker_pkts[i];
    }

    RTE_ETH_FOREACH_DEV(i)
    {
        rte_eth_stats_get(i, &eth_stats);
        printf("Port %u", i);
        printf(", eth_stats.ipackets %" PRIu64 "", eth_stats.ipackets);
        printf(", eth_stats.opackets %" PRIu64 "", eth_stats.opackets);
        printf(", eth_stats.imissed %" PRIu64 "", eth_stats.imissed);
        printf(", eth_stats.ierrors %" PRIu64 "", eth_stats.ierrors);		/**< Total number of erroneous received packets. */
        printf(", eth_stats.oerrors %" PRIu64 "", eth_stats.oerrors);		/**< Total number of failed transmitted packets. */
        printf(", eth_stats.rx_nombuf %" PRIu64 "\n", eth_stats.rx_nombuf); /**< Total number of Rx mbuf allocation failures. */
    }
}


void getIpV4(char *ipstr) {
    struct ifaddrs *ifaddr, *ifa;

    if (getifaddrs(&ifaddr) == -1) {
        perror("getifaddrs failed");
        return ;
    }

    for (ifa = ifaddr; ifa != NULL; ifa = ifa->ifa_next) {
        if (!ifa->ifa_addr || ifa->ifa_addr->sa_family != AF_INET)
            continue;

        struct sockaddr_in *addr = (struct sockaddr_in *)ifa->ifa_addr;
        if (strcmp(ifa->ifa_name, "lo") != 0 &&
            strcmp(ifa->ifa_name, "docker0") != 0 &&
            (ifa->ifa_flags & IFF_UP)) {
            inet_ntop(AF_INET, &addr->sin_addr, ipstr, INET_ADDRSTRLEN);
            printf("Interface: %s\n", ifa->ifa_name);
            printf("IP Address: %s\n", ipstr);
            break;
        }
    }
    freeifaddrs(ifaddr);
}

int read_zmq_config(char *file_path, char *ip, int *port) {
    printf("file_path:%s\n",file_path);
    FILE *fp = fopen(file_path, "r");
    if (!fp) return -1;

    fseek(fp, 0, SEEK_END);
    long len = ftell(fp);
    fseek(fp, 0, SEEK_SET);
    char *json_str = malloc(len + 1);
    fread(json_str, 1, len, fp);
    fclose(fp);
    json_str[len] = '\0';

    cJSON *root = cJSON_Parse(json_str);
    if (!root) {
        printf("JSON parse error: %s\n", cJSON_GetErrorPtr());
        free(json_str);
        return 1;
    }
    cJSON *control = cJSON_GetObjectItemCaseSensitive(root, "control_node");
    if (!control || !cJSON_IsObject(control)) {
        fprintf(stderr, "no control object\n");
        cJSON_Delete(root);
        free(json_str);
        return 1;
    }
    cJSON *ip_t = cJSON_GetObjectItemCaseSensitive(control, "host");
    cJSON *port_t = cJSON_GetObjectItemCaseSensitive(control, "port");
    printf("IP: %s\n", ip_t->valuestring);
    printf("Port: %d\n", port_t->valueint);
    strcpy(ip, ip_t->valuestring);
    *port = port_t->valueint;
    cJSON_Delete(root);
    free(json_str);
    return 0;
}

static int enqueue_snapshot_to_ring(struct rte_ring *pkt_cache_ring,
                                    uint8_t *snapshot_cache_data_p)
{
    int ret;
    while ((ret = rte_ring_enqueue(pkt_cache_ring, snapshot_cache_data_p)) < 0)
    {
        if (-ENOBUFS == ret)    // ring is full
        {
            usleep(1000);
            continue;
        }
        else
        {
            return -1;
        }
    }

    return 0;
}

static int dequeue_snapshot_to_ring(struct rte_ring *pkt_cache_ring,
                                    void **snapshot_cache_data_p)
{
    int ret;
    while ((ret = rte_ring_dequeue(pkt_cache_ring, snapshot_cache_data_p)) < 0)
    {
        if (-ENOENT == ret)     // ring is emtpy
        {
            usleep(1000);
            continue;
        }
        else
        {
            return -1;
        }
    }

    return 0;
}

// Cached snapshot data foramt
// | pkt_count |pkt0_length|      pkt0_data      | ... |pkt(n)_length|        pkt(n)_data       |
//     4Bytes      2Bytes     pkt0_length Bytes            2Bytes         pkt(n)_length Bytes
static int lcore_cachingWorker(void *arg) {
    if (NULL == arg) {
        RTE_LOG(ERR, REPLAY, "The param of %s is NULL\n", __FUNCTION__);
        return -1;
    }

    lcore_cachingWorker_params_t *caching_param_p = (lcore_cachingWorker_params_t *)arg;
    const uint8_t worker_id = caching_param_p->worker_id;
    const uint8_t port = caching_param_p->port_id;
    pcap_t *pcap_handle = NULL;
    char errbuf[PCAP_ERRBUF_SIZE];
    struct pcap_pkthdr pkthdr;
    const uint8_t *pktdata = NULL;
    int alloc_index = 0;
    uint32_t snapshot_count = 0;
    uint8_t *snapshot_cache_data_p = NULL;
    uint32_t *pkt_count_p = NULL;
    uint16_t *cached_pkt_len_p = NULL;
    uint8_t *cached_pkt_data_p = NULL;
    int ret;
    int lcore_ret = -1;
    bool pkt_is_found = false;
    uint32_t max_num_pkt_in_snapshot = 0;
    struct timespec start, end;
    long delta_time;

    RTE_LOG(INFO, REPLAY, "Starting thread %s as worker %u, lcore %u, port %u\n",
            __FUNCTION__, worker_id, rte_lcore_id(), port);

    pcap_handle = pcap_open_offline(filenames[port], errbuf);
    if (pcap_handle == NULL) {
        RTE_LOG(ERR, REPLAY, "%s Worker%u: can't open pcap file %s, error: %s\n",
                __FUNCTION__, worker_id, filenames[port], errbuf);
        return -1;
    }

    clock_gettime(CLOCK_MONOTONIC, &start);
    while (!quit_signal) {
        pktdata = pcap_next(pcap_handle, &pkthdr);  // read a frame
        if (NULL == pktdata) {
            FILE *fp = pcap_file(pcap_handle);
            if (fp != NULL && feof(fp)) {
                RTE_LOG(INFO, REPLAY, "%s Worker%u: Reached the end of file %s\n",
                        __FUNCTION__, worker_id, filenames[port]);

                if ((pkt_count_p != NULL) && *pkt_count_p > 0) {
                    ret = enqueue_snapshot_to_ring(caching_param_p->pkt_cache_ring, snapshot_cache_data_p);
                    if (ret < 0) {
                        RTE_LOG(ERR, REPLAY, "%s Worker%u: Can't enqueue snapshot to the ring, errno:%d\n",
                                 __FUNCTION__, worker_id, ret);
                        goto __ERR_EXIT;
                    }
                }
            } else {
                RTE_LOG(ERR, REPLAY, "%s Worker%u: Error reading packet: %s\n",
                        __FUNCTION__, worker_id, pcap_geterr(pcap_handle));
                goto __ERR_EXIT;
            }

            break;
        }

        uint8_t *head = (uint8_t *)pktdata + 16;
        if ((head[0] != 0xeb) || (head[1] != 0xc0)) {
            continue;
        }

        ebcom_idl_t *ebcomidlHdrp = (ebcom_idl_t *)(head + 2);
        if (ebcomidlHdrp->signo != 0) {
            continue;
        }

        pkt_is_found = true;

        // allocInd has siganl segment data , nrOfSegs=0
        // dataInd has multiple segment data, nrOfSegs=3
        uint8_t *idl_payload_ptr = (uint8_t *)(ebcomidlHdrp + 1);
        if (ebcomidlHdrp->nrOfSegs == 0) {
            sensingAllocIndS *payload_p = (sensingAllocIndS *)idl_payload_ptr;
            ntohl_allocInd(payload_p);
            if (payload_p->pulseIndex == 0) {
                if (alloc_index == 0) {     // a new snapshot
                    if (snapshot_count != 0) {   // enqueue the last snapshot
                        if (max_num_pkt_in_snapshot < *pkt_count_p) {
                            max_num_pkt_in_snapshot = *pkt_count_p;
                        }

                        ret = enqueue_snapshot_to_ring(caching_param_p->pkt_cache_ring, snapshot_cache_data_p);
                        if (ret < 0) {
                            RTE_LOG(ERR, REPLAY, "%s Worker%u: Can't enqueue snapshot to the ring, errno:%d\n",
                                    __FUNCTION__, worker_id, ret);
                            goto __ERR_EXIT;
                        }

                        // for the first full ring
                        if (unlikely(!is_ready[port]) && (1 == rte_ring_full(caching_param_p->pkt_cache_ring))) {
                            is_ready[port] = true;
                            clock_gettime(CLOCK_MONOTONIC, &end);
                            delta_time = ((end.tv_sec - start.tv_sec)*1000000000 + end.tv_nsec - start.tv_nsec) / 1000000;
                            RTE_LOG(INFO, REPLAY, "%s Worker%u: Caching is ready, elapsed time:%ldms\n",
                                    __FUNCTION__, worker_id, delta_time);
                        }
                    }

                    uint16_t retry_cnt = 0;
                    while (rte_mempool_empty(caching_param_p->pkt_mem_pool)) {  // Why does rte_mempool_get return -105 (should be -ENOENT) when the pool is empty?
                        usleep(1000);
                        retry_cnt++;
                        if (unlikely(retry_cnt > 1000)) {
                            RTE_LOG(ERR, REPLAY, "%s Worker%u: Mem pool is always empty\n", __FUNCTION__, worker_id);
                            goto __ERR_EXIT;
                        }
                    }

                    ret = rte_mempool_get(caching_param_p->pkt_mem_pool, (void **)&snapshot_cache_data_p);
                    if (ret < 0) {
                        RTE_LOG(ERR, REPLAY, "%s Worker%u: Can't get mem from pool, errno:%d\n",
                            __FUNCTION__, worker_id, ret);
                        goto __ERR_EXIT;
                    }

                    pkt_count_p = (uint32_t *)snapshot_cache_data_p;
                    *pkt_count_p = 0;
                    cached_pkt_len_p = (uint16_t *)(pkt_count_p + 1);
                    cached_pkt_data_p = (uint8_t *)(cached_pkt_len_p + 1);
                    snapshot_count++;
                }

                alloc_index = (alloc_index + 1) % NUM_VLAN;
            }

            htonl_allocInd(payload_p);
        }

        // copy data to the cache
        if (snapshot_cache_data_p != NULL) {
            (*pkt_count_p)++;
            if (*pkt_count_p >= SNAPSHOT_SIZE) {
                RTE_LOG(ERR, REPLAY, "%s Worker%u: Cached pkt count[%u] exceeded the snapshot size[%u], drop it!!\n",
                        __FUNCTION__, worker_id, *pkt_count_p, SNAPSHOT_SIZE);
                app_stats.port_tx_drop_pkts[port]++;
                continue;
            }

            memcpy(cached_pkt_data_p, pktdata, pkthdr.caplen);
            *cached_pkt_len_p = pkthdr.caplen;

            // move to next cache addr
            cached_pkt_len_p = (uint16_t *)(cached_pkt_data_p + pkthdr.caplen);
            cached_pkt_data_p = (uint8_t *)(cached_pkt_len_p + 1);
        }
    }

    if (!pkt_is_found) {
        is_ready[port] = true;
        RTE_LOG(ERR, REPLAY, "%s Worker%u: no valid package found in the file %s!!\n",
                __FUNCTION__, worker_id, filenames[port]);
    }

    RTE_LOG(INFO, REPLAY, "%s Worker%u: Caching is finished, %u snapshots were cached, max_num_pkt_in_snapshot=%u!!\n",
            __FUNCTION__, worker_id, snapshot_count, max_num_pkt_in_snapshot);

    is_cache_end[port] = true;
    lcore_ret = 0;

__ERR_EXIT:
    pcap_close(pcap_handle);

    return lcore_ret;
}

static int
lcore_sendingworker(void *arg)
{
    if (NULL == arg) {
        RTE_LOG(ERR, REPLAY, "The param of %s is NULL\n", __FUNCTION__);
        return -1;
    }

    lcore_sendingWorker_params_t *sending_param_p = (lcore_sendingWorker_params_t *)arg;
    const uint8_t worker_id = sending_param_p->worker_id;
    const uint8_t port = sending_param_p->port_id;
    struct rte_mempool *mbuf_pool = sending_param_p->mbuf_pool;
    int ret;
    int lcore_ret = -1;
    char client_identity[50];

    RTE_LOG(INFO, REPLAY, "Starting thread %s as worker %u, lcore %u, port %u\n",
            __FUNCTION__, sending_param_p->worker_id, rte_lcore_id(), port);

    snprintf(client_identity, sizeof(client_identity), "%s:%d", ipAddr, port);
    RTE_LOG(INFO, REPLAY, "%s Worker%u: Client %s started...\n", __FUNCTION__, worker_id, client_identity);

    void *context = zmq_ctx_new();
    void *socket = zmq_socket(context, ZMQ_DEALER);
    zmq_setsockopt(socket, ZMQ_IDENTITY, client_identity, strlen(client_identity));

    ret = zmq_connect(socket, control_ip);//control ip
    if (ret != 0) {
        RTE_LOG(ERR, REPLAY, "%s Worker%u: Failed to connect to Central Control.\n", __FUNCTION__, worker_id);
        goto __ERR_EXIT;
    }

    while (!is_ready[port]) {
        usleep(1000);
    }

    RTE_LOG(INFO, REPLAY, "%s =======The data of Port %d has been cached!!! worker %u start send connect request======\n",
            __FUNCTION__, port, worker_id);

    char message[64];
    snprintf(message, sizeof(message), "The data of Port %d has been cached", port);
    zmq_send(socket, message, strlen(message), 0);

    uint32_t snapshot_count = 0;
    uint8_t *snapshot_cache_data_p = NULL;
    uint32_t *pkt_count_p = NULL;
    uint16_t *cached_pkt_len_p = NULL;
    uint8_t *cached_pkt_data_p = NULL;
    struct timespec start, end;
    long delta_time_ns;
    long max_delta_time_ns = 0;
    long max_delta_time_ms;

    while (!quit_signal) {   // loop for each snapshot
        if (unlikely(is_cache_end[port] && 1==rte_ring_empty(sending_param_p->pkt_cache_ring))) {

            RTE_LOG(INFO, REPLAY, "%s Worker%u: All cached packages have been sent.\n",
                __FUNCTION__, sending_param_p->worker_id);
            break;
        }

        char buffer[256];
        int bytes = zmq_recv(socket, buffer, sizeof(buffer) - 1, 0);
        if (bytes > 0) {
            buffer[bytes] ='\0';
        } else {
            continue;
        }

        clock_gettime(CLOCK_MONOTONIC, &start);
        ret = dequeue_snapshot_to_ring(sending_param_p->pkt_cache_ring, (void **)&snapshot_cache_data_p);
        if (ret < 0) {
            RTE_LOG(ERR, REPLAY, "%s Worker%u: Can't dequeue snapshot to the ring, err:%d\n",
                    __FUNCTION__, sending_param_p->worker_id, ret);
            goto __ERR_EXIT;
        }

        pkt_count_p = (uint32_t *)snapshot_cache_data_p;
        cached_pkt_len_p = (uint16_t *)(pkt_count_p + 1);
        cached_pkt_data_p = (uint8_t *)(cached_pkt_len_p + 1);

        for (uint32_t i = 0; i < *pkt_count_p; i++) {
            struct rte_mbuf *mbufs;
            mbufs = rte_pktmbuf_alloc(mbuf_pool);
            if (unlikely(mbufs == NULL)) {
                RTE_LOG(ERR, REPLAY, "%s Worker%u: Failed to allocate mbuf\n",
                        __FUNCTION__, sending_param_p->worker_id);
                goto __ERR_EXIT;
            }

            rte_memcpy(rte_pktmbuf_mtod(mbufs, void *), cached_pkt_data_p, *cached_pkt_len_p);
            mbufs->data_len = *cached_pkt_len_p;
            mbufs->pkt_len = *cached_pkt_len_p;

            uint16_t sent = rte_eth_tx_burst(port, 0, &mbufs, 1);
            app_stats.tx.tx_pkts += sent;
            app_stats.port_tx_pkts[port] += sent;
            if (unlikely(sent < 1)) {
                RTE_LOG(ERR, REPLAY, "%s Worker%u: sent:%u port:%u pkt index:%u\n",
                        __FUNCTION__, sending_param_p->worker_id, sent, port, i);
                rte_pktmbuf_free(mbufs);
                app_stats.tx.enqdrop_pkts++;
            }

            // move to next cache addr
            cached_pkt_len_p = (uint16_t *)(cached_pkt_data_p + *cached_pkt_len_p);
            cached_pkt_data_p = (uint8_t *)(cached_pkt_len_p + 1);
        }

        rte_mempool_put(sending_param_p->pkt_mem_pool, snapshot_cache_data_p);
        snapshot_count++;

        clock_gettime(CLOCK_MONOTONIC, &end);
        delta_time_ns = ((end.tv_sec - start.tv_sec)*1000000000 + end.tv_nsec - start.tv_nsec);
        if (delta_time_ns > max_delta_time_ns) {
            max_delta_time_ns = delta_time_ns;
        }
    }

    max_delta_time_ms = max_delta_time_ns / 1000000;
    RTE_LOG(INFO, REPLAY, "%s Worker%u: port %u sending is finished, snapshot count:%u, max sending elapsed time:%ldms\n",
            __FUNCTION__, sending_param_p->worker_id, port, snapshot_count, max_delta_time_ms);

    lcore_ret = 0;

__ERR_EXIT:
    zmq_close(socket);
    zmq_ctx_destroy(context);

    RTE_LOG(INFO, REPLAY, "%s Worker%u is ended!\n", __FUNCTION__, sending_param_p->worker_id);

    return lcore_ret;
}

static int
init_power_library(void)
{
    int ret = 0, lcore_id;
    RTE_LCORE_FOREACH_WORKER(lcore_id) {
        /* init power management library */
        ret = rte_power_init(lcore_id);
        if (ret) {
            RTE_LOG(ERR, POWER,
                "Library initialization failed on core %u\n",
                lcore_id);
            /*
             * Return on first failure, we'll fall back
             * to non-power operation
             */
            return ret;
        }
    }
    return ret;
}

/* display usage */
static void
print_usage(const char *prgname)
{
    printf("%s [EAL options] -- -p PORTMASK [-c]\n"
            "  -p PORTMASK: hexadecimal bitmask of ports to configure\n"
            "  -c: Combines the RX core with the distribution core\n"
            "  -f: Input 3 pcapng file name\n",
            prgname);
}

static int
parse_portmask(const char *portmask)
{
    char *end = NULL;
    unsigned long pm;

    /* parse hexadecimal string */
    pm = strtoul(portmask, &end, 16);
    if ((portmask[0] == '\0') || (end == NULL) || (*end != '\0'))
        return 0;

    return pm;
}

/* Parse the argument given in the command line of the application */
static int
parse_args(int argc, char **argv)
{
    int opt;
    char **argvopt;
    int option_index;
    char *prgname = argv[0];
    static struct option lgopts[] = {
        {"input_pcpang", required_argument, 0, 'f'},
        {"ip_addr", required_argument, 0, 'i'},
        {NULL, 0, 0, 0}
    };

    argvopt = argv;
    enable_lcore_rx_distributor = false;
    while ((opt = getopt_long(argc, argvopt, "c:p:f:i:",
            lgopts, &option_index)) != EOF) {

        switch (opt) {
        /* portmask */
        case 'p':
            enabled_port_mask = parse_portmask(optarg);
            if (enabled_port_mask == 0) {
                printf("invalid portmask\n");
                print_usage(prgname);
                return -1;
            }
            break;

        case 'c':
            enable_lcore_rx_distributor = true;
            break;

        case 'f':
            char *arg_copy = strdup(optarg);
            if (!arg_copy) {
                fprintf(stderr, "Memory allocation failed\n");
                return -1;
            }

            char *token = strtok(arg_copy, ",");

            while (token != NULL) {
                if (*token != '\0') {
                    filenames[num_files] = strdup(token);
                    if (filenames[num_files] != NULL) {
                        printf("Added file[%d]: %s%s arg_copy:%s%s\n", num_files,ANSI_COLOR_YELLOW, token, arg_copy,ANSI_COLOR_RESET);
                        num_files++;
                    }
                }
                //printf("    token:%s\n",token);
                token = strtok(NULL, ",");
            }
            free(arg_copy);
            break;

        case 'i':
            ip_port = strdup(optarg);
            printf("ip_port:%s\n",ip_port);
            break;

        default:
            print_usage(prgname);
            return -1;
        }
    }

    if (optind <= 1) {
        print_usage(prgname);
        return -1;
    }

    argv[optind-1] = prgname;

    optind = 1; /* reset getopt lib */
    return 0;
}

/* Main function, does initialization and calls the per-lcore functions */
int
main(int argc, char *argv[])
{
    struct rte_mempool *mbuf_pool;
    uint8_t lcore_id, worker_id;
    uint16_t nb_ports;
    uint16_t portid;
    uint16_t nb_ports_available;
    char ip[INET_ADDRSTRLEN];
    int port;
    int ret;

    /* catch ctrl-c so we can print on exit */
    signal(SIGINT, int_handler);

    /* init EAL */
    ret = rte_eal_init(argc, argv);
    if (ret < 0)
        rte_exit(EXIT_FAILURE, "Error with EAL initialization\n");
    argc -= ret;
    argv += ret;

    /* parse application arguments (after the EAL ones) */
    ret = parse_args(argc, argv);
    if (ret < 0)
        rte_exit(EXIT_FAILURE, "Invalid distributor parameters\n");

    getIpV4(ipAddr);
    // read_zmq_config(config_file, ip, &port);
    snprintf(control_ip, sizeof(control_ip), "tcp://%s", ip_port);

    num_workers = 2*num_files + 1;
    if (rte_lcore_count() < num_workers)
        rte_exit(EXIT_FAILURE, "Error, This application needs at "
                "least %u logical cores to run:\n"
                "1 lcore for stats (can be core 0)\n"
                "1 lcore per file for caching the snapshot\n"
                "1 lcore per file for sending the snapshot\n"
                "the number of file is %u\n"
                "rte_lcore_count:%u\n",
                num_workers, num_files, rte_lcore_count());

    if (init_power_library() < 0) {
        rte_exit(EXIT_FAILURE, "Invalid lcore power failed\n");
    }

    nb_ports = rte_eth_dev_count_avail();
    if (nb_ports == 0)
        rte_exit(EXIT_FAILURE, "Error: no ethernet ports detected\n");
    if (nb_ports != 1 && (nb_ports & 1))
        rte_exit(EXIT_FAILURE, "Error: number of ports must be even, except "
                "when using a single port nb_ports:%d\n",nb_ports);

    if (num_files > nb_ports) {  // one port per file
        rte_exit(EXIT_FAILURE, "There are too many files, file count:%u, port count:%u\n", num_files, nb_ports);
    }

    mbuf_pool = rte_pktmbuf_pool_create("MBUF_POOL",
        NUM_MBUFS * nb_ports, MBUF_CACHE_SIZE, 0,
        RTE_MBUF_DEFAULT_BUF_SIZE,  rte_socket_id());
    if (mbuf_pool == NULL)
        rte_exit(EXIT_FAILURE, "Cannot create mbuf pool\n");
    nb_ports_available = nb_ports;

    /* initialize all ports */
    RTE_ETH_FOREACH_DEV(portid) {
        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << portid)) == 0) {
            RTE_LOG(INFO, REPLAY, "\nSkipping disabled port %d\n", portid);
            nb_ports_available--;
            continue;
        }

        /* init port */
        if (port_init(portid, mbuf_pool) != 0) {
            rte_exit(EXIT_FAILURE, "Cannot initialize port %u\n",
                    portid);
        }

        RTE_LOG(INFO, REPLAY, "Initializing port %u... done\n", portid);
    }

    if (!nb_ports_available) {
        rte_exit(EXIT_FAILURE,
                "All available ports are disabled. Please set portmask.nb_ports_available:%d\n",nb_ports_available);
    }

    for (uint8_t i=0; i<MAX_NUM_INPUTFILE; i++) {
        is_ready[i] = false;
    }

    struct rte_mempool *pkt_mem_pool[MAX_NUM_INPUTFILE] = {0};
    struct rte_ring *pkt_cache_ring[MAX_NUM_INPUTFILE] = {0};
    lcore_cachingWorker_params_t lcore_caching_params[MAX_NUM_INPUTFILE] = {0};
    lcore_sendingWorker_params_t lcore_sending_params[MAX_NUM_INPUTFILE] = {0};
    worker_id = 0;

    RTE_LCORE_FOREACH_WORKER(lcore_id) {
        // worker_id 0 ~ num_files-1: lcores are for caching the pcapng data
        if (worker_id < num_files) {
            char mem_pool_name[32];
            snprintf(mem_pool_name, sizeof(mem_pool_name), PKT_MEM_POOL_NAME_PREFIX "%u", worker_id);
            pkt_mem_pool[worker_id] = rte_mempool_create(mem_pool_name, NUM_ELT_IN_PKT_MEM_POOL,
                                                         SNAPSHOT_DATA_SIZE, 0, 0,
                                                         NULL, NULL, NULL, NULL, rte_socket_id(), 0);
            if (NULL == pkt_mem_pool[worker_id]) {
                rte_exit(EXIT_FAILURE, "Cannot create %s, errno=%d\n", mem_pool_name, rte_errno);
            }

            RTE_LOG(INFO, REPLAY, "%s created successfully, size=%fGB\n",
                    mem_pool_name, (float)NUM_ELT_IN_PKT_MEM_POOL*SNAPSHOT_DATA_SIZE/NUM_BYTES_IN_GB);

            char cache_ring_name[32];
            snprintf(cache_ring_name, sizeof(cache_ring_name), CACHE_RING_NAME_PREFIX "%u", worker_id);
            pkt_cache_ring[worker_id] = rte_ring_create(cache_ring_name, SNAPSHOT_CACHE_RING_SIZE,
                                                        rte_socket_id(), RING_F_SC_DEQ | RING_F_SP_ENQ);
            if (NULL == pkt_cache_ring[worker_id]) {
                rte_exit(EXIT_FAILURE, "Cannot create %s\n", cache_ring_name);
            }

            RTE_LOG(INFO, REPLAY, "%s created successfully, size=%u\n", cache_ring_name, SNAPSHOT_CACHE_RING_SIZE);

            lcore_cachingWorker_params_t *lcore_param = &lcore_caching_params[worker_id];
            lcore_param->worker_id = worker_id;
            lcore_param->port_id = worker_id;
            lcore_param->pkt_mem_pool = pkt_mem_pool[lcore_param->port_id];
            lcore_param->pkt_cache_ring = pkt_cache_ring[lcore_param->port_id];
            if (rte_eal_remote_launch(lcore_cachingWorker, lcore_param, lcore_id)) {
                rte_exit(EXIT_FAILURE, "lcore_cachingWorker for port[%u] launch failed\n", lcore_param->port_id);
            }
        } else if (worker_id < 2*num_files) {  // worker_id num_files ~ 2*num_files-1: lcores are for sending the pcapng data
            lcore_sendingWorker_params_t *lcore_param = &lcore_sending_params[worker_id - num_files];
            lcore_param->worker_id = worker_id;
            lcore_param->port_id = worker_id - num_files;
            lcore_param->mbuf_pool = mbuf_pool;
            lcore_param->pkt_mem_pool = pkt_mem_pool[lcore_param->port_id];
            lcore_param->pkt_cache_ring = pkt_cache_ring[lcore_param->port_id];
            if (rte_eal_remote_launch(lcore_sendingworker, lcore_param, lcore_id) < 0) {
                rte_exit(EXIT_FAILURE, "lcore_sendingworker for port[%u] launch failed\n", lcore_param->port_id);
            }
        } else {
            break;
        }

        worker_id++;
    }

    sleep(1);   // wait for the threads on all lcores to run

    RTE_LCORE_FOREACH_WORKER(lcore_id) {
        if (rte_eal_wait_lcore(lcore_id) < 0)
            return -1;
    }

    print_stats();

    for (worker_id=0; worker_id<num_files; worker_id++) {
        if (pkt_mem_pool[worker_id] != NULL) {
            rte_mempool_free(pkt_mem_pool[worker_id]);
            pkt_mem_pool[worker_id] = NULL;
            RTE_LOG(INFO, REPLAY, PKT_MEM_POOL_NAME_PREFIX "%u freed successfully\n", worker_id);
        }

        if (pkt_cache_ring[worker_id] != NULL) {
            rte_ring_free(pkt_cache_ring[worker_id]);
            pkt_cache_ring[worker_id] = NULL;
            RTE_LOG(INFO, REPLAY, CACHE_RING_NAME_PREFIX "%u freed successfully\n", worker_id);
        }
    }

    if (mbuf_pool != NULL) {
        rte_mempool_free(mbuf_pool);
        mbuf_pool = NULL;
    }

    RTE_LCORE_FOREACH_WORKER(lcore_id) {
        rte_power_exit(lcore_id);
    }

    RTE_ETH_FOREACH_DEV(portid) {
        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << portid)) == 0) {
            continue;
        }

        /* uninit port */
        ret = port_uninit(portid);
        if (ret < 0) {
            rte_exit(EXIT_FAILURE, "Cannot uninitialize port %u, errno:%d\n",
                     portid, ret);
        }

        RTE_LOG(INFO, REPLAY, "Uninitializing port %u... done\n", portid);
    }

    /* clean up the EAL */
    rte_eal_cleanup();

    return 0;
}