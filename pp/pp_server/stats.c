#include <stdint.h>
#include <stdlib.h>

#include <rte_eal.h>
#include <rte_ethdev.h>
#include "common.h"
#include "stats.h"

void print_ether_stats(volatile struct ether_stats *a_ether_stats)
{
    unsigned int i;
    volatile uint64_t rx_pkts_total = 0;
    volatile uint64_t tx_pkts_total = 0;
    volatile uint64_t ebcom_num_total = 0;
    volatile uint64_t ebcom_eth_num_total = 0;
    volatile uint64_t other_eth_num_total = 0;
    volatile uint64_t ebcom_drop_num_total = 0;
    volatile uint64_t eth_num_total = 0;

    for (i = 0; i < WORKER_MAX_NUM; i++) { // TODO: remove hardcode
        rx_pkts_total += a_ether_stats->rx_pkts[i];
    }
    for (i = 0; i < WORKER_MAX_NUM; i++) { // TODO: remove hardcode
        tx_pkts_total += a_ether_stats->tx_pkts[i];
    }

    RTE_LOG(INFO, PP_SERVER, "pp_stats: rx_pkts_total:%"PRIu64", tx_pkts_total:%"PRIu64"\n", rx_pkts_total, tx_pkts_total);

    for (i = 0; i < WORKER_MAX_NUM; i++) {
        if ((0 != a_ether_stats->ebcom_eth_num[i]) || (0 != a_ether_stats->other_eth_num[i]))  {
            RTE_LOG(INFO, PP_SERVER, "pp_stats: Worker %"PRIu32", ebcom_eth_num:%"PRIu64", other_eth_num:%"PRIu64"\n",
                    i, a_ether_stats->ebcom_eth_num[i], a_ether_stats->other_eth_num[i]);
        }
        ebcom_num_total += a_ether_stats->ebcom_num[i];
        ebcom_eth_num_total += a_ether_stats->ebcom_eth_num[i];
        other_eth_num_total += a_ether_stats->other_eth_num[i];
        ebcom_drop_num_total += a_ether_stats->ebcom_drop_num[i];
    }

    eth_num_total = ebcom_eth_num_total + other_eth_num_total;
    RTE_LOG(INFO, PP_SERVER, "pp_stats: ebcom_num_total:%"PRIu64", ebcom_drop_num_total:%"PRIu64", ebcom_eth_num_total:%"PRIu64", "
            "other_eth_num_total:%"PRIu64", eth_num_total:%"PRIu64"\n",
            ebcom_num_total, ebcom_drop_num_total, ebcom_eth_num_total,
            other_eth_num_total, eth_num_total);
}
