#include "dispatch_lib.h"
// Include necessary DPDK and standard headers
#include <rte_mbuf.h>
#include <stdint.h>
#include <string.h> // For memcpy, if used in the implementations

#include "stats.h"
#include <sys/time.h>
#include "sensingMessage.h"

volatile struct ether_stats a_ether_stats;

/* structures used for segment assemble */
extern bool new_assemble_method;
struct mbuf_entry {
    uint16_t segIndex;
    struct rte_mbuf *m;
    SLIST_ENTRY(mbuf_entry) next;
};

struct mbuf_list_control {
    uint32_t noOfSegs;
    uint16_t noOfReceivedSegs;
    SLIST_HEAD(, mbuf_entry) mbuf_list_head;
};

/* Assemble list for segment assemble, one list for each worker*/
static struct mbuf_list_control assembleList[WORKER_MAX_NUM];

/* recieve data part */
void dumpSegmentInfo(unsigned worker_id, struct rte_mbuf *m)
{
    ebcom_mp_t *mp = mbuf_ebc_mp_hdr(m);
    ebcom_idl_t *ebcomidlHdrp = (ebcom_idl_t *)mp;

    RTE_LOG(WARNING, PP_SERVER, "worker_id: %d, seqNo %d, segIndex %d\n", worker_id, rte_be_to_cpu_32(ebcomidlHdrp->seqNo), ebcomidlHdrp->segIndex);

    return;
}

/**
 * @brief Receiver of an EBCom Packet mbuf
 *
 * This function is called by the RX Port Task for each mbuf that is an ebcom
 * packet. EBCom framework will sort and reassemble incoming EBCom packets to
 * complete transmissions before handing to the next "instance"
 *
 * @param m    Pointer to received mbuf
 */
uint32_t ebc_rx_assemble(struct lcore_params *p, struct rte_mbuf *m, uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay)
{
    const unsigned worker_id = p->worker_id;
    ebcom_mp_t *mp = mbuf_ebc_mp_hdr(m);

    m->l3_len = EBCOM_HDR_LEN;
    if (mp->signo == 0)
    {
        ebcom_idl_t *ebcomidlHdrp = (ebcom_idl_t *)mp;
        uint8_t *idl_payload_ptr = ((uint8_t *)mp) + EBCOM_HDR_LEN;
        uint16_t this_package_data_len = rte_be_to_cpu_16(ebcomidlHdrp->ebcom_len) - EBCOM_HDR_LEN;

        /* if Short Data Without Segmentation */
        if (unlikely(ebcomidlHdrp->nrOfSegs == 0))
        {
            if (*idl_rx_dyna_mem_ptr != NULL)
            {
                // printf("err, idl_rx_dyna_mem_ptr is not null \n");
                // ebc_err_num++; TODO
                rte_free(*idl_rx_dyna_mem_ptr);
                a_ether_stats.ebcom_drop_num[worker_id]++;
                *idl_rx_dyna_mem_ptr = NULL;
            }
            *idl_rx_dyna_mem_ptr = rte_calloc("mln_malloc", 1, rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2, 64);
            rte_memcpy(*idl_rx_dyna_mem_ptr, idl_payload_ptr, this_package_data_len);
            if (timeDelay) {
                struct timeval localTimestamp;
                gettimeofday(&localTimestamp, NULL);
                localTimestamp.tv_sec = localTimestamp.tv_sec - timeDelay;
                sensingAllocIndS* payload_p = (sensingAllocIndS *)(*idl_rx_dyna_mem_ptr);
                payload_p->timestampUTCSecondL = rte_cpu_to_be_32(localTimestamp.tv_usec);
                payload_p->timestampUTCSecondM = rte_cpu_to_be_32(localTimestamp.tv_sec);
                // printf("Current *** tiemdelay:%d localTimestamp.tv_sec: 0x%x  localTimestamp.tv_usec: 0x%x\n",timeDelay, payload_p->timestampUTCSecondM, payload_p->timestampUTCSecondL);
            }
            a_ether_stats.ebcom_num[worker_id]++;
            return rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2;
        }
        /* if Long Data with Segmentation */
        else
        {
            uint8_t *rxbuff;
            /* if this package is First Package */
            if (ebcomidlHdrp->nrOfSegs == ebcomidlHdrp->segIndex)
            {
                if (*idl_rx_dyna_mem_ptr != NULL)
                {
                    // printf("err, idl_rx_dyna_mem_ptr is not null, drop old ptr \n");
                    // ebc_err_num++; TODO
                    rte_free(*idl_rx_dyna_mem_ptr);
                    a_ether_stats.ebcom_drop_num[worker_id]++;
                    *idl_rx_dyna_mem_ptr = NULL;
                }
                *idl_rx_dyna_mem_ptr = rte_calloc("mln_malloc", 1, rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2, 64);
                rxbuff = *idl_rx_dyna_mem_ptr + (ebcomidlHdrp->nrOfSegs - 1) * MAX_IDL_PAYLOAD_BYTES_LENGTH;
                rte_memcpy(rxbuff, idl_payload_ptr, this_package_data_len);
            }
            /* if this package is Last Package */
            else if (ebcomidlHdrp->segIndex == 1)
            {
                if (*idl_rx_dyna_mem_ptr == NULL)
                {
                    // printf("error: idl_rx_dyna_mem_ptr is NULL \n");
                    // ebc_err_num++; TODO
                    return 0;
                }
                rte_memcpy(*idl_rx_dyna_mem_ptr, idl_payload_ptr, this_package_data_len);
                a_ether_stats.ebcom_num[worker_id]++;
                return rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2;
            }
            /* this package is NOT First and NOT Last Package */
            else
            {
                if (*idl_rx_dyna_mem_ptr == NULL)
                {
                    // printf("error: idl_rx_dyna_mem_ptr is NULL \n");
                    // ebc_err_num++; TODO
                    return 0;
                }
                rxbuff = *idl_rx_dyna_mem_ptr + (ebcomidlHdrp->segIndex - 1) * MAX_IDL_PAYLOAD_BYTES_LENGTH;
                rte_memcpy(rxbuff, idl_payload_ptr, this_package_data_len);
            }
        }
    }
    else
    {
        printf("---Unknown EBCom Packet---\n");
    }
    return 0;
}

