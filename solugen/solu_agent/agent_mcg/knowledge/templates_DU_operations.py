DU_capture_du_ru_bb_trace_parallel = {
    "capture_DU_RU_BB_trace_parallel":
        # function: Capture DU BB trace and RU BB trace in parallel | 同时抓DU和RU bb trace
                """
        # Step 1: Kill existing traces and start DU BB trace capture
        mtd kill -all
        monuk-
        monu all
        
        # Step 2: Enable DU traces
        bbte @N_R4_1 log enable * NR_UPC_golden_traces
        
        # Step 3: Enable RU BB traces
        lhsh fru_2048 mtd -in 5EXRAT_RBLM1_0 debug -tar dlL1NrMdbfLPeIfC -fun DLL1NRMDBFLPE_BBMCOORDACTOR_getC2UOms(1,65535,0) -dest RTS_WAIT
        lhsh fru_2048 mtd debug -in 5EXRAT_RBLM1_0 -ta dlL1NrMdbfLPeIfC -fun DLL1NRMDBFLPE_BBMCOORDACTOR_getRpOms(1,0) -dest RTS_WAIT
        lhsh fru_2048 mtd -in 5EXRAT_RBLM1_0 debug -tar dLSCPE_ifc -fun DLSCPE_ELEMENTADMINACTOR_handleMtdDebugGetCoordOMs(0, 1) -dest RTS_WAIT
        
        # Step 4: Lock NR cell
        bl GNBDUFunction=1,NRCellDU=
        
        # Step 4.1: Clear bbte logs after lock
        lhsh fru_2048 bbte log clear bbEqm000001
        
        # Step 5: Enable RU BB traces to capture cell setup progress
        lhsh fru_2048 mtd @5EXRAT_RBLM1_0 peek -ta dLSCPE_ifc -sig NRSCMI_DL_SECTOR_CARRIER_CONFIGURE_BEAMWEIGHTS_REQ
        lhsh fru_2048 bbte @5EXRAT_RBLM1_0 log enable * DLSCPE.1020
        lhsh fru_2048 bbte @5EXRAT_RBLM1_0 log enable * DLSCPE.1021
        
        # Step 6: Unlock NR cell
        deb GNBDUFunction=1,NRCellDU=
        
        # Step 7: Wait for user to start DU BB trace (e.g. perform UE attach first)
        wait 1m
        
        # Step 8: Start background capture
        $trace_cmd = $capcommand -s  -f.*
        $output_file = $logdir/nr_upc_bb_trace.pcap
        $trace_cmd_full = $trace_cmd -f $output_file
        bg l $trace_cmd_full
        
        # Step 9: Check background capture status
        bgs
        
        # Step 10: Wait for user to stop DU BB trace
        wait 5
        
        # Step 11: Kill background capture process
        l kill -9 $bg_pid[$bg_id]
        
        wait 20
        
        # Step 12: Read RU bbte logs
        l+ /home/sa/sa/ru_bbte_log_8port.log
        lhsh fru_2048 bbte log read bbEqm000001
        lhsh fru_2048 bbte log read bbEqm000002
        lhsh fru_2048 bbte log read bbEqm000003
        lhsh fru_2048 bbte log read bbEqm000004
        lhsh fru_2048 bbte log read bbEqm000005
        l-
        """,
}
