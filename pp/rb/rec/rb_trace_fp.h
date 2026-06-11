#ifndef _MLN_TRACE_FP_H_
#define _MLN_TRACE_FP_H_


#ifdef __cplusplus
extern "C" {
#endif

#include <rte_trace_point.h>


RTE_TRACE_POINT(
       mln_trace_string,
       RTE_TRACE_POINT_ARGS(const char *str),
       rte_trace_point_emit_string(str);
)

RTE_TRACE_POINT_FP(
    mln_trace_stats_fp,
    RTE_TRACE_POINT_ARGS(uint64_t worker_pkts, const char *worker_pkts_str),
  rte_trace_point_emit_u64(worker_pkts);
  rte_trace_point_emit_string(worker_pkts_str);
)

RTE_TRACE_POINT_FP(
    mln_trace_mempool_status_fp,
    RTE_TRACE_POINT_ARGS(const char *mempool_name, unsigned int avail_count, unsigned int in_use_count),
  rte_trace_point_emit_string(mempool_name);
  rte_trace_point_emit_u32(avail_count);
  rte_trace_point_emit_u32(in_use_count);
)

RTE_TRACE_POINT_FP(
    mln_trace_mbuf_fp,
    RTE_TRACE_POINT_ARGS(const char *core_name, const unsigned id, uint16_t port, unsigned int num, unsigned int i, void* mbuf_ptr,
        uint16_t vlan_tci, uint32_t hashusr),
  rte_trace_point_emit_string(core_name);
  rte_trace_point_emit_u32(id);
  rte_trace_point_emit_u16(port);
  rte_trace_point_emit_u32(num);
  rte_trace_point_emit_u32(i);
    rte_trace_point_emit_ptr(mbuf_ptr);
    rte_trace_point_emit_u16(vlan_tci);
    rte_trace_point_emit_u32(hashusr);
)

RTE_TRACE_POINT_FP(
    mln_trace_mbuf_free_fp,
  RTE_TRACE_POINT_ARGS(const char *core_name, const unsigned id, uint64_t mbuf_ptr),
  rte_trace_point_emit_string(core_name);
  rte_trace_point_emit_u32(id);
  rte_trace_point_emit_u64(mbuf_ptr);
)

RTE_TRACE_POINT_FP(
    mln_trace_mbuf_error_fp,
  RTE_TRACE_POINT_ARGS(const char *error),
  rte_trace_point_emit_string(error);
)



RTE_TRACE_POINT_FP(
  mln_func_fp,
  RTE_TRACE_POINT_ARGS(const char *func_name, uint32_t line_no),
  rte_trace_point_emit_string(func_name);
  rte_trace_point_emit_u32(line_no);
)

RTE_TRACE_POINT_FP(
  mln_void_fp,
  RTE_TRACE_POINT_ARGS(void),
)

RTE_TRACE_POINT_FP(
  mln_test_fp,
  RTE_TRACE_POINT_ARGS(uint8_t dev_id, uint8_t port_id),
  rte_trace_point_emit_u8(dev_id);
  rte_trace_point_emit_u8(port_id);
)

RTE_TRACE_POINT_FP(
  mln_fdata_fp,
  RTE_TRACE_POINT_ARGS(int done, uint32_t evdev_service_id, uint32_t rxadptr_service_id, uint32_t txadptr_service_id, bool rx_single, bool tx_single, bool sched_single, uint64_t rx_core, uint64_t tx_core, uint64_t sched_core, uint64_t worker_core),
  rte_trace_point_emit_int(done);
  rte_trace_point_emit_u32(evdev_service_id);
  rte_trace_point_emit_u32(rxadptr_service_id);
  rte_trace_point_emit_u32(txadptr_service_id);
  rte_trace_point_emit_u8(rx_single);
  rte_trace_point_emit_u8(tx_single);
  rte_trace_point_emit_u8(sched_single);
  rte_trace_point_emit_u64(rx_core);
  rte_trace_point_emit_u64(tx_core);
  rte_trace_point_emit_u64(sched_core);
  rte_trace_point_emit_u64(worker_core);
)


RTE_TRACE_POINT_FP(
  mln_dequeue_fp,
  RTE_TRACE_POINT_ARGS(uint8_t dev_id, uint8_t port_id, uint16_t nb_rx),
  rte_trace_point_emit_u8(dev_id);
  rte_trace_point_emit_u8(port_id);
  rte_trace_point_emit_u16(nb_rx);
)

RTE_TRACE_POINT_FP(
  mln_event_fp,
  RTE_TRACE_POINT_ARGS(uint16_t i, uint64_t mbuf_ptr, uint8_t queue_id, uint32_t flow_id, uint8_t op, uint8_t sched_type),
  rte_trace_point_emit_u16(i);
  rte_trace_point_emit_u64(mbuf_ptr);
  rte_trace_point_emit_u8(queue_id);
  rte_trace_point_emit_u32(flow_id);
  rte_trace_point_emit_u8(op);
  rte_trace_point_emit_u8(sched_type);
)

RTE_TRACE_POINT_FP(
  mln_ether_mac_addr_fp,
  RTE_TRACE_POINT_ARGS(uint8_t src0,uint8_t src1, uint8_t src2,uint8_t src3, uint8_t src4,uint8_t src5,
                       uint8_t dst0,uint8_t dst1, uint8_t dst2,uint8_t dst3, uint8_t dst4,uint8_t dst5),
  rte_trace_point_emit_u8(src0);
  rte_trace_point_emit_u8(src1);
  rte_trace_point_emit_u8(src2);
  rte_trace_point_emit_u8(src3);
  rte_trace_point_emit_u8(src4);
  rte_trace_point_emit_u8(src5);
  rte_trace_point_emit_u8(dst0);
  rte_trace_point_emit_u8(dst1);
  rte_trace_point_emit_u8(dst2);
  rte_trace_point_emit_u8(dst3);
  rte_trace_point_emit_u8(dst4);
  rte_trace_point_emit_u8(dst5);
)



RTE_TRACE_POINT_FP(
        mln_idl_header,
        RTE_TRACE_POINT_ARGS(
            uint8_t rpt,              ///< Revision + Prim Type
            uint8_t svc,              ///< Service Control
            uint16_t ebcom_len,       ///< EBCom Header + Payload
            uint8_t seq,              ///< Sequence
            uint8_t ctrl,             ///< Control
                                      //        uint32_t xcep_n_qid,       ///< TID (Tor ID) and QID (Queue ID)
                                      //        uint8_t r,                ///< Reserved
                                      //        uint8_t trace,            ///< Token Trace Mask
            uint16_t signo,          ///< Tnythrd Modes
            uint32_t seqNo,             /* IDL2 data sending sequence # from 0 to 0x7fffffffUL */
            uint16_t bufferSizeInWords, /* payload buffer size in words(2 bytes) */
            uint8_t nrOfSegs,      /* number of segmentations, 0 means no segmentation*/
            uint8_t segIndex      /* seg index */
            ),
        rte_trace_point_emit_u8(rpt);
        rte_trace_point_emit_u8(svc);
        rte_trace_point_emit_u16(ebcom_len);
        rte_trace_point_emit_u8(seq);
        rte_trace_point_emit_u8(ctrl);
        //  rte_trace_point_emit_u32(xcep_n_qid);
        //   rte_trace_point_emit_u8(r);
        //    rte_trace_point_emit_u8(trace);
        rte_trace_point_emit_u16(signo);
        rte_trace_point_emit_u32(seqNo);
        rte_trace_point_emit_u16(bufferSizeInWords);
        rte_trace_point_emit_u8(nrOfSegs);
        rte_trace_point_emit_u8(segIndex);
        )

RTE_TRACE_POINT_FP(
        mln_idl_header_seqNo,
        RTE_TRACE_POINT_ARGS(
            uint32_t seqNo             /* IDL2 data sending sequence # from 0 to 0x7fffffffUL */
            ),
        rte_trace_point_emit_u32(seqNo);
        )


RTE_TRACE_POINT_FP(
        mln_idl_payload,
        RTE_TRACE_POINT_ARGS(
            uint16_t sigNo,
            uint16_t sfn,
            uint16_t slotNo,
            uint16_t bbCellIndex,

            //        uint16_t txNId,
            //        uint16_t rxNId,
            //        uint16_t txBeamIndex,
            //        uint16_t sensingScanInterval,
            //        uint16_t sensingSeqId,

            uint32_t timestampUTCSecondL,
            uint32_t timestampUTCSecondM,
            uint16_t byteNo
            ),
        rte_trace_point_emit_u16(sigNo);
        rte_trace_point_emit_u16(sfn);
        rte_trace_point_emit_u16(slotNo);
        rte_trace_point_emit_u16(bbCellIndex);

        //  rte_trace_point_emit_u16(txNId);
        //  rte_trace_point_emit_u16(rxNId);
        //  rte_trace_point_emit_u16(txBeamIndex);
        //  rte_trace_point_emit_u16(sensingScanInterval);
        //  rte_trace_point_emit_u16(sensingSeqId);

        rte_trace_point_emit_u32(timestampUTCSecondL);
        rte_trace_point_emit_u32(timestampUTCSecondM);

        rte_trace_point_emit_u16(byteNo);
        )

RTE_TRACE_POINT_FP(
        mln_trace_msg,
        RTE_TRACE_POINT_ARGS(const char *msg),
        rte_trace_point_emit_string(msg);
        )





#ifdef __cplusplus
}
#endif

#endif /* _MLN_TRACE_FP_H_ */
