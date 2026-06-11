#include <stdint.h>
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
#include <rte_mempool.h>

#include "mln_trace.h"
#include "dispatch_lib.h"
#include "init_initShm_ext.h"
#include "stats.h"
#include "common.h"
#include "sensingMessage.h"

#define RX_RING_SIZE            1024
#define TX_RING_SIZE            1024
#define NUM_MBUFS               65536
#define MBUF_CACHE_SIZE         256
#define BURST_SIZE              8
#define SCHED_RX_RING_SZ        (65536 * 4)
#define SCHED_TX_RING_SZ        65536
#define BURST_SIZE_TX           8
#define STR_TOKEN_SIZE          128

#define EBCOM_POOL_SZ           65536
#define EBCOM_MAX_FRAME_SZ      (RTE_ETHER_MAX_LEN * 10)
#define EBCOM_POOL_CACHE_SZ     RTE_MEMPOOL_CACHE_MAX_SIZE
#define NUM_BYTES_IN_GB         (1024 * 1024 * 1024UL)
#define PKT_DROP_THRESHOLD      (SCHED_TX_RING_SZ * 4 / 5)       // 80% of the ring
#define RTE_LOG_BUF_SIZE        1024


#define ANSI_COLOR_RED ""
#define ANSI_COLOR_RESET ""

#define MAX_NUM_OF_SEEN_VLANID 32

/* mask of enabled ports */
static uint32_t enabled_port_mask;
volatile uint8_t quit_signal;
volatile uint8_t quit_signal_rx;
volatile uint8_t quit_signal_dist;
volatile uint8_t quit_signal_work;
unsigned int power_lib_initialised;
bool enable_lcore_rx_distributor;
bool new_assemble_method = false;      // Use new assemble method or not. Default: no
static int log_refresh_interval = 1;// Default log refresh interval (1 seconds)
static uint64_t realbox_timeDelay = 0;//latency between DU and S-UNIT( default: 0us)
unsigned int num_workers;

uint16_t seen_vlanID_list[MAX_NUM_OF_SEEN_VLANID] = { 0 };
volatile uint8_t num_of_seen_vlanID = 0;
bool keep_searching_new_vlanID = 1;
extern struct ebcom_handler a_ebcom_handler;
static char rte_log_str[RTE_LOG_BUF_SIZE] = {0};

