
#ifndef _MLN_PCAPNG_H_
#define _MLN_PCAPNG_H_

#ifdef __cplusplus
extern "C" {
#endif

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

#include <rte_ethdev.h>
#include <rte_ether.h>
#include <rte_mbuf.h>
#include <rte_mempool.h>
#include <rte_net.h>
#include <rte_pcapng.h>
#include <rte_malloc.h>

#include <pcap/pcap.h>
#include "stats.h"

//#define FILES_NUM 3
//struct mln_pcapng_files {
//    static rte_pcapng_t *pcapng[FILES_NUM];
//};

int mln_pcapng_init(uint16_t nb_ports, unsigned int num_mbufs);
void mln_pcapng_uninit(void);
int mln_pcapng_write_rx_packets(uint16_t port_id,
        uint32_t queue,
        struct lcore_params *p,
        struct rte_mbuf *mbfs[],
        const uint16_t nb_packets);
int mln_pcapng_write_tx_packets(uint16_t port_id,
        uint32_t queue,
        struct lcore_params *p,
        struct rte_mbuf *mbfs[],
        const uint16_t nb_packets);


#ifdef __cplusplus
}
#endif

#endif /* _MLN_PCAPNG_H_ */
