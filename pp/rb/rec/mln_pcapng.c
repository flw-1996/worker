#include <fcntl.h>
#include <unistd.h>
#include <stdio.h>
#include <errno.h>

#include "mln_common.h"
#include "mln_pcapng.h"

#include "dispatch_lib.h"
#include "stats.h"
#include "rb_trace_fp.h"


static rte_pcapng_t *pcapng0;
static rte_pcapng_t *pcapng1;
static rte_pcapng_t *pcapng2;

static struct rte_mempool *mp;
// static uint16_t s_nb_ports; // = 2;  // TODO: might be bad naming
// static unsigned int s_num_mbufs; // = 8191; // TODO: might be bad naming
static const uint32_t pkt_len = 1600; // TODO: remove hardcode
volatile struct ether_stats a_pcapng_stats;
// static uint64_t drop_counter = 0;
extern bool enable_save_pcapng_on_same_disk;
extern char scenario_name_from_shell[MAX_SCENARIO_NAME_LENGTH + 1];

static int mln_pcapng_write_packets(uint16_t port_id,
                                    struct lcore_params *p,
                                    uint32_t queue,
                                    struct rte_mbuf *mbfs[],
                                    const uint16_t nb_packets,
                                    enum rte_pcapng_direction direction);
// static int test_write_stats(uint16_t port_id);

int create_file(char *file_name)
{
    int fd = open(file_name, O_RDWR | O_CREAT,
                  S_IRUSR | S_IWUSR | S_IRGRP | S_IWGRP | S_IROTH | S_IWOTH);

    if (fd == -1) {
        // Handle error in opening/creating the file
        return -1;
    }

    return fd;
}

char *update_filename(char *dir_name, int port_number, char *scenario_name)
{
    static char full_path[200]; // buffer to hold the resulting full path
    char filename[100]; // buffer to hold the filename
//    struct tm *time_info;
//    char time_str[20]; // buffer for formatted time string

    char scenario[MAX_SCENARIO_NAME_LENGTH + 1];
    strncpy(scenario, scenario_name, MAX_SCENARIO_NAME_LENGTH);
    scenario[MAX_SCENARIO_NAME_LENGTH] = '\0'; // Ensure null-termination

    // Construct the filename
    snprintf(filename, sizeof(filename), "%s_port%d.pcapng", scenario,
             port_number);

    // Concatenate dir_name with filename to form the full path
    snprintf(full_path, sizeof(full_path), "%s%s", dir_name, filename);

    return full_path;
}

int log_current_time()
{
    // Get the current time
    time_t current_time = time(NULL);

    // Check if the time was retrieved successfully
    if (current_time == ((time_t) -1)) {
        fprintf(stderr, "Failed to get the current time.\n");
        return 1;
    }

    // Convert the time to a local time structure
    struct tm *local_time = localtime(&current_time);

    // Check if the conversion was successful
    if (local_time == NULL) {
        fprintf(stderr, "Failed to convert the current time.\n");
        return 1;
    }

    // Format and print the time as a string
    char buffer[100];
    if (strftime(buffer, sizeof(buffer), "%Y-%m-%d %H:%M:%S", local_time) == 0) {
        fprintf(stderr, "Failed to format the time.\n");
        return 1;
    }

    RTE_LOG(DEBUG, DISTRAPP, "Current date and time: %s\n", buffer);

    return 0;
}