static volatile struct app_stats
{
    struct
    {
        uint64_t rx_pkts;
        uint64_t returned_pkts;
        uint64_t enqueued_pkts;
        uint64_t enqdrop_pkts;
    } rx __rte_cache_aligned;
    int pad1 __rte_cache_aligned;

    struct
    {
        uint64_t in_pkts;
        uint64_t ret_pkts;
        uint64_t sent_pkts;
        uint64_t enqdrop_pkts;
    } dist __rte_cache_aligned;
    int pad2 __rte_cache_aligned;

    struct
    {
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
    uint64_t port_ibytes[64] __rte_cache_aligned;
    uint64_t port_obytes[64] __rte_cache_aligned;
} app_stats;

struct app_stats prev_app_stats;

extern volatile struct ether_stats a_ether_stats;
static const struct rte_eth_conf port_conf_default = {
    .rxmode = {
        .mq_mode = RTE_ETH_MQ_RX_RSS,
    },
    .txmode = {
        .mq_mode = RTE_ETH_MQ_TX_NONE,
    },
    .rx_adv_conf = {
        .rss_conf = {
            .rss_hf = RTE_ETH_RSS_IP | RTE_ETH_RSS_UDP | RTE_ETH_RSS_TCP | RTE_ETH_RSS_SCTP,
        }
    },
};

static void
print_stats_uint64(const float ebcom_pool_size_in_gb,
                    const float mbuf_pool_size_in_gb,
                    const float tx_ring_util,
                    const float rx_dist_ring_util,
                    const float ebcompool_util,
                    const float mbufpool_util)
{
    struct rte_eth_stats eth_stats;
    unsigned int i, j;
    static float ebcompool_util_max = 0;
    static float mbufpool_util_max = 0;
    static float ebcompool_util_sum = 0;
    float ebcompool_util_avg;
    static float mbufpool_util_sum = 0;
    float mbufpool_util_avg;
    static uint32_t calc_count = 0;
    char *log_str_p = NULL;
    size_t log_len;
    size_t buf_size;

    calc_count++;
    if (ebcompool_util > ebcompool_util_max)
    {
        ebcompool_util_max = ebcompool_util;
    }

    ebcompool_util_sum += ebcompool_util;
    ebcompool_util_avg = ebcompool_util_sum / calc_count;

    if (mbufpool_util > mbufpool_util_max)
    {
        mbufpool_util_max = mbufpool_util;
    }

    mbufpool_util_sum += mbufpool_util;
    mbufpool_util_avg = mbufpool_util_sum / calc_count;

    RTE_ETH_FOREACH_DEV(i)
    {
        rte_eth_stats_get(i, &eth_stats);
        app_stats.port_rx_pkts[i] = eth_stats.ipackets;
        app_stats.port_tx_pkts[i] = eth_stats.opackets;
        app_stats.port_ibytes[i] = eth_stats.ibytes;
        app_stats.port_obytes[i] = eth_stats.obytes;
    }

    RTE_LOG(INFO, PP_SERVER, "\n\n------------------------------\n");
    RTE_ETH_FOREACH_DEV(i)
    {
        RTE_LOG(INFO, PP_SERVER, "Port %u Pktsin : %" PRIu64 "\n", i,
                (app_stats.port_rx_pkts[i] -
                prev_app_stats.port_rx_pkts[i]));

        uint64_t delta_ibytes = app_stats.port_ibytes[i] - prev_app_stats.port_ibytes[i];
        uint64_t delta_obytes = app_stats.port_obytes[i] - prev_app_stats.port_obytes[i];
        RTE_LOG(INFO, PP_SERVER, " - ibytes Total:     %" PRIu64 ",  - obytes Total:     %" PRIu64 "\n",
                app_stats.port_ibytes[i], app_stats.port_obytes[i]);

        RTE_LOG(INFO, PP_SERVER, "Port %u Rx Speed: %f Gbps, Tx Speed: %f Gbps\n\n",
                i, (delta_ibytes * 8.0 / NUM_BYTES_IN_GB), (delta_obytes * 8.0 / NUM_BYTES_IN_GB));

        prev_app_stats.port_ibytes[i] = app_stats.port_ibytes[i];
        prev_app_stats.port_obytes[i] = app_stats.port_obytes[i];
        prev_app_stats.port_rx_pkts[i] = app_stats.port_rx_pkts[i];
    }

    RTE_LOG(INFO, PP_SERVER, "vlanID keep searching? %s, seen: %u vlanIDs\n",
            (keep_searching_new_vlanID ? "TRUE" : "FALSE"), num_of_seen_vlanID);

    log_str_p = rte_log_str;
    buf_size = sizeof(rte_log_str);
    for (i = 0; i < num_of_seen_vlanID; ++i) {
        log_len = snprintf(log_str_p, buf_size, "vlanID_list[%d] is %d ", i, seen_vlanID_list[i]);
        if (log_len >= buf_size) {
            rte_exit(EXIT_FAILURE, "Out of log buffer\n");
        }

        log_str_p += log_len;
        buf_size -= log_len;
    }
    RTE_LOG(INFO, PP_SERVER, "%s\n", rte_log_str);

    RTE_LOG(INFO, PP_SERVER, "Ring Usage: dist_ring: %f%%, tx_ring: %f%%\n",
            rx_dist_ring_util * 100, tx_ring_util * 100);

    RTE_LOG(INFO, PP_SERVER, "Mem Pool Usage: ebcom_pool[toatl: %fGB, cur: %f%%(%fGB), max: %f%%(%fGB), avg: %f%%(%fGB)], "
            "mbuf_pool[toatl: %fGB, cur: %f%%(%fGB), max: %f%%(%fGB), avg: %f%%(%fGB)]\n",
            ebcom_pool_size_in_gb, ebcompool_util * 100, ebcompool_util * ebcom_pool_size_in_gb,
            ebcompool_util_max * 100, ebcompool_util_max * ebcom_pool_size_in_gb,
            ebcompool_util_avg * 100, ebcompool_util_avg * ebcom_pool_size_in_gb,
            mbuf_pool_size_in_gb, mbufpool_util * 100, mbufpool_util * mbuf_pool_size_in_gb,
            mbufpool_util_max * 100, mbufpool_util_max * mbuf_pool_size_in_gb,
            mbufpool_util_avg * 100, mbufpool_util_avg * mbuf_pool_size_in_gb);

    if (tx_ring_util > 0.9)
        RTE_LOG(WARNING, PP_SERVER, "!!! WARNING: shared ring nearly full !!!\n");
    if (ebcompool_util > 0.9)
        RTE_LOG(WARNING, PP_SERVER, "!!! WARNING: ebcompool_util nearly full !!!\n");

    RTE_LOG(INFO, PP_SERVER, "RX Thread:\n");
    RTE_LOG(INFO, PP_SERVER, " - Received:    %" PRIu64 "\n",
            (app_stats.rx.rx_pkts - prev_app_stats.rx.rx_pkts));
    RTE_LOG(INFO, PP_SERVER, " - Returned:    %" PRIu64 "\n",
            (app_stats.rx.returned_pkts - prev_app_stats.rx.returned_pkts));
    RTE_LOG(INFO, PP_SERVER, " - Enqueued:    %" PRIu64 "\n",
            (app_stats.rx.enqueued_pkts - prev_app_stats.rx.enqueued_pkts));
    RTE_LOG(INFO, PP_SERVER, " - Dropped:     %s%" PRIu64 "%s\n",
            ANSI_COLOR_RED,
            (app_stats.rx.enqdrop_pkts - prev_app_stats.rx.enqdrop_pkts),
            ANSI_COLOR_RESET);

    if (!enable_lcore_rx_distributor)
    {
        RTE_LOG(INFO, PP_SERVER, "Distributor thread:\n");
        RTE_LOG(INFO, PP_SERVER, " - In:          %" PRIu64 "\n",
                (app_stats.dist.in_pkts - prev_app_stats.dist.in_pkts));
        RTE_LOG(INFO, PP_SERVER, " - Returned:    %" PRIu64 "\n",
                (app_stats.dist.ret_pkts - prev_app_stats.dist.ret_pkts));
        RTE_LOG(INFO, PP_SERVER, " - Sent:        %" PRIu64 "\n",
                (app_stats.dist.sent_pkts - prev_app_stats.dist.sent_pkts));
        RTE_LOG(INFO, PP_SERVER, " - Dropped      %s%" PRIu64 "%s\n",
                ANSI_COLOR_RED,
                (app_stats.dist.enqdrop_pkts - prev_app_stats.dist.enqdrop_pkts),
                ANSI_COLOR_RESET);
    }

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

    volatile uint64_t worker_pkts_total = 0;
    for (i = 0; i < num_workers; i++)
    {
        log_str_p = rte_log_str;
        buf_size = sizeof(rte_log_str);
        log_len = snprintf(log_str_p, buf_size, "Worker %02u Pkts: %" PRIu64 ". Bursts(1-%u): ",
                            i, (app_stats.worker_pkts[i] - prev_app_stats.worker_pkts[i]), BURST_SIZE);
        if (log_len >= buf_size) {
            rte_exit(EXIT_FAILURE, "Out of log buffer\n");
        }

        log_str_p += log_len;
        buf_size -= log_len;

        for (j = 0; j < 8; j++)
        {
            log_len = snprintf(log_str_p, buf_size, "%" PRIu64 " ", app_stats.worker_bursts[i][j]);
            if (log_len >= buf_size) {
                rte_exit(EXIT_FAILURE, "Out of log buffer\n");
            }

            log_str_p += log_len;
            buf_size -= log_len;
            app_stats.worker_bursts[i][j] = 0;
        }

        RTE_LOG(INFO, PP_SERVER, "%s\n", rte_log_str);
        prev_app_stats.worker_pkts[i] = app_stats.worker_pkts[i];
        worker_pkts_total += app_stats.worker_pkts[i];
    }

    RTE_LOG(INFO, PP_SERVER, " - Worker processed packets in total:     %" PRIu64 "\n", worker_pkts_total);
    RTE_LOG(INFO, PP_SERVER, " - Rx Total Dropped:     %s%" PRIu64 "%s, "
            " - Tx Total Dropped:     %s%" PRIu64 "%s, "
            " - Dist Total Dropped:     %s%" PRIu64 "%s\n",
            ANSI_COLOR_RED, app_stats.rx.enqdrop_pkts, ANSI_COLOR_RESET,
            ANSI_COLOR_RED, app_stats.tx.enqdrop_pkts, ANSI_COLOR_RESET,
            ANSI_COLOR_RED, app_stats.dist.enqdrop_pkts, ANSI_COLOR_RESET);

    RTE_ETH_FOREACH_DEV(i)
    {
        rte_eth_stats_get(i, &eth_stats);
        RTE_LOG(INFO, PP_SERVER, "Port %u"
                ", eth_stats.ipackets %" PRIu64
                ", eth_stats.opackets %" PRIu64
                ", eth_stats.imissed %" PRIu64
                ", eth_stats.ierrors %" PRIu64          /**< Total number of erroneous received packets. */
                ", eth_stats.oerrors %" PRIu64          /**< Total number of failed transmitted packets. */
                ", eth_stats.rx_nombuf %" PRIu64 "\n",  /**< Total number of Rx mbuf allocation failures. */
                i,
                eth_stats.ipackets,
                eth_stats.opackets,
                eth_stats.imissed,
                eth_stats.ierrors,
                eth_stats.oerrors,
                eth_stats.rx_nombuf);
    }

    print_ether_stats(&a_ether_stats);
}

#if 0
static void
print_stats(void)
{
    struct rte_eth_stats eth_stats;
    unsigned int i, j;

    RTE_ETH_FOREACH_DEV(i)
    {
        rte_eth_stats_get(i, &eth_stats);
        app_stats.port_rx_pkts[i] = eth_stats.ipackets;
        app_stats.port_tx_pkts[i] = eth_stats.opackets;
    }

    printf("\n\nRX Thread:\n");
    RTE_ETH_FOREACH_DEV(i)
    {
        printf("Port %u Pktsin : %5.2f\n", i,
                (app_stats.port_rx_pkts[i] -
                prev_app_stats.port_rx_pkts[i]) /
                1000000.0);
        prev_app_stats.port_rx_pkts[i] = app_stats.port_rx_pkts[i];
    }
    printf(" - Received:        %5.2f\n",
            (app_stats.rx.rx_pkts -
            prev_app_stats.rx.rx_pkts) /
            1000000.0);
    printf(" - Returned:        %5.2f\n",
            (app_stats.rx.returned_pkts -
            prev_app_stats.rx.returned_pkts) /
            1000000.0);
    printf(" - Enqueued:        %5.2f\n",
            (app_stats.rx.enqueued_pkts -
            prev_app_stats.rx.enqueued_pkts) /
            1000000.0);
    printf(" - Dropped:         %s%5.2f%s\n", ANSI_COLOR_RED,
            (app_stats.rx.enqdrop_pkts -
            prev_app_stats.rx.enqdrop_pkts) /
            1000000.0,
            ANSI_COLOR_RESET);

    if (!enable_lcore_rx_distributor)
    {
        printf("Distributor thread:\n");
        printf(" - In:                    %5.2f\n",
                (app_stats.dist.in_pkts -
                prev_app_stats.dist.in_pkts) /
                    1000000.0);
        printf(" - Returned:        %5.2f\n",
                (app_stats.dist.ret_pkts -
                prev_app_stats.dist.ret_pkts) /
                    1000000.0);
        printf(" - Sent:                %5.2f\n",
                (app_stats.dist.sent_pkts -
                prev_app_stats.dist.sent_pkts) /
                    1000000.0);
        printf(" - Dropped            %s%5.2f%s\n", ANSI_COLOR_RED,
                (app_stats.dist.enqdrop_pkts -
                prev_app_stats.dist.enqdrop_pkts) /
                    1000000.0,
                ANSI_COLOR_RESET);
    }

    printf("TX thread:\n");
    printf(" - Dequeued:        %5.2f\n",
            (app_stats.tx.dequeue_pkts -
            prev_app_stats.tx.dequeue_pkts) /
                1000000.0);
    RTE_ETH_FOREACH_DEV(i)
    {
        printf("Port %u Pktsout: %5.2f\n",
                i, (app_stats.port_tx_pkts[i] - prev_app_stats.port_tx_pkts[i]) / 1000000.0);
        prev_app_stats.port_tx_pkts[i] = app_stats.port_tx_pkts[i];
    }
    printf(" - Transmitted: %5.2f\n",
            (app_stats.tx.tx_pkts -
            prev_app_stats.tx.tx_pkts) /
                1000000.0);
    printf(" - Dropped:         %s%5.2f%s\n", ANSI_COLOR_RED,
            (app_stats.tx.enqdrop_pkts -
            prev_app_stats.tx.enqdrop_pkts) /
                1000000.0,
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

    for (i = 0; i < num_workers; i++)
    {
        printf("Worker %02u Pkts: %5.2f. Bursts(1-8): ", i,
                (app_stats.worker_pkts[i] -
                    prev_app_stats.worker_pkts[i]) /
                    1000000.0);
        for (j = 0; j < 8; j++)
        {
            printf("%" PRIu64 " ", app_stats.worker_bursts[i][j]);
            app_stats.worker_bursts[i][j] = 0;
        }
        printf("\n");
        prev_app_stats.worker_pkts[i] = app_stats.worker_pkts[i];
    }
}
#endif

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
    if (retval != 0)
    {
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
        port_conf_default.rx_adv_conf.rss_conf.rss_hf)
    {
        printf("Port %u modified RSS hash function based on hardware support,"
                 "requested:%#" PRIx64 " configured:%#" PRIx64 "\n",
                 port,
                 port_conf_default.rx_adv_conf.rss_conf.rss_hf,
                 port_conf.rx_adv_conf.rss_conf.rss_hf);
    }
    port_conf.rxmode.offloads |= RTE_ETH_RX_OFFLOAD_VLAN_STRIP;
    retval = rte_eth_dev_configure(port, rxRings, txRings, &port_conf);
    if (retval != 0)
        return retval;

    retval = rte_eth_dev_adjust_nb_rx_tx_desc(port, &nb_rxd, &nb_txd);
    if (retval != 0)
        return retval;

    for (q = 0; q < rxRings; q++)
    {
        retval = rte_eth_rx_queue_setup(port, q, nb_rxd,
                                        rte_eth_dev_socket_id(port),
                                        NULL, mbuf_pool);
        if (retval < 0)
            return retval;
    }

    txconf = dev_info.default_txconf;
    txconf.offloads = port_conf.txmode.offloads;
    for (q = 0; q < txRings; q++)
    {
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
    do
    {
        retval = rte_eth_link_get_nowait(port, &link);
        if (retval < 0)
        {
            printf("Failed link get (port %u): %s\n",
                     port, rte_strerror(-retval));
            return retval;
        }
        else if (link.link_status)
            break;

        printf("Waiting for Link up on port %" PRIu16 "\n", port);
        sleep(1);
    } while (!link.link_status && !quit_signal_rx);

    if (!link.link_status)
    {
        printf("Link down on port %" PRIu16 "\n", port);
        return 0;
    }

    struct rte_ether_addr addr;
    retval = rte_eth_macaddr_get(port, &addr);
    if (retval < 0)
    {
        printf("Failed to get MAC address (port %u): %s\n",
               port, rte_strerror(-retval));
        return retval;
    }

    printf("Port %u MAC: %02" PRIx8 " %02" PRIx8 " %02" PRIx8
           " %02" PRIx8 " %02" PRIx8 " %02" PRIx8 "\n",
           port, RTE_ETHER_ADDR_BYTES(&addr));

    retval = rte_eth_promiscuous_enable(port);
    if (retval != 0)
        return retval;

    return 0;
}

static int
lcore_rx(struct lcore_params *p)
{
    const uint16_t nb_ports = rte_eth_dev_count_avail();
    const int socket_id = rte_socket_id();
    uint16_t port;
    struct rte_mbuf *bufs[BURST_SIZE * 2];

    RTE_ETH_FOREACH_DEV(port)
    {
        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << port)) == 0)
            continue;

        if (rte_eth_dev_socket_id(port) >= 0 &&
            rte_eth_dev_socket_id(port) != socket_id)
            printf("WARNING, port %u is on remote NUMA node to "
                   "RX thread.\n\tPerformance will not "
                   "be optimal.\n",
                   port);
    }

    printf("\nCore %u doing packet RX.\n", rte_lcore_id());
    port = 0;
    while (!quit_signal_rx)
    {

        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << port)) == 0)
        {
            if (++port == nb_ports)
                port = 0;
            continue;
        }
        const uint16_t nb_rx = rte_eth_rx_burst(port, 0, bufs,
                                                BURST_SIZE);
        if (unlikely(nb_rx == 0))
        {
            if (++port == nb_ports)
                port = 0;
            continue;
        }
        app_stats.rx.rx_pkts += nb_rx;

        /*
         * Swap the following two lines if you want the rx traffic
         * to go directly to tx, no distribution.
         */
        struct rte_ring *out_ring = p->rx_dist_ring;
        /* struct rte_ring *out_ring = p->dist_tx_ring; */

        uint16_t sent = rte_ring_enqueue_burst(out_ring,
                                               (void *)bufs, nb_rx, NULL);

        app_stats.rx.enqueued_pkts += sent;
        if (unlikely(sent < nb_rx))
        {
            app_stats.rx.enqdrop_pkts += nb_rx - sent;
            RTE_LOG_DP(DEBUG, PP_SERVER,
                       "%s:Packet loss due to full ring\n", __func__);
            while (sent < nb_rx)
                rte_pktmbuf_free(bufs[sent++]);
        }
        if (++port == nb_ports)
            port = 0;
    }
    if (power_lib_initialised)
        rte_power_exit(rte_lcore_id());
    printf("\nCore %u exiting rx task.\n", rte_lcore_id());
    /* set distributor threads quit flag */
    quit_signal_dist = 1;
    return 0;
}

