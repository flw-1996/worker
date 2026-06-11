#ifndef _MLN_TRACE_H_
#define _MLN_TRACE_H_


#ifdef __cplusplus
extern "C" {
#endif

#include <rte_trace_point.h>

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



#ifdef __cplusplus
}
#endif

#endif /* _MLN_TRACE_H_ */
