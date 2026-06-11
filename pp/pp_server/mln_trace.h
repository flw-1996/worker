#ifndef _MLN_TRACE_H_
#define _MLN_TRACE_H_


#ifdef __cplusplus
extern "C" {
#endif

#include <rte_trace_point.h>

RTE_TRACE_POINT_FP(
    mln_mbuf_vlan_diff,
    RTE_TRACE_POINT_ARGS(const unsigned core_id, const unsigned worker_id, uint16_t old_vlan, uint16_t new_vlan),
    rte_trace_point_emit_u32(core_id);
    rte_trace_point_emit_u32(worker_id);
    rte_trace_point_emit_u16(old_vlan);
    rte_trace_point_emit_u16(new_vlan);
)

RTE_TRACE_POINT(
    mln_trace_mbuf,
    RTE_TRACE_POINT_ARGS(const char *core_name, const unsigned id,
        unsigned int num, unsigned int i, void* mbuf_ptr,
        uint16_t vlan_tci, uint32_t hashusr),
    rte_trace_point_emit_string(core_name);
    rte_trace_point_emit_u32(id);
    rte_trace_point_emit_u32(num);
    rte_trace_point_emit_u32(i);
    rte_trace_point_emit_ptr(mbuf_ptr);
    rte_trace_point_emit_u16(vlan_tci);
    rte_trace_point_emit_u32(hashusr);
)

RTE_TRACE_POINT(
    mln_trace_workerdetail,
    RTE_TRACE_POINT_ARGS(const char* core_name, const unsigned id,
        uint32_t total_pkt, uint32_t assembled_frame),
    rte_trace_point_emit_string(core_name);
    rte_trace_point_emit_u32(id);
    rte_trace_point_emit_u32(total_pkt);
    rte_trace_point_emit_u32(assembled_frame);
)

#ifdef __cplusplus
}
#endif

#endif /* _MLN_TRACE_H_ */
