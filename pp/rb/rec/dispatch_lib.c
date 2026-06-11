#include "dispatch_lib.h"
#include <rte_mbuf.h>
#include <stdint.h>
#include <string.h>

#include "rb_trace_fp.h"

uint64_t ebcom_drop_num = 0;
uint64_t ebcom_num = 0;
uint64_t ebcom_eth_num = 0;
uint64_t other_eth_num = 0;

/* recieve data part */

struct rte_ether_hdr *mbuf_l2_hdr(struct rte_mbuf *mbuf)
{
    return rte_pktmbuf_mtod(mbuf, struct rte_ether_hdr *);
}

/**
 * @brief Get pointer to L3 header (passed L2 header)
 *
 * This function assumes mbuf->l2_len is correct
 *
 * @param mbuf   Pointer to mbuf
 *
 * @return Pointer to L3 header
 */
static inline void *mbuf_l3_hdr(struct rte_mbuf *mbuf)
{
    char *l2_hdr = (char *)mbuf_l2_hdr(mbuf);
    return l2_hdr + mbuf->l2_len;
}

/**
 * @brief Function to find start of EBCom msg in mbuf
 */
static inline ebcom_mp_t *mbuf_ebc_mp_hdr(struct rte_mbuf *mbuf)
{
    return (ebcom_mp_t *)mbuf_l3_hdr(mbuf);
}

/*
 * Update mbuf L2 attributes and return ethtype
 */
unsigned update_mbuf_l2_attribs(struct rte_mbuf *m,
                                uint64_t tsc,
                                portid_t portid)
{
    struct rte_ether_hdr *eth = mbuf_l2_hdr(m);
    uint16_t etype = rte_be_to_cpu_16(eth->ether_type);

    // m->timestamp = tsc; // Put time stamp in mbuf header
    m->port = portid;

    if (etype == ETHER_TYPE_VLAN) {
        m->l2_len = sizeof(struct rte_ether_hdr) + sizeof(struct rte_vlan_hdr);
        m->packet_type = RTE_PTYPE_L2_ETHER_VLAN;
        struct rte_vlan_hdr *vhdr = (struct rte_vlan_hdr *)(eth + 1);
        etype = rte_be_to_cpu_16(vhdr->eth_proto);
    } else {
        m->l2_len = sizeof(struct rte_ether_hdr);
        m->packet_type = RTE_PTYPE_L2_ETHER;
    }

    return etype;
}

