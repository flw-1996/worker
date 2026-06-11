/* SPDX-License-Identifier: BSD-3-Clause
 * Copyright(C) 2020 Marvell International Ltd.
 */

#include <rte_trace_point_register.h>

#include "mln_trace.h"

RTE_TRACE_POINT_REGISTER(mln_mbuf_vlan_diff,
    mln.mbuf.vlan.diff)

RTE_TRACE_POINT_REGISTER(mln_trace_mbuf,
    mln.trace.mbuf)

RTE_TRACE_POINT_REGISTER(mln_trace_workerdetail,
    mln.trace.workerdetail)