int
mln_pcapng_init(uint16_t nb_ports, unsigned int num_mbufs)
{
    char *scenario_name = scenario_name_from_shell;
    char *file0_name = NULL;
    if (enable_save_pcapng_on_same_disk) {
        file0_name = update_filename("./", 0, scenario_name);
    } else {
        file0_name = update_filename("./", 0, scenario_name);
    }
    int tmp_fd0;
    tmp_fd0 = create_file(file0_name);
    if (tmp_fd0 == -1) {
        perror("create_file failure");
        return -1;
    }
    RTE_LOG(DEBUG, DISTRAPP, "pcapng: output file %s\n", file0_name);
    /* open a test capture file */
    pcapng0 = rte_pcapng_fdopen(tmp_fd0, NULL, NULL, "mln_pcapng", NULL);
    if (pcapng0 == NULL) {
        RTE_LOG(DEBUG, DISTRAPP, "rte_pcapng_fdopen failed\n");
        close(tmp_fd0);
        return -1;
    }

    /*
     * In current implementation, the value of portid is the same as
     * worker id.
     * It means that port 0 <--> worker 0 --> pcapng0
     */
    if (rte_pcapng_add_interface(pcapng0, 0 /*worker id*/,
                                 NULL, NULL, NULL) < 0) {
        RTE_LOG(DEBUG, DISTRAPP, "Failed to add interface to pcapng0\n");
        goto fail0;
    }

    char *file1_name = NULL;
    if (enable_save_pcapng_on_same_disk) {
        file1_name = update_filename("./", 1, scenario_name);
    } else {
        file1_name = update_filename("/dev/shm/", 1, scenario_name);
    }

    int tmp_fd1;
    tmp_fd1 = create_file(file1_name);
    if (tmp_fd1 == -1) {
        perror("mkstemps() failure");
        return -1;
    }

    RTE_LOG(DEBUG, DISTRAPP, "pcapng: output file %s\n", file1_name);

    /* open a test capture file */
    pcapng1 = rte_pcapng_fdopen(tmp_fd1, NULL, NULL, "mln_pcapng", NULL);
    if (pcapng1 == NULL) {
        RTE_LOG(DEBUG, DISTRAPP, "rte_pcapng_fdopen failed\n");
        close(tmp_fd1);
        return -1;
    }

    if (rte_pcapng_add_interface(pcapng1, 1 /*worker id*/,
                                 NULL, NULL, NULL) < 0) {
        RTE_LOG(DEBUG, DISTRAPP, "Failed to add interface to pcapng1\n");
        goto fail1;
    }

    char *file2_name = NULL;
    if (enable_save_pcapng_on_same_disk) {
        file2_name = update_filename("./", 2, scenario_name);
    } else {
        file2_name = update_filename("/home/realbox_data/", 2, scenario_name);
    }
    int tmp_fd2;
    tmp_fd2 = create_file(file2_name);
    if (tmp_fd2 == -1) {
        perror("mkstemps() failure");
        return -1;
    }
    RTE_LOG(DEBUG, DISTRAPP, "pcapng: output file %s\n", file2_name);

    /* open a test capture file */
    pcapng2 = rte_pcapng_fdopen(tmp_fd2, NULL, NULL, "mln_pcapng", NULL);
    if (pcapng2 == NULL) {
        RTE_LOG(DEBUG, DISTRAPP, "rte_pcapng_fdopen failed\n");
        close(tmp_fd2);
        return -1;
    }

    if (rte_pcapng_add_interface(pcapng2, 2 /*worker id*/,
                                 NULL, NULL, NULL) < 0) {
        RTE_LOG(DEBUG, DISTRAPP, "Failed to add interface to pcapng2\n");
        goto fail2;
    }

    uint64_t len = nb_ports * num_mbufs * 2; //TODO: improve hardcode!!!
    RTE_LOG(DEBUG, DISTRAPP,
            "nb_ports:%"PRIu16", num_mbufs:%"PRIu32", len:%"PRIu64"\n",
            nb_ports, num_mbufs, len);
    uint64_t mbuf_data_size = rte_pcapng_mbuf_size(pkt_len);
    RTE_LOG(DEBUG, DISTRAPP,
            "pkt_len:%"PRIu32", mbuf_data_size:%"PRIu64", socket_id:%"PRIu32"\n",
            pkt_len, mbuf_data_size, rte_socket_id());

    /* Make a pool for cloned packets */
    mp = rte_pktmbuf_pool_create_by_ops("mln_pcapng_pool", len,
                                        0, 0,
                                        mbuf_data_size,
                                        rte_socket_id(), "ring_mp_mc");
    if (mp == NULL) {
        rte_exit(EXIT_FAILURE,
                 "Cannot create mempool in %s:%d\n", __FILE__, __LINE__);
    }
    RTE_LOG(DEBUG, DISTRAPP,
            "pool size:%fGB\n",
            (len * mbuf_data_size) / 1024.0 / 1024 / 1024);
    log_current_time();
    return 0;
fail2:
    close(tmp_fd2);
fail1:
    close(tmp_fd1);
fail0:
    close(tmp_fd0);
    return -1;
}

void mln_pcapng_uninit(void)
{
    rte_mempool_free(mp);

    if (pcapng0)
        rte_pcapng_close(pcapng0);
    if (pcapng1)
        rte_pcapng_close(pcapng1);
    if (pcapng2)
        rte_pcapng_close(pcapng2);

    log_current_time();
}


int mln_pcapng_write_rx_packets(uint16_t port_id,
                                uint32_t queue,
                                struct lcore_params *p,
                                struct rte_mbuf *mbfs[],
                                const uint16_t nb_packets)
{
    int ret = 0;
    a_pcapng_stats.rx_pkts[p->worker_id] += nb_packets;
    ret =  mln_pcapng_write_packets(port_id, p, queue, mbfs, nb_packets,
                                    RTE_PCAPNG_DIRECTION_IN);
    return ret;
}

