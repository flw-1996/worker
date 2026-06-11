#ifndef _DISPATCH_LIB_H_
#define _DISPATCH_LIB_H_

#include <stdint.h>
#include <rte_ether.h>  // struct ether_hdr
#include <rte_malloc.h> // for __rte_packed
#include <rte_mbuf.h>
#include "common.h"

#define RX_RING_SIZE 1024
// #define TX_RING_SIZE 1024

#define ETH_RX_DISPATCH_PREFETCH_OFFSET 5
#define EBCOM_PKT_MAX_SZ 2048
#define EBCOM_HDR_LEN 36

/* Ethernet frame type id for EBCom messages */
#define ETHER_TYPE_EBC 0xebc0
/* Ethernet frame types */
#define ETHER_TYPE_IPv4 0x0800 /**< IPv4 Protocol. */
#define ETHER_TYPE_IPv6 0x86DD /**< IPv6 Protocol. */
#define ETHER_TYPE_ARP 0x0806  /**< Arp Protocol. */
#define ETHER_TYPE_VLAN 0x8100 /**< IEEE 802.1Q VLAN tagging. */

#define TNYTHRD_MODE_DIRECT 0x0001
#define TNYTHRD_MODE_FASTBUF 0x0301

// #define BIG_ENDIAN(A) ((((uint16_t)(A) & 0x00ff) << 8) | (((uint16_t)(A) & 0xff00) >> 8))
#define BIG_ENDIAN_2(A, B) ((A << 8) | B)
#define BIG_ENDIAN_4(A, B, C, D) ((A << 24) | (B << 16) | (C << 8) | D)

/**
 * @brief Maximum Payload Length IDL2 Packet
 */
#define MAX_IDL_PAYLOAD_BYTES_LENGTH 1446

 /**
   * @brief Port id
   *
   * The port id is a common argument to many dpdk functions.
   */
typedef uint16_t portid_t;

/**
 * @brief Structure for TNYTHRD Mode Fastbuf
 */
typedef struct fastbuf_t {
    uint16_t segment;      ///< This segment number
    uint16_t tot_segments; ///< Total number of segments
    uint32_t size;         ///< Size
    uint32_t res  : 8;     ///< Not used
    uint32_t torq : 24;    ///< TOR ID + TOR Queue
    uint16_t res2;         ///< Not used
    uint16_t session_id;   ///< Current session id
} __rte_packed fastbuf_t;

/**
 * @brief Structure for TNYTHRD Mode Direct
*/
typedef struct direct_closure_t {
    uint8_t  args[10]; ///< Args
    uint8_t  mx;       ///< Module index
    uint8_t  fx;       ///< Function index within module/interface
    uint16_t trace;    ///< Trace Flags
    uint16_t nargs;    ///< Number of argument words
} __rte_packed direct_closure_t;


/**
 * @brief Union for TNYTHRD Modes
 */
union tnythrd_mode
{
    struct fastbuf_t fastbuf;       ///< Fast buffer message type
    struct direct_closure_t direct; ///< Direct closure message type
};

/**
 * @brief EBCom Header Structure
 */
typedef struct ebcom_mp_t
{
    uint8_t rpt;              ///< Revision + Prim Type
    uint8_t svc;              ///< Service Control
    uint16_t ebcom_len;       ///< EBCom Header + Payload
    uint8_t seq;              ///< Sequence
    uint8_t res[7];           ///< Reserved
    uint8_t ctrl;             ///< Control
    uint32_t xcep_n_qid : 24; ///< TID (Tor ID) and QID (Queue ID)
    uint8_t r;                ///< Reserved
    uint8_t trace;            ///< Token Trace Mask
    uint16_t signo;           ///< Tnythrd Modes
    union tnythrd_mode u;     ///< Structures for different Tnythrd modes
    uint8_t payload[];        ///< Payload
} __rte_packed ebcom_mp_t;

/**
 * @brief EBCom IDL2 Header Structure
 */
typedef struct ebcom_idl_t
{
    uint8_t rpt;                /* Revision + Prim Type */
    uint8_t svc;                /* Service Control */
    uint16_t ebcom_len;         /* EBCom Header + Payload */
    uint8_t seq;                /* Sequence */
    uint8_t res[7];             /* Reserved */
    uint8_t ctrl;               /* Control */
    uint32_t xcep_n_qid : 24;   /* TID (Tor ID) and QID (Queue ID) */
    uint8_t r;                  /* Reserved */
    uint8_t trace;              /* Token Trace Mask */
    uint16_t signo;             /* Tnythrd Modes */
    uint32_t extraData;         /* extra application data */
    uint32_t seqNo;             /* IDL2 data sending sequence # from 0 to 0x7fffffffUL */
    uint16_t msgNo;             /* inter-ME msgNum */
    uint16_t bufferSizeInWords; /* payload buffer size in words(2 bytes) */
    uint16_t sessionId : 8;     /* index to IDL rxSession and re-assembly buffer */
    uint16_t nrOfSegs : 8;      /* number of segmentations, 0 means no segmentation*/
    uint16_t segIndex : 8;      /* seg index */
    uint16_t srcDuId : 2;       /* source DU ID */
    uint16_t srcSnid : 2;       /* LPP_getSnid() */
    uint16_t prio : 2;          /* signal priority when it is sent from IDL2 to app */
    uint16_t padding : 2;       /* padding */
    uint8_t payload[];          /* Payload */
} __rte_packed ebcom_idl_t;

typedef struct SaveDataPtr
{
    uint8_t *dataPtr;
} SaveDataPtr;

static inline struct rte_ether_hdr *mbuf_l2_hdr(struct rte_mbuf *mbuf)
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
static inline unsigned update_mbuf_l2_attribs(struct rte_mbuf *m,
    uint64_t tsc,
    portid_t portid)
{
    struct rte_ether_hdr *eth = mbuf_l2_hdr(m);
    uint16_t etype = rte_be_to_cpu_16(eth->ether_type);

    // m->timestamp = tsc; // Put time stamp in mbuf header
    (void)tsc;
    m->port = portid;

    if (etype == ETHER_TYPE_VLAN)
    {
        m->l2_len = sizeof(struct rte_ether_hdr) + sizeof(struct rte_vlan_hdr);
        m->packet_type = RTE_PTYPE_L2_ETHER_VLAN;
        struct rte_vlan_hdr *vhdr = (struct rte_vlan_hdr *)(eth + 1);
        etype = rte_be_to_cpu_16(vhdr->eth_proto);
    }
    else
    {
        m->l2_len = sizeof(struct rte_ether_hdr);
        m->packet_type = RTE_PTYPE_L2_ETHER;
    }

    return etype;
}

// Count the total number of errors during the eth packet processing.
// uint64_t ebc_err_num = 0;

uint32_t ebc_rx_assemble(struct lcore_params *p, struct rte_mbuf *m, uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay);
uint32_t eth_rx_dispatch(struct lcore_params *p, struct rte_mbuf *pkt, uint64_t tsc,
                          uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay);
uint32_t eth_rx_dispatch_new(struct lcore_params *p, struct rte_mbuf *pkt, uint64_t tsc,
                          uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay);

#endif /* _DISPATCH_LIB_H_ */
