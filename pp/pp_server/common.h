#ifndef _COMMON_H
#define _COMMON_H

#include <rte_ring.h>
#include <rte_mempool.h>
#include <rte_log.h>
#include <rte_eal.h>
#include <rte_ethdev.h>
#include <rte_cycles.h>
#include <rte_malloc.h>
#include <rte_debug.h>

#define RTE_LOGTYPE_PP_SERVER   RTE_LOGTYPE_USER1

struct lcore_params
{
    uint32_t worker_id;
    struct rte_distributor *d;
    struct rte_ring *rx_dist_ring;
    struct rte_ring *dist_tx_ring;
    struct rte_mempool *mem_pool;
    struct rte_mempool *ebcom_pool;
};

#define ID_START 1600
#define ID_NUM 12
#define WORKER_RING_SZ (65536 * 4)
struct ebcom_handler {
    struct rte_ring *ring[ID_NUM] __rte_cache_aligned;
    uint16_t id[ID_NUM] __rte_cache_aligned;
};

void ebcom_handler_init();
//void ebcom_worker_dispatch(struct rte_mbuf *buf);

#endif /* _COMMON_H */
