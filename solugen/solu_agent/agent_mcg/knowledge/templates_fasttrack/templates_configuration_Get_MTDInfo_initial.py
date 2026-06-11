
GET_MTDINFO_INITIAL_TEMPLATES = {
    "config_Get_MTDInfo_initial": 
        # function: 通过MTD循环采集各层调试信息(MAC/RLC/PDCP/DRA TDR统计) | Collect debug info via MTD in loop (MAC/RLC/PDCP/DRA TDR stats per cell)
        """
        l+ MtdInfo.log
        mr CELLDU
        ma CELLDU celldu= operationalState 1
        for $mo in CELLDU
        $celldu = ldn($mo)
        unset $current_cellid
        get  $celldu duCellID >  $current_cellid
        
        mr INSTANCENAME
        ma INSTANCENAME instanceName
        
        /diagm/mtd -in N_R4_1 debug -target dlMacNrPeIfC -fun DLMACNRPE_ELEMENTTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulMacNrPeIfC -fun ULMACNRPE_ELEMENTTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target dlRlcNrPeIfC -fun DLRLCNRPE_ELEMENTREACTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulRlcNrPeIfC -fun ULRLCNRPE_ELEMENTREACTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target dlPdcpNrPeIfC -fun DLPDCPNRPE_ELEMENTNRTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulPdcpNrPeIfC -fun ULPDCPNRPE_ELEMENTNRTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target dlL1NrMdbfUPeIfC_0 -fun DLL1NRMDBFUPE_MTDACTOR_getOms() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target dlL1NrMdbfUPeIfC_1 -fun DLL1NRMDBFUPE_MTDACTOR_getOms() -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPrachCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPrachCoordOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPrachCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPrachCoordOm(1) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPucchCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPucchCoordOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPucchCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPucchCoordOm(1) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschCoordOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschCoordOm(1) -dest RTS_WAIT
        
        ###can't get right output
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschPwrMeasOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschPwrMeasOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschPwrMeasOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschPwrMeasOm(1) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getMeasCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getMeasCoordOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getMeasCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getMeasCoordOm(1) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsCoordOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsCoordOm(1) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsSesOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsSesOm(1) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsSesOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsSesOm(1) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getBbmTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getBbrhTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getTdrStatsCell($current_cellid) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target draDlNrMdbfCeIfC -fun DRADLNRMDBFCE_XBMPARALLELREACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target draDlNrMdbfCeIfC -fun DRADLNRMDBFCE_XBMPARALLELREACTOR_getTdrStatsBbm() -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_getTdrStatsBbm() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_getTdrStatsCell($current_cellid) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target upcUeDlNrCeIfC -fun UPCUEDLNRCE_XBMPARALLELREACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target upcUeDlNrCeIfC -fun UPCUEDLNRCE_XBMPARALLELREACTOR_getTdrStatsBbm() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target upcUeDlNrCeIfC -fun UPCUEDLNRCE_XBMPARALLELREACTOR_getTdrStatsCell($current_cellid) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_1 debug -target upcUeUlNrCeIfC -fun UPCUEULNRCE_XBMPARALLELREACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target upcUeUlNrCeIfC -fun UPCUEULNRCE_XBMPARALLELREACTOR_getTdrStatsBbm() -dest RTS_WAIT
        /diagm/mtd -in N_R4_1 debug -target upcUeUlNrCeIfC -fun UPCUEULNRCE_XBMPARALLELREACTOR_getTdrStatsCell($current_cellid) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target dlMacNrPeIfC -fun DLMACNRPE_ELEMENTTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulMacNrPeIfC -fun ULMACNRPE_ELEMENTTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target dlRlcNrPeIfC -fun DLRLCNRPE_ELEMENTREACTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulRlcNrPeIfC -fun ULRLCNRPE_ELEMENTREACTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target dlPdcpNrPeIfC -fun DLPDCPNRPE_ELEMENTNRTOR_getElementInfo() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulPdcpNrPeIfC -fun ULPDCPNRPE_ELEMENTNRTOR_getElementInfo() -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target dlL1NrMdbfUPeIfC_0 -fun DLL1NRMDBFUPE_MTDACTOR_getOms() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target dlL1NrMdbfUPeIfC_1 -fun DLL1NRMDBFUPE_MTDACTOR_getOms() -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPrachCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPrachCoordOm(0) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPucchCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPucchCoordOm(0) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschCoordOm(0) -dest RTS_WAIT
        
        ###can't get right output
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschPwrMeasOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getPuschPwrMeasOm(0) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getMeasCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getMeasCoordOm(0) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsCoordOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsCoordOm(0) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_0 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsSesOm(0) -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target ulL1NrMdbfUPeIfC_1 -fun ULL1NRMDBFUPE_BBMCOORD_getSrsSesOm(0) -dest RTS_WAIT
        
        
        /diagm/mtd -in N_R4_2 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getBbmTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getBbrhTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getTdrStatsCell(4) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target draDlNrMdbfCeIfC -fun DRADLNRMDBFCE_XBMPARALLELREACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target draDlNrMdbfCeIfC -fun DRADLNRMDBFCE_XBMPARALLELREACTOR_getTdrStatsBbm() -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_getTdrStatsBbm() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_getTdrStatsCell(4) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target upcUeDlNrCeIfC -fun UPCUEDLNRCE_XBMPARALLELREACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target upcUeDlNrCeIfC -fun UPCUEDLNRCE_XBMPARALLELREACTOR_getTdrStatsBbm() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target upcUeDlNrCeIfC -fun UPCUEDLNRCE_XBMPARALLELREACTOR_getTdrStatsCell(4) -dest RTS_WAIT
        
        /diagm/mtd -in N_R4_2 debug -target upcUeUlNrCeIfC -fun UPCUEULNRCE_XBMPARALLELREACTOR_getTdrStats() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target upcUeUlNrCeIfC -fun UPCUEULNRCE_XBMPARALLELREACTOR_getTdrStatsBbm() -dest RTS_WAIT
        /diagm/mtd -in N_R4_2 debug -target upcUeUlNrCeIfC -fun UPCUEULNRCE_XBMPARALLELREACTOR_getTdrStatsCell(4) -dest RTS_WAIT
        done
        l-
        """,
}