uint32_t ebc_rx_assemble_new(struct lcore_params *p, struct rte_mbuf *m, uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay)
{
    const unsigned worker_id = p->worker_id;
    ebcom_mp_t *mp = mbuf_ebc_mp_hdr(m);
    struct mbuf_entry *mbuf_p = NULL;
    struct mbuf_entry *tmp = NULL;

    m->l3_len = EBCOM_HDR_LEN;
    if (mp->signo == 0)
    {
        ebcom_idl_t *ebcomidlHdrp = (ebcom_idl_t *)mp;
        uint8_t *idl_payload_ptr = ((uint8_t *)mp) + EBCOM_HDR_LEN;
        uint16_t this_package_data_len = rte_be_to_cpu_16(ebcomidlHdrp->ebcom_len) - EBCOM_HDR_LEN;
        uint32_t framesize = rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2;

        /* if Short Data Without Segmentation */
        if (unlikely(ebcomidlHdrp->nrOfSegs == 0))
        {
            if (!SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head))
            {
                // printf("err, idl_rx_dyna_mem_ptr is not null \n");
                // ebc_err_num++; TODO
                /* Anyway, we should free all dataInd segments in assemble list */
                RTE_LOG(ERR, PP_SERVER, "Discarding incompletely received segments because the following segment is coming\n");
                dumpSegmentInfo(worker_id, m);
                while (!SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
                    tmp = SLIST_FIRST(&assembleList[worker_id].mbuf_list_head);
                    RTE_LOG(ERR, PP_SERVER, "Discarding incompletely received segments\n");
                    dumpSegmentInfo(worker_id, tmp->m);
                    SLIST_REMOVE_HEAD(&assembleList[worker_id].mbuf_list_head, next);
                    rte_pktmbuf_free(tmp->m);
                    free(tmp);
                }
                assembleList[worker_id].noOfSegs = 0;
                assembleList[worker_id].noOfReceivedSegs = 0;
                a_ether_stats.ebcom_drop_num[worker_id] = a_ether_stats.ebcom_drop_num[worker_id] + 1;
            }
            *idl_rx_dyna_mem_ptr = rte_calloc("mln_malloc", 1, rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2, 64);
            memcpy(*idl_rx_dyna_mem_ptr, idl_payload_ptr, this_package_data_len);
            if (timeDelay) {
                struct timeval localTimestamp;
                gettimeofday(&localTimestamp, NULL);
                localTimestamp.tv_sec = localTimestamp.tv_sec - timeDelay;
                sensingAllocIndS* payload_p = (sensingAllocIndS *)(*idl_rx_dyna_mem_ptr);
                payload_p->timestampUTCSecondL = rte_cpu_to_be_32(localTimestamp.tv_usec);
                payload_p->timestampUTCSecondM = rte_cpu_to_be_32(localTimestamp.tv_sec);
                // printf("Current *** tiemdelay:%d localTimestamp.tv_sec: 0x%x  localTimestamp.tv_usec: 0x%x\n",timeDelay, payload_p->timestampUTCSecondM, payload_p->timestampUTCSecondL);
            }
            rte_pktmbuf_free(m);
            a_ether_stats.ebcom_num[worker_id] = a_ether_stats.ebcom_num[worker_id] + 1;
            return framesize;
        }
        /* if Long Data with Segmentation */
        else
        {
            uint8_t *rxbuff;
            /* if this package is First Package */
            if (ebcomidlHdrp->nrOfSegs == ebcomidlHdrp->segIndex)
            {
                /* The first segment, put in as the head of the segment list*/
                /* Check if there is any other segments that belong to former data
                * Record the header info in the log */
                if (!SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
                    a_ether_stats.ebcom_drop_num[worker_id] = a_ether_stats.ebcom_drop_num[worker_id] + 1;
                    RTE_LOG(ERR, PP_SERVER, "Discarding incompletely received segments because the following segment is coming\n");
                    dumpSegmentInfo(worker_id, m);
                }
                while (!SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
                    tmp = SLIST_FIRST(&assembleList[worker_id].mbuf_list_head);
                    RTE_LOG(ERR, PP_SERVER, "Discarding incompletely received segments\n");
                    dumpSegmentInfo(worker_id, tmp->m);
                    SLIST_REMOVE_HEAD(&assembleList[worker_id].mbuf_list_head, next);
                    rte_pktmbuf_free(tmp->m);
                    free(tmp);
                }
                assembleList[worker_id].noOfSegs = 0;
                assembleList[worker_id].noOfReceivedSegs = 0;

                mbuf_p = calloc(1, sizeof(struct mbuf_entry));
                if (mbuf_p == NULL) {
                    printf("Alloc mbuf entry failed\n");
                    return 0;
                }
                mbuf_p->segIndex = ebcomidlHdrp->segIndex;
                mbuf_p->m = m;
                SLIST_INSERT_HEAD(&assembleList[worker_id].mbuf_list_head, mbuf_p, next);
                assembleList[worker_id].noOfSegs = ebcomidlHdrp->nrOfSegs;
                assembleList[worker_id].noOfReceivedSegs = 1;
                return 0;
            }
            /* if this package is Last Package */
            else if (ebcomidlHdrp->segIndex == 1)
            {
                /* Firstly check whether there are other segments received. */
                if (SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
                    RTE_LOG(ERR, PP_SERVER, "No former segments received before last segment\n");
                    rte_pktmbuf_free(m);
                    assembleList[worker_id].noOfSegs = 0;
                    assembleList[worker_id].noOfReceivedSegs = 0;
                    return 0;
                }
                mbuf_p = calloc(1, sizeof(struct mbuf_entry));
                if (mbuf_p == NULL) {
                    printf("Alloc mbuf entry failed\n");
                    goto err_exit;
                }
                mbuf_p->segIndex = ebcomidlHdrp->segIndex;
                mbuf_p->m = m;
                SLIST_INSERT_HEAD(&assembleList[worker_id].mbuf_list_head, mbuf_p, next);
                assembleList[worker_id].noOfReceivedSegs++;

                framesize = rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2;

                /* Check whether all the segments are received
                * If yes, assemble them.
                * If no, discard it and the segments in segment list. */
                if (assembleList[worker_id].noOfSegs == assembleList[worker_id].noOfReceivedSegs)
                {
                    *idl_rx_dyna_mem_ptr = rte_calloc("mln_malloc", 1, rte_be_to_cpu_16(ebcomidlHdrp->bufferSizeInWords) * 2, 64);
                    SLIST_FOREACH(tmp, &assembleList[worker_id].mbuf_list_head, next) {
                        mp = mbuf_ebc_mp_hdr(tmp->m);
                        ebcomidlHdrp = (ebcom_idl_t *)mp;
                        idl_payload_ptr = ((uint8_t *)mp) + EBCOM_HDR_LEN;
                        this_package_data_len = rte_be_to_cpu_16(ebcomidlHdrp->ebcom_len) - EBCOM_HDR_LEN;
                        rxbuff = *idl_rx_dyna_mem_ptr + (tmp->segIndex - 1) * MAX_IDL_PAYLOAD_BYTES_LENGTH;
                        memcpy(rxbuff, idl_payload_ptr, this_package_data_len);
                    }
                    /* Free segments after assemble*/
                    while (!SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
                        tmp = SLIST_FIRST(&assembleList[worker_id].mbuf_list_head);
                        SLIST_REMOVE_HEAD(&assembleList[worker_id].mbuf_list_head, next);
                        rte_pktmbuf_free(tmp->m);
                        free(tmp);
                    }
                    assembleList[worker_id].noOfSegs = 0;
                    assembleList[worker_id].noOfReceivedSegs = 0;

                    a_ether_stats.ebcom_num[worker_id] = a_ether_stats.ebcom_num[worker_id] + 1;
                    return framesize;
                }
                else {
                    RTE_LOG(ERR, PP_SERVER, "Should not be here!! noOfSegs %d, noOfReceivedSegs %d\n", assembleList[worker_id].noOfSegs, assembleList[worker_id].noOfReceivedSegs);
                    goto err_exit;
                }
            }
            /* this package is NOT First and NOT Last Package */
            else
            {
                /* We assume the segments are received in sequence.
                 * We can improve this later.
                 * Check if the first segment is received.
                 * If yes, insert this segment in the segment list.
                 * If no, discard it.*/
                /* Firstly check whether there are other segments received. */
                if (SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
                    RTE_LOG(ERR, PP_SERVER, "No former segments received!\n");
                    rte_pktmbuf_free(m);
                    assembleList[worker_id].noOfSegs = 0;
                    assembleList[worker_id].noOfReceivedSegs = 0;
                    return 0;
                }
                mbuf_p = calloc(1, sizeof(struct mbuf_entry));
                if (mbuf_p == NULL) {
                    printf("Alloc mbuf entry failed\n");
                    goto err_exit;
                }
                mbuf_p->segIndex = ebcomidlHdrp->segIndex;
                mbuf_p->m = m;
                SLIST_INSERT_HEAD(&assembleList[worker_id].mbuf_list_head, mbuf_p, next);
                assembleList[worker_id].noOfReceivedSegs++;
                return 0;
            }
        }
    }
    else
    {
        printf("---Unknown EBCom Packet---\n");
    }
    return 0;