static int
lcore_rx_and_distributor(struct lcore_params *p)
{
    struct rte_distributor *d = p->d;
    const uint16_t nb_ports = rte_eth_dev_count_avail();
    const int socket_id = rte_socket_id();
    uint16_t port;
    struct rte_mbuf *bufs[BURST_SIZE * 2];

    RTE_ETH_FOREACH_DEV(port)
    {
        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << port)) == 0)
            continue;

        if (rte_eth_dev_socket_id(port) > 0 &&
            rte_eth_dev_socket_id(port) != socket_id)
            printf("WARNING, port %u is on remote NUMA node to "
                   "RX thread.\n\tPerformance will not "
                   "be optimal.\n",
                   port);
    }

    printf("\nCore %u doing packet RX and Distributor.\n", rte_lcore_id());
    port = 0;
    while (!quit_signal_rx)
    {

        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << port)) == 0)
        {
            if (++port == nb_ports)
                port = 0;
            continue;
        }
        const uint16_t nb_rx = rte_eth_rx_burst(port, 0, bufs,
                                                BURST_SIZE);
        if (unlikely(nb_rx == 0))
        {
            if (++port == nb_ports)
                port = 0;
            continue;
        }
        app_stats.rx.rx_pkts += nb_rx;

        /*
         * Run the distributor on the rx core. Returned
         * packets are then send straight to the tx core.
         */
        rte_distributor_process(d, bufs, nb_rx);
        const uint16_t nb_ret = rte_distributor_returned_pkts(d, bufs, BURST_SIZE * 2);

        app_stats.rx.returned_pkts += nb_ret;
        if (unlikely(nb_ret == 0))
        {
            if (++port == nb_ports)
                port = 0;
            continue;
        }

        struct rte_ring *tx_ring = p->dist_tx_ring;
        uint16_t sent = rte_ring_enqueue_burst(tx_ring,
                                               (void *)bufs, nb_ret, NULL);

        app_stats.rx.enqueued_pkts += sent;
        if (unlikely(sent < nb_ret))
        {
            app_stats.rx.enqdrop_pkts += nb_ret - sent;
            RTE_LOG_DP(DEBUG, PP_SERVER,
                         "%s:Packet loss due to full ring\n", __func__);
            while (sent < nb_ret)
                rte_pktmbuf_free(bufs[sent++]);
        }
        if (++port == nb_ports)
            port = 0;
    }
    if (power_lib_initialised)
        rte_power_exit(rte_lcore_id());
    printf("\nCore %u exiting rx task.\n", rte_lcore_id());
    /* set tx threads quit flag */
    quit_signal = 1;
    /* set worker threads quit flag */
    quit_signal_work = 1;
    rte_distributor_flush(d);
    /* Unblock any returns so workers can exit */
    rte_distributor_clear_returns(d);
    return 0;
}

