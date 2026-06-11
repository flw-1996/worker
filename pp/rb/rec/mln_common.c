
#include "mln_common.h"

struct ebcom_handler a_ebcom_handler;

void ebcom_handler_init()
{
    uint16_t i;

    for (i = 0; i < ID_NUM; i++)
    {
        char ring_name[10];
        snprintf(ring_name, sizeof(ring_name), "w_ring_%u", i);

        struct rte_ring *worker_ring;
        worker_ring = rte_ring_create(ring_name, WORKER_RING_SZ, rte_socket_id(), RING_F_SC_DEQ | RING_F_SP_ENQ);
        if (worker_ring == NULL)
            rte_exit(EXIT_FAILURE, "Cannot create worker ring %u\n", i);

        a_ebcom_handler.ring[i] = worker_ring;
        a_ebcom_handler.id[i] = ID_START + i;
        RTE_LOG(DEBUG, DISTRAPP, "Ring:%s, id:%u\n", ring_name, a_ebcom_handler.id[i]);
    }
}

void ebcom_worker_dispatch(struct rte_mbuf *buf)
{
//  uint16_t i;
//  uint16_t current_vlanID;
//    current_vlanID = buf->vlan_tci & 0x0FFF;
//    if ((current_vlanID < ID_START) || (current_vlanID > (ID_START + ID_NUM - 1)))
//    {
//        RTE_LOG_DP(DEBUG, DISTRAPP, "Vlanid %u is invalid!\n", current_vlanID);
////        rte_panic("Failed to get message buffer\n");
//    }
//    if (a_ebcom_handler.id[current_vlanID - ID_START] == current_vlanID)
//    {
//        struct rte_ring *worker_ring = a_ebcom_handler.ring[current_vlanID - ID_START];
//        uint16_t sent = rte_ring_enqueue_burst(worker_ring, (void *)buf, 1, NULL);
//        app_stats.dist.sent_pkts += sent;
//        if (unlikely(sent < nb_ret)) {
//            app_stats.dist.enqdrop_pkts += nb_ret - sent;
//            RTE_LOG(DEBUG, DISTRAPP,
//                    "%s:Packet loss due to full out ring\n",
//                    __func__);
//            while (sent < nb_ret)
//                rte_pktmbuf_free(bufs[sent++]);
//        }
//    }
}