err_exit:
    /*We should free all former segments received*/
    while (!SLIST_EMPTY(&assembleList[worker_id].mbuf_list_head)) {
        tmp = SLIST_FIRST(&assembleList[worker_id].mbuf_list_head);
        SLIST_REMOVE_HEAD(&assembleList[worker_id].mbuf_list_head, next);
        rte_pktmbuf_free(tmp->m);
        free(tmp);
    }
    return 0;
}

uint32_t eth_rx_dispatch(struct lcore_params *p, struct rte_mbuf *pkt, uint64_t tsc,
                            uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay)
{
    const unsigned worker_id = p->worker_id;
    struct rte_mbuf *m = pkt;
    uint16_t port_id = m->port;
    unsigned eth_type = update_mbuf_l2_attribs(m, tsc, port_id);
    uint32_t data_len = 0;

    switch (eth_type)
    {
    case ETHER_TYPE_EBC:
        a_ether_stats.ebcom_eth_num[worker_id]++;
        data_len = ebc_rx_assemble(p, m, idl_rx_dyna_mem_ptr, timeDelay);
        if (data_len != 0)
        {
            rte_pktmbuf_free(m);
            return data_len;
        }
        break;
    default:
        a_ether_stats.other_eth_num[worker_id]++;
        break;
    }
    rte_pktmbuf_free(m);
    return 0;
}

uint32_t eth_rx_dispatch_new(struct lcore_params *p, struct rte_mbuf *pkt, uint64_t tsc,
                            uint8_t **idl_rx_dyna_mem_ptr, uint64_t timeDelay)
{
    const unsigned worker_id = p->worker_id;
    struct rte_mbuf *m = pkt;
    uint16_t port_id = m->port;
    unsigned eth_type = update_mbuf_l2_attribs(m, tsc, port_id);
    uint32_t data_len = 0;

    switch (eth_type)
    {
    case ETHER_TYPE_EBC:
        a_ether_stats.ebcom_eth_num[worker_id] = a_ether_stats.ebcom_eth_num[worker_id] + 1;
        data_len = ebc_rx_assemble_new(p, m, idl_rx_dyna_mem_ptr, timeDelay);
        if (data_len != 0)
        {
            return data_len;
        }
        break;
    default:
        a_ether_stats.other_eth_num[worker_id] = a_ether_stats.other_eth_num[worker_id] + 1;
        break;
    }
    return 0;
}