#if 0
static bool
find(uint16_t* array, uint8_t offset_end, uint16_t key) {
    for (uint8_t i = 0; i <= offset_end; ++i)
        if (array[i] == key)
            return 1;
    return 0;
}
#endif

static int
lcore_distributor_vlan(struct lcore_params *p)
{
    struct rte_ring *in_r = p->rx_dist_ring;
    struct rte_mbuf *bufs[BURST_SIZE];
    uint16_t i, current_vlanID;
    printf("\nCore %u acting as lcore_distributor_vlan.\n", rte_lcore_id());
    while (!quit_signal_dist)
    {
        const uint16_t nb_rx = rte_ring_dequeue_burst(in_r,
                        (void *)bufs, BURST_SIZE, NULL);

        if (nb_rx)
        {
            app_stats.dist.in_pkts += nb_rx;
            for (i = 0; i < nb_rx; ++i) {
                current_vlanID = bufs[i]->vlan_tci & 0x0FFF;
                if ((current_vlanID < ID_START) || (current_vlanID > (ID_START + ID_NUM - 1))) {
//                    RTE_LOG(DEBUG, PP_SERVER, "Vlanid %u is invalid!\n", current_vlanID);
                    const unsigned worker_id = 12; // TODO: 12 is a fake worker
                    a_ether_stats.other_eth_num[worker_id] = a_ether_stats.other_eth_num[worker_id] + 1;
                    rte_pktmbuf_free(bufs[i]);
                    continue;
                }
                if (a_ebcom_handler.id[current_vlanID - ID_START] == current_vlanID) {
                    struct rte_ring *worker_ring = a_ebcom_handler.ring[current_vlanID - ID_START];
                    struct rte_mbuf *copy_bufs[1];
                    copy_bufs[0]= bufs[i];
                    uint16_t sent = rte_ring_enqueue_burst(worker_ring, (void *)copy_bufs, 1, NULL);
                    app_stats.dist.sent_pkts += sent;
                    if (unlikely(sent != 1)) {
                        app_stats.dist.enqdrop_pkts++;
                        RTE_LOG(DEBUG, PP_SERVER, "%s:Packet loss due to full out ring, sent:%u\n", __func__, sent);
                        rte_pktmbuf_free(bufs[i]);
                    }
                }
            }

//            if (keep_searching_new_vlanID)
//                for(vlanID_idx = 0; vlanID_idx <= num_of_seen_vlanID; vlanID_idx++) {
//                        if (!find(seen_vlanID_list, num_of_seen_vlanID, current_vlanID)) {
//                                seen_vlanID_list[num_of_seen_vlanID] = current_vlanID;
//                                num_of_seen_vlanID++;
//                                watchdog = 0;
//                        }
//                        else {
//                                watchdog++;
//                                if (watchdog > 30000)
//                                        keep_searching_new_vlanID = 0;
//                        }
//                }
        }
    }
    if (power_lib_initialised)
        rte_power_exit(rte_lcore_id());
    printf("\nCore %u exiting distributor task.\n", rte_lcore_id());
    /* set tx threads quit flag */
    quit_signal = 1;
    /* set worker threads quit flag */
    quit_signal_work = 1;

    return 0;
}

