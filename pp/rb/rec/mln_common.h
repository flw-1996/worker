#ifndef _MLN_COMMON_H_
#define _MLN_COMMON_H_


#include <rte_ring.h>
#include <rte_mempool.h>
#include <rte_log.h>
#include <rte_eal.h>
#include <rte_ethdev.h>
#include <rte_cycles.h>
#include <rte_malloc.h>
#include <rte_debug.h>

#define RTE_LOGTYPE_DISTRAPP RTE_LOGTYPE_USER1
#define MAX_SCENARIO_NAME_LENGTH 70

struct lcore_params {
  unsigned worker_id;
  struct rte_distributor *d;
  struct rte_ring *rx_dist_ring;
  struct rte_ring *dist_tx_ring;
  struct rte_mempool *mem_pool;
};

#define ID_START 0
#define ID_NUM 3
// #define WORKER_RING_SZ (65536 * 4) DISTRAPP: lcore_distributor_vlan:Packet loss due to full out ring
#define WORKER_RING_SZ (65536 * 16)
struct ebcom_handler {
    struct rte_ring *ring[ID_NUM] __rte_cache_aligned;
    uint16_t id[ID_NUM] __rte_cache_aligned;
};

void ebcom_handler_init();
void ebcom_worker_dispatch(struct rte_mbuf *buf);

#endif /* _MLN_COMMON_H_ */
