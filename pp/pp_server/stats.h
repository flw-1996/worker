#ifndef _STATS_H_
#define _STATS_H_

#define WORKER_MAX_NUM 64

struct ether_stats {
    uint64_t rx_pkts[WORKER_MAX_NUM] __rte_cache_aligned;
    uint64_t tx_pkts[WORKER_MAX_NUM] __rte_cache_aligned;

    uint64_t ebcom_drop_num[WORKER_MAX_NUM] __rte_cache_aligned;
    uint64_t ebcom_num[WORKER_MAX_NUM] __rte_cache_aligned;
    uint64_t ebcom_eth_num[WORKER_MAX_NUM] __rte_cache_aligned;
    uint64_t other_eth_num[WORKER_MAX_NUM] __rte_cache_aligned;
};


void print_ether_stats(volatile struct ether_stats *a_ether_stats);

#endif /* _STATS_H_ */