#if 0
static int
lcore_distributor(struct lcore_params *p)
{
    struct rte_ring *in_r = p->rx_dist_ring;
    struct rte_mbuf *bufs[BURST_SIZE];
    struct rte_distributor *d = p->d;
    uint16_t i, vlanID_idx, current_vlanID, watchdog = 0;
    printf("\nCore %u acting as distributor core.\n", rte_lcore_id());
    while (!quit_signal_dist)
    {
        const uint16_t nb_rx = rte_ring_dequeue_burst(in_r, (void *)bufs, BURST_SIZE, NULL);
        if (nb_rx)
        {
            app_stats.dist.in_pkts += nb_rx;
            if (keep_searching_new_vlanID)
                for (i = 0; i < nb_rx; ++i) {
                    current_vlanID = bufs[i]->vlan_tci & 0x0FFF;
                    for(vlanID_idx = 0; vlanID_idx <= num_of_seen_vlanID; vlanID_idx++) {
                        if (!find(seen_vlanID_list, num_of_seen_vlanID, current_vlanID)) {
                            seen_vlanID_list[num_of_seen_vlanID] = current_vlanID;
                                num_of_seen_vlanID++;
                                watchdog = 0;
                        }
                        else {
                            watchdog++;
                            if (watchdog > 30000)
                                keep_searching_new_vlanID = 0;
                        }
                    }

                }
            /* Distribute the packets */
            rte_distributor_process(d, bufs, nb_rx);
            /* Handle Returns */
            /* comment out unused ops*/
            /*
            const uint16_t nb_ret =
                rte_distributor_returned_pkts(d,
                bufs, BURST_SIZE * 2);

            if (unlikely(nb_ret == 0))
                continue;
            app_stats.dist.ret_pkts += nb_ret;

            uint16_t sent = rte_ring_enqueue_burst(out_r,
                (void*)bufs, nb_ret, NULL);
            app_stats.dist.sent_pkts += sent;
            if (unlikely(sent < nb_ret))
            {
                app_stats.dist.enqdrop_pkts += nb_ret - sent;
                RTE_LOG(DEBUG, PP_SERVER,
                "%s:Packet loss due to full out ring\n",
                __func__);
                while (sent < nb_ret)
                rte_pktmbuf_free(bufs[sent++]);
            }*/
        }
    }
    if (power_lib_initialised)
        rte_power_exit(rte_lcore_id());
    printf("\nCore %u exiting distributor task.\n", rte_lcore_id());
    /* set tx threads quit flag */
    quit_signal = 1;
    /* set worker threads quit flag */
    quit_signal_work = 1;
    rte_distributor_flush(d);
    /* Unblock any returns so workers can exit */
    rte_distributor_clear_returns(d);
    return 0;
}
#endif

static void
int_handler(int sig_num)
{
    printf("Exiting on signal %d\n", sig_num);
    /* set quit flag for rx thread to exit */
    quit_signal_rx = 1;
}

