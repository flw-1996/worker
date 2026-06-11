/* SPDX-License-Identifier: BSD-3-Clause
 * Copyright(c) 2010-2016 Intel Corporation
 */

#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stdlib.h>
#include <inttypes.h>
#include <stdarg.h>
#include <errno.h>
#include <unistd.h>
#include <termios.h>
#include <sys/queue.h>

#include <rte_common.h>
#include <rte_memory.h>
#include <rte_launch.h>
#include <rte_eal.h>
#include <rte_per_lcore.h>
#include <rte_lcore.h>
#include <rte_debug.h>
#include <rte_branch_prediction.h>
#include <rte_ring.h>
#include <rte_log.h>
#include <rte_mempool.h>
#include <rte_cycles.h>
#include <rte_malloc.h>
#include <rte_distributor.h>
#include <rte_pause.h>
#include <rte_power.h>

#define BURST_SIZE_TX 1
#define EBCOM_MAX_FRAME_SZ 20480
#define PRINT_EBCOMFRAME_CONTENT 0
// #define ANSI_COLOR_RED     "\x1b[31m"
// #define ANSI_COLOR_RESET   "\x1b[0m"
#define ANSI_COLOR_RED     ""
#define ANSI_COLOR_RESET   ""

#define RTE_LOGTYPE_APP RTE_LOGTYPE_USER1

struct rte_ring* recv_ring;
struct rte_mempool* ebcom_pool;
volatile int quit_signal = 0;

static volatile struct client_stats{
    uint64_t dequeue_pkts;
    uint64_t return_to_pool;
} client_stats;

struct client_stats prev_client_stats;

static void
print_stats_uint64(float ring_util, float mempool_util)
{
    printf("\npp_client(v24.4.10)\n");
    printf("Client stats:\n");
    printf(" - Mempool Usage:  %3.2f%%\t",
	(mempool_util * 100));
    printf(" - Ring Usage:  %3.2f%%\n",
	(ring_util * 100));
    printf(" - Dequeued:    %"PRIu64"\n",
	(client_stats.dequeue_pkts -
	    prev_client_stats.dequeue_pkts));
	printf(" - Return_to_pool: %"PRIu64"\n",
	(client_stats.return_to_pool -
	    prev_client_stats.return_to_pool));
	/*
    printf(" - Dropped:     %s%"PRIu64"%s\n", ANSI_COLOR_RED,
	(client_stats.enqdrop_pkts -
	    prev_client_stats.enqdrop_pkts),
	ANSI_COLOR_RESET);
	*/
}

static int
lcore_dequeue_and_putback(struct rte_ring* in_r)
{
	unsigned int i = 0, j = 0;
    const int socket_id = rte_socket_id();
    uint16_t port = 0;
	void* bufs[BURST_SIZE_TX];
	uint8_t ebcom_frame[BURST_SIZE_TX][EBCOM_MAX_FRAME_SZ];
    printf("\nCore %u doing packet TX.\n", rte_lcore_id());
    while (!quit_signal) {
		const uint16_t nb_rx = rte_ring_dequeue_burst(in_r,
		    (void*)bufs, BURST_SIZE_TX, NULL);
		client_stats.dequeue_pkts += nb_rx;
		//printf("\nnb_rx is %u\n", nb_rx);
		/* if we get no traffic, flush anything we have */
		if (unlikely(nb_rx == 0)) {
			//flush_all_ports(tx_buffers);
			continue;
		}
		/* move post process code here */
		for (i = 0; i < nb_rx; ++i) {
			//printf("\nebcom_frame[%u] ptr is %p\n", i, ebcom_frame[i]);
			//printf("\nbufs[%u] ptr is %p\n", i, bufs[i]);
			rte_memcpy((void*)ebcom_frame[i], bufs[i], EBCOM_MAX_FRAME_SZ);
			if (PRINT_EBCOMFRAME_CONTENT) {
				printf("\nebcom_frame[%u] has content: ", i);
				for (j = 0; j < EBCOM_MAX_FRAME_SZ; j++) {
					printf("%x ", ebcom_frame[i][j]);
				}
			}
		}
		rte_mempool_put_bulk(ebcom_pool, (void*)bufs, nb_rx);
		client_stats.return_to_pool += nb_rx;
	}
    printf("\nCore %u exiting tx task.\n", rte_lcore_id());
    return 0;
}

int
main(int argc, char** argv)
{
    int ret;
    float mempool_util, ring_util;
    unsigned lcore_id;
    uint64_t t, freq;

    ret = rte_eal_init(argc, argv);
    if (ret < 0)
	    rte_exit(EXIT_FAILURE, "Cannot init EAL\n");

    /* Start of ring structure. 8< */
    recv_ring = rte_ring_lookup("ind_Q");
    ebcom_pool = rte_mempool_lookup("ind_Pool");

    /* >8 End of ring structure. */
    if (recv_ring == NULL)
	    rte_exit(EXIT_FAILURE, "Problem getting receiving ring\n");
    if (ebcom_pool == NULL)
	    rte_exit(EXIT_FAILURE, "Problem getting ebcom pool\n");

    RTE_LOG(INFO, APP, "Finished Process Init.\n");

    /* call lcore_recv() on every worker lcore */
    RTE_LCORE_FOREACH_WORKER(lcore_id) {
	    rte_eal_mp_remote_launch((lcore_function_t*)lcore_dequeue_and_putback,
			recv_ring, lcore_id);
    }
    freq = rte_get_timer_hz();
    t = rte_rdtsc() + freq;
    while (!quit_signal) {
		if (t < rte_rdtsc()) {
		    ring_util = rte_ring_count(recv_ring) * 1.0 / recv_ring->capacity;
		    mempool_util = rte_mempool_in_use_count(ebcom_pool) * 1.0 / ebcom_pool->size;
		    print_stats_uint64(ring_util, mempool_util);
		    t = rte_rdtsc() + freq;
		}
		usleep(1000);
    }
    rte_eal_mp_wait_lcore();

    /* clean up the EAL */
    rte_eal_cleanup();

    return 0;
}