int mln_pcapng_write_tx_packets(uint16_t port_id,
                                uint32_t queue,
                                struct lcore_params *p,
                                struct rte_mbuf *mbfs[],
                                const uint16_t nb_packets)
{
    int ret = 0;
    a_pcapng_stats.tx_pkts[p->worker_id] += nb_packets;
//    ret = mln_pcapng_write_packets(port_id, queue, mbfs, nb_packets, RTE_PCAPNG_DIRECTION_OUT);
    return ret;
}


static int
mln_pcapng_write_packets(uint16_t port_id,
                         struct lcore_params *p,
                         uint32_t queue,
                         struct rte_mbuf *mbfs[],
                         const uint16_t nb_packets,
                         enum rte_pcapng_direction direction)
{
    struct rte_mbuf *orig;
    unsigned int i;
    ssize_t len;

    const unsigned worker_id = p->worker_id;

    // sanity check
    if (nb_packets < 1) {
//      fprintf(stderr, "nb_packets:%"PRIu16"\n", nb_packets);
//        RTE_LOG(DEBUG, DISTRAPP, "nb_packets:%"PRIu16"\n", nb_packets);
        return -1;
    }

    struct rte_mbuf **clones  = rte_zmalloc("clones_mbufs",
                                            sizeof(struct rte_mbuf *) * nb_packets, RTE_CACHE_LINE_SIZE);
    if (!clones) {
        RTE_LOG(DEBUG, DISTRAPP, "malloc failed!\n");
        return -1;
    }

    /* clone them */
    for (i = 0; i < nb_packets; i++) {
        struct rte_mbuf *mc;
        orig  = mbfs[i];
        uint16_t port_id = orig->port; // TODO: reused port_id
        if (port_id != worker_id) {
            rte_panic("\nCore %u port id %u is different with worker id %u\n",
                      rte_lcore_id(), port_id, worker_id);
        }

        uint64_t tsc = rte_rdtsc();
        unsigned eth_type = update_mbuf_l2_attribs(orig, tsc, port_id);
        switch (eth_type) {
        case ETHER_TYPE_EBC:
            a_pcapng_stats.ebcom_eth_num[worker_id] =
                a_pcapng_stats.ebcom_eth_num[worker_id] + 1;
            break;
        default:
            struct rte_ether_hdr *ether_hdr = rte_pktmbuf_mtod(orig,
                                              struct rte_ether_hdr *);
            struct rte_ether_addr *src_mac_addr = &(ether_hdr->src_addr);
            struct rte_ether_addr *dst_mac_addr = &(ether_hdr->dst_addr);
            mln_ether_mac_addr_fp(src_mac_addr->addr_bytes[0], src_mac_addr->addr_bytes[1],
                                  src_mac_addr->addr_bytes[2], src_mac_addr->addr_bytes[3],
                                  src_mac_addr->addr_bytes[4], src_mac_addr->addr_bytes[5],
                                  dst_mac_addr->addr_bytes[0], dst_mac_addr->addr_bytes[1],
                                  dst_mac_addr->addr_bytes[2], dst_mac_addr->addr_bytes[3],
                                  dst_mac_addr->addr_bytes[4], dst_mac_addr->addr_bytes[5]);
            a_pcapng_stats.other_eth_num[worker_id] =
                a_pcapng_stats.other_eth_num[worker_id] + 1;
            break;
        }

        mc = rte_pcapng_copy(port_id, queue, orig, mp, UINT32_MAX,
                             direction, NULL);
        if (mc == NULL) {
            RTE_LOG(DEBUG, DISTRAPP, "Cannot copy packet\n");
            return -1;
        }
        clones[i] = mc;
    }

    /* write it to capture file */
    if (0 == worker_id) {
        len = rte_pcapng_write_packets(pcapng0, clones, nb_packets);
    } else if (1 == worker_id) {
        len = rte_pcapng_write_packets(pcapng1, clones, nb_packets);
    } else if (2 == worker_id) {
        len = rte_pcapng_write_packets(pcapng2, clones, nb_packets);
    } else {
        RTE_LOG(DEBUG, DISTRAPP, "worker %"PRIu32" is invalid!\n", worker_id );
    }

    rte_pktmbuf_free_bulk(clones, nb_packets);
    rte_free(clones);

    if (len <= 0) {
        RTE_LOG(DEBUG, DISTRAPP, "Write of packets failed\n");
        return -1;
    }

    return 0;
}