static int
lcore_worker_vlan(struct lcore_params *p)
{
    struct rte_ring *out_r = p->dist_tx_ring;
    struct rte_mempool *shared_pool = p->ebcom_pool;
    void *msg = NULL;
    const unsigned id = p->worker_id;
    unsigned int nbr_pkts = 0;
    unsigned int i;
    uint8_t num_of_ebcom_frame = 1;
    uint8_t *idl_rx_dyna_mem_ptr = NULL;
    uint32_t total_pkt_get = 0;
    uint32_t total_ebcom_assembled = 0;
    const uint16_t init_vlanID = 666;
    uint16_t first_vlanID = init_vlanID;
    uint64_t counter = 0;
    struct rte_mbuf *buf[BURST_SIZE] __rte_cache_aligned;

    for (i = 0; i < BURST_SIZE; i++)
        buf[i] = NULL;

    app_stats.worker_pkts[p->worker_id] = 1;

    printf("\nCore %u acting as lcore_worker_vlan, burst:%u\n", rte_lcore_id(), BURST_SIZE);
    while (!quit_signal_work)
    {
    //    nbr_pkts = rte_distributor_get_pkt(d, id, buf, buf, nbr_pkts);
    //    total_pkt_get += nbr_pkts;


        nbr_pkts = rte_ring_dequeue_burst(a_ebcom_handler.ring[id],
                (void *)buf, BURST_SIZE, NULL);
        total_pkt_get += nbr_pkts;


        for (i = 0; i < nbr_pkts; i++)
        {
            counter++;
            if (counter > 0) {
                if (init_vlanID == first_vlanID){
                    first_vlanID = buf[0]->vlan_tci & 0x0FFF;
                    // printf("\nFirstVlanId: Core %u vlanid %u:\n", rte_lcore_id(), first_vlanID);
                    mln_mbuf_vlan_diff(rte_lcore_id(), p->worker_id, init_vlanID, first_vlanID);
                } else {
                    uint16_t new_vlanID = buf[i]->vlan_tci & 0x0FFF;
                    if (new_vlanID != first_vlanID){
                        mln_mbuf_vlan_diff(rte_lcore_id(), p->worker_id, first_vlanID, new_vlanID);
//                        rte_panic("\nFirstVlanId: Core %u vlanid %u different with new vlan %u\n", rte_lcore_id(), first_vlanID, new_vlanID);
                    }
                }
            }
        }

        // Iterate through the retrieved packets
        for (i = 0; i < nbr_pkts; i++)
        {
            uint64_t tsc = rte_rdtsc();
            uint32_t data_len = 0;
            if (unlikely(!new_assemble_method)) {
                data_len = eth_rx_dispatch(p, buf[i], tsc, &idl_rx_dyna_mem_ptr, realbox_timeDelay);
            }
            else {
                data_len = eth_rx_dispatch_new(p, buf[i], tsc, &idl_rx_dyna_mem_ptr, realbox_timeDelay);
            }

            // ebcom assembly of Ethernet packets
            if (data_len != 0)
            {
                total_ebcom_assembled += 1;
                if (rte_mempool_get_bulk(shared_pool, &msg, num_of_ebcom_frame) < 0)
                    rte_panic("Failed to get message buffer\n");

                /* Perform data copy */
                // for (i = 0; i < num_of_ebcom_frame; ++i) {
                mln_trace_workerdetail("worker", rte_lcore_id(), total_pkt_get, total_ebcom_assembled);
                rte_memcpy(msg, (void *)idl_rx_dyna_mem_ptr, data_len);
                //}

                rte_ring_enqueue_burst(out_r, &msg, num_of_ebcom_frame, NULL);
                rte_free(idl_rx_dyna_mem_ptr);
                idl_rx_dyna_mem_ptr = NULL;
                // sleep(1);
            }
        }
        app_stats.worker_pkts[p->worker_id] += nbr_pkts;
        if (nbr_pkts > 0)
            app_stats.worker_bursts[p->worker_id][nbr_pkts - 1]++;
    }
    if (power_lib_initialised)
        rte_power_exit(rte_lcore_id());
    rte_free(p);
    return 0;
}

static int
init_power_library(void)
{
    int ret = 0, lcore_id;
    RTE_LCORE_FOREACH_WORKER(lcore_id)
    {
        /* init power management library */
        ret = rte_power_init(lcore_id);
        if (ret)
        {
            fprintf(stderr,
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
           "  -c: Combines the RX core with the distribution core\n",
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
    char *endptr = NULL;
    char **argvopt;
    int option_index;
    char *prgname = argv[0];
    static struct option lgopts[] = {
        {"refresh-interval", required_argument, 0, 'r'},
        {"time-delay", required_argument, 0, 't'},
        {NULL, 0, 0, 0}};

    argvopt = argv;
    enable_lcore_rx_distributor = false;
    while ((opt = getopt_long(argc, argvopt, "p:c:r:t:n",
                              lgopts, &option_index)) != EOF)
    {

        switch (opt)
        {
        /* portmask */
        case 'p':
            enabled_port_mask = parse_portmask(optarg);
            if (enabled_port_mask == 0)
            {
                printf("invalid portmask\n");
                print_usage(prgname);
                return -1;
            }
            break;

        case 'c':
            enable_lcore_rx_distributor = true;
            break;

        case 'r':
            log_refresh_interval = atoi(optarg);
            break;
        case 't':
            realbox_timeDelay = strtoul(optarg, &endptr, 10);
            break;
        case 'n':
            printf("Use new assemble method!\n");
            new_assemble_method = true;
            break;

        default:
            print_usage(prgname);
            return -1;
        }
    }

    if (endptr != NULL && *endptr != '\0') {
        fprintf(stderr, "Conversion error, non-convertible part: %s\n", endptr);
        return 1;
    }

    if (optind <= 1)
    {
        print_usage(prgname);
        return -1;
    }

    argv[optind - 1] = prgname;

    optind = 1; /* reset getopt lib */
    return 0;
}


static void dequeue_ring_signal(struct rte_ring *syncRing) {
    void *msg_p = NULL;

    if (syncRing == NULL) {
        rte_log(RTE_LOG_ERR, RTE_LOGTYPE_USER1, "PP&BB Sync ring is NULL\n");
        return;
    }
    while (msg_p != SENSING_READY_IND) {
        // Attempt to dequeue an element from the ring
        if (rte_ring_dequeue(syncRing, &msg_p) < 0) {
            // Handle the case where the ring is empty
            rte_log(RTE_LOG_ERR, RTE_LOGTYPE_USER1, "PP&BB Sync ring is empty,please start bb sensing!\n");
            sleep(1);  // Sleep briefly before retrying
        } else {
            // Successfully dequeued an element; process the message
            rte_log(RTE_LOG_INFO, RTE_LOGTYPE_USER1, "Dequeued message: %p\n", msg_p);
            if (msg_p == SENSING_READY_IND) {
                break;  // Exit the loop if the specific message is received
            }
        }
    }
    printf("PP & BB Synchronization is finished!\n");
}

/* Main function, does initialization and calls the per-lcore functions */
int main(int argc, char *argv[])
{
    struct rte_mempool *mbuf_pool;
    struct rte_mempool *ebcom_pool;
    struct rte_distributor *d;
    struct rte_ring *dist_tx_ring;
    struct rte_ring *rx_dist_ring;
    struct rte_ring *pp_bb_sync_ring;
    struct rte_power_core_capabilities lcore_cap;
    unsigned int lcore_id, worker_id = 0;
    int distr_core_id = -1, rx_core_id = -1, tx_core_id = -1;
    uint16_t nb_ports;
    unsigned int min_cores;
    uint16_t portid;
    uint16_t nb_ports_available;
    uint64_t t, freq;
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

    if (enable_lcore_rx_distributor)
    {
        /* RX and distributor combined, 3 fixed function cores (stat, TX, at least 1 worker) */
        min_cores = 4;
        num_workers = rte_lcore_count() - 3;
    }
    else
    {
        /* separate RX and distributor, 3 fixed function cores (stat, TX, at least 1 worker) */
        min_cores = 5;
        num_workers = rte_lcore_count() - 4;
    }

    if (rte_lcore_count() < min_cores)
        rte_exit(EXIT_FAILURE, "Error, This application needs at "
                               "least 4 logical cores to run:\n"
                               "1 lcore for stats (can be core 0)\n"
                               "1 or 2 lcore for packet RX and distribution\n"
                               "1 lcore for packet TX\n"
                               "and at least 1 lcore for worker threads\n");

    if (init_power_library() == 0)
        power_lib_initialised = 1;

    nb_ports = rte_eth_dev_count_avail();
    if (nb_ports == 0)
        rte_exit(EXIT_FAILURE, "Error: no ethernet ports detected\n");
    if (nb_ports != 1 && (nb_ports & 1))
        rte_exit(EXIT_FAILURE, "Error: number of ports must be even, except "
                                "when using a single port\n");

    // The cache can be disabled if the cache_size argument is set to 0;
    // it can be useful toavoid losing objects in cache.

    ebcom_pool = rte_mempool_create("ind_Pool", EBCOM_POOL_SZ,
                                    EBCOM_MAX_FRAME_SZ, EBCOM_POOL_CACHE_SZ, 0,
                                    NULL, NULL, NULL, NULL, rte_socket_id(), 0);

    if (ebcom_pool == NULL)
    {
        rte_exit(EXIT_FAILURE, "Cannot create ebcom pool\n");
    }

    const float ebcom_pool_size_in_gb = (float)EBCOM_POOL_SZ * EBCOM_MAX_FRAME_SZ / NUM_BYTES_IN_GB;
    RTE_LOG(DEBUG, PP_SERVER, "ebcom pool size:%fGB\n", ebcom_pool_size_in_gb);

    const uint64_t len = NUM_MBUFS * nb_ports;
    RTE_LOG(DEBUG, PP_SERVER, "nb_ports:%" PRIu16 ", num_mbufs:%" PRIu32 ", len:%" PRIu64 "\n",
            nb_ports, NUM_MBUFS, len);
    mbuf_pool = rte_pktmbuf_pool_create("MBUF_POOL",
                                        len, MBUF_CACHE_SIZE, 0,
                                        RTE_MBUF_DEFAULT_BUF_SIZE, rte_socket_id());
    if (mbuf_pool == NULL)
    {
        rte_exit(EXIT_FAILURE, "Cannot create mbuf pool\n");
    }

    const float mbuf_pool_size_in_gb = (float)(len * RTE_MBUF_DEFAULT_BUF_SIZE) / NUM_BYTES_IN_GB;
    RTE_LOG(DEBUG, PP_SERVER, "mbuf_pool size:%fGB\n", mbuf_pool_size_in_gb);

    nb_ports_available = nb_ports;

    /* initialize all ports */
    RTE_ETH_FOREACH_DEV(portid)
    {
        /* skip ports that are not enabled */
        if ((enabled_port_mask & (1 << portid)) == 0)
        {
            printf("\nSkipping disabled port %d\n", portid);
            nb_ports_available--;
            continue;
        }
        /* init port */
        printf("Initializing port %u... done\n", portid);

        if (port_init(portid, mbuf_pool) != 0)
            rte_exit(EXIT_FAILURE, "Cannot initialize port %u\n",
                     portid);
    }

    if (!nb_ports_available)
    {
        rte_exit(EXIT_FAILURE,
                 "All available ports are disabled. Please set portmask.\n");
    }

    d = rte_distributor_create("PKT_DIST", rte_socket_id(),
                               num_workers,
                               RTE_DIST_ALG_BURST);
    if (d == NULL)
        rte_exit(EXIT_FAILURE, "Cannot create distributor\n");

    /*
     * scheduler ring is read by the transmitter core, and written to
     * by scheduler core
     */
    dist_tx_ring = rte_ring_create("ind_Q", SCHED_TX_RING_SZ,
        rte_socket_id(), RING_F_MP_HTS_ENQ | RING_F_MC_HTS_DEQ);

    if (dist_tx_ring == NULL)
        rte_exit(EXIT_FAILURE, "Cannot create output ring\n");

    rx_dist_ring = rte_ring_create("Input_ring", SCHED_RX_RING_SZ,
        rte_socket_id(), RING_F_SC_DEQ | RING_F_SP_ENQ);
    if (rx_dist_ring == NULL)
        rte_exit(EXIT_FAILURE, "Cannot create output ring\n");

    ebcom_handler_init();

    init_initShm(); // init essential element for bb

    pp_bb_sync_ring = rte_ring_create("Sync_ring", 32,
        rte_socket_id(), RING_F_SC_DEQ | RING_F_SP_ENQ);
    if (pp_bb_sync_ring == NULL)
        rte_exit(EXIT_FAILURE, "Cannot create Sync ring\n");

    sleep(5); // wait for bb process up, TODO: need op
    dequeue_ring_signal(pp_bb_sync_ring);
    if (power_lib_initialised)
    {
        /*
         * Here we'll pre-assign lcore ids to the rx, tx and
         * distributor workloads if there's higher frequency
         * on those cores e.g. if Turbo Boost is enabled.
         * It's also worth mentioning that it will assign cores in a
         * specific order, so that if there's less than three
         * available, the higher frequency cores will go to the
         * distributor first, then rx, then tx.
         */
        RTE_LCORE_FOREACH_WORKER(lcore_id)
        {

            rte_power_get_capabilities(lcore_id, &lcore_cap);

            if (lcore_cap.priority != 1)
                continue;

            if (distr_core_id < 0 && !enable_lcore_rx_distributor)
            {
                distr_core_id = lcore_id;
                printf("Distributor on priority core %d\n",
                         lcore_id);
                continue;
            }
            if (rx_core_id < 0)
            {
                rx_core_id = lcore_id;
                printf("Rx on priority core %d\n",
                         lcore_id);
                continue;
            }
            if (tx_core_id < 0)
            {
                tx_core_id = lcore_id;
                printf("Tx on priority core %d\n",
                         lcore_id);
                continue;
            }
        }
    }

    /*
     * If there's any of the key workloads left without an lcore_id
     * after the high performing core assignment above, pre-assign
     * them here.
     */
    RTE_LCORE_FOREACH_WORKER(lcore_id)
    {
        if (lcore_id == (unsigned int)distr_core_id ||
            lcore_id == (unsigned int)rx_core_id ||
            lcore_id == (unsigned int)tx_core_id)
            continue;
        if (distr_core_id < 0 && !enable_lcore_rx_distributor)
        {
            distr_core_id = lcore_id;
            printf("Distributor on core %d\n", lcore_id);
            continue;
        }
        if (rx_core_id < 0)
        {
            rx_core_id = lcore_id;
            printf("Rx on core %d\n", lcore_id);
            continue;
        }
        if (tx_core_id < 0)
        {
            tx_core_id = lcore_id;
            printf("Tx on core %d\n", lcore_id);
            continue;
        }
    }

    if (enable_lcore_rx_distributor)
        printf(" tx id %d, rx id %d\n",
                 tx_core_id,
                 rx_core_id);
    else
        printf(" tx id %d, dist id %d, rx id %d\n",
                 tx_core_id,
                 distr_core_id,
                 rx_core_id);

    /*
     * Kick off all the worker threads first, avoiding the pre-assigned
     * lcore_ids for tx, rx and distributor workloads.
     */
    RTE_LCORE_FOREACH_WORKER(lcore_id)
    {
        if (lcore_id == (unsigned int)distr_core_id ||
            lcore_id == (unsigned int)rx_core_id ||
            lcore_id == (unsigned int)tx_core_id)
            continue;
        printf("Starting thread %d as worker, lcore_id %d\n",
                 worker_id, lcore_id);
        struct lcore_params *p =
            rte_malloc(NULL, sizeof(*p), 0);
        if (!p)
            rte_panic("malloc failure\n");
        *p = (struct lcore_params){worker_id++, d, rx_dist_ring,
                                     dist_tx_ring, mbuf_pool, ebcom_pool};

        rte_eal_remote_launch((lcore_function_t *)lcore_worker_vlan,
                                p, lcore_id);
    }

    /* Start tx core */
    // rte_eal_remote_launch((lcore_function_t *)lcore_tx,
    //        dist_tx_ring, tx_core_id);

    /* Start distributor core */
    struct lcore_params *pd = NULL;
    if (!enable_lcore_rx_distributor)
    {
        pd = rte_malloc(NULL, sizeof(*pd), 0);
        if (!pd)
            rte_panic("malloc failure\n");
        *pd = (struct lcore_params){worker_id++, d,
                                    rx_dist_ring, dist_tx_ring, mbuf_pool, ebcom_pool};
        rte_eal_remote_launch((lcore_function_t *)lcore_distributor_vlan,
                                pd, distr_core_id);
    }

    /* Start rx core */
    struct lcore_params *pr =
        rte_malloc(NULL, sizeof(*pr), 0);
    if (!pr)
        rte_panic("malloc failure\n");
    *pr = (struct lcore_params){worker_id++, d, rx_dist_ring,
                                dist_tx_ring, mbuf_pool, ebcom_pool};
    if (enable_lcore_rx_distributor)
        rte_eal_remote_launch((lcore_function_t *)lcore_rx_and_distributor,
                                pr, rx_core_id);
    else
        rte_eal_remote_launch((lcore_function_t *)lcore_rx,
                                pr, rx_core_id);

    float tx_ring_util, ebcompool_util, rx_dist_ring_util, mbufpool_util;
    freq = rte_get_timer_hz() * log_refresh_interval;
    t = rte_rdtsc() + freq;
    const struct timespec sleep_time = {.tv_sec = 0, .tv_nsec = 10000000};     // sleep 1ms
    while (!quit_signal)
    {
        if (t < rte_rdtsc())
        {
            rx_dist_ring_util = rte_ring_count(rx_dist_ring) * 1.0 / rx_dist_ring->capacity;
            tx_ring_util = rte_ring_count(dist_tx_ring) * 1.0 / dist_tx_ring->capacity;
            ebcompool_util = rte_mempool_in_use_count(ebcom_pool) * 1.0 / ebcom_pool->size;
            mbufpool_util = rte_mempool_in_use_count(mbuf_pool) * 1.0 / mbuf_pool->size;

            print_stats_uint64(ebcom_pool_size_in_gb,
                               mbuf_pool_size_in_gb,
                               tx_ring_util,
                               rx_dist_ring_util,
                               ebcompool_util,
                               mbufpool_util);

            if (unlikely(rte_ring_free_count(dist_tx_ring) < PKT_DROP_THRESHOLD))
            {
                void* tmp_ptr[PKT_DROP_THRESHOLD];
                // discard half ring data
                uint32_t tx_drop = rte_ring_mc_dequeue_burst(dist_tx_ring,
                    tmp_ptr, PKT_DROP_THRESHOLD, NULL);
                rte_mempool_put_bulk(ebcom_pool, tmp_ptr, tx_drop);
                printf("\n Warning: Releasing Ring&Pool due to half full!!! \n");
                printf("Available ring is %u, pool is %u, %u pkt dropped\n",
                       rte_ring_free_count(dist_tx_ring),
                       rte_mempool_avail_count(ebcom_pool),
                       tx_drop);
                app_stats.tx.enqdrop_pkts += tx_drop;
            }
            t = rte_rdtsc() + freq;
        }

        ret = nanosleep(&sleep_time, NULL);
        if ((-1 == ret) && (errno != EINTR))    // errno==EINTR: nanosleep was interrupted by a signal
        {
            perror("nanosleep failed!");
            return -1;
        }
    }

    RTE_LCORE_FOREACH_WORKER(lcore_id)
    {
        if (rte_eal_wait_lcore(lcore_id) < 0)
            return -1;
    }

    print_stats_uint64(ebcom_pool_size_in_gb,
                       mbuf_pool_size_in_gb,
                       tx_ring_util,
                       rx_dist_ring_util,
                       ebcompool_util,
                       mbufpool_util);

    rte_free(pd);
    rte_free(pr);

    /* clean up the EAL */
    rte_eal_cleanup();

    return 0;
}
