#操作但是不涉及增删改的情况叫 operation
DU_OPERATION_TEMPLATES = {
    "login_DU_unit":
        # function: moshell login DU/BB device
        """
        moshell <nodeIp|10.163.225.71>
        lt all
        <username|muser>
        <password|muser>
        """,
    "run_mos_script":
        # function: moshell run moshell mos script after moshell login
        """
        run moshell.mos
        """,
    "enable_AAS_unit":
        # function: enable AAS unit
        """
        deb Equipment=1,FieldReplaceableUnit=<aasID|AAS-1>
        """,
    
    "disable_AAS_unit":
        # function: disable AAS unit
        """
        bl Equipment=1,FieldReplaceableUnit=<aasID|AAS-1>
        """,
    "enable_SectorEquipmentFunction":
        # function: enable SectorEquipmentFunction
        """
        deb NodeSupport=1,SectorEquipmentFunction=<aasID|AAS-1>
        """,
    
    "disable_SectorEquipmentFunction":
        # function: disable SectorEquipmentFunction
        """
        bl NodeSupport=1,SectorEquipmentFunction=<aasID|AAS-1>
        """,
    "enable_NR_sector":
        # function: enable NR sector
        """
        deb GNBDUFunction=1,NRSectorCarrier=<scId|1>
        """,
    
    "disable_NR_sector":
        # function: disable NR sector
        """
        bl GNBDUFunction=1,NRSectorCarrier=<scId|1>
        """,
    "enable_NR_cell":
        # function: enable/unlock/deblock NR cell
        """
        deb GNBDUFunction=1,NRCellDU=<cellId|1>
        """,
    
    "disable_NR_cell":
        # function: disable/lock/block NR cell
        """
        bl GNBDUFunction=1,NRCellDU=<cellId|1>
        """,

    "enable_LTE_FDD_cell": 
        # function: enable/unlock/deblock FDD LTE cell
        """
        deb EUtranCellFDD=<cellId|1>
        """,

    "disable_LTE_FDD_cell": 
        # function: disable/lock/block FDD LTE cell
        """
        bl EUtranCellFDD=<cellId|1>
        """,
        
    "enable_LTE_TDD_cell": 
        # function: enable/unlock/deblock TDD LTE cell
        """
        deb EUtranCellTDD=<cellId|1>
        """,
        
    "disable_LTE_TDD_cell": 
        # function: disable/lock/block TDD LTE cell
        """
        bl EUtranCellTDD=<cellId|1>
        """,
    "unlock_NR_sector": 
        # function: unlock/deblock/enable NR sector
        """
        deb GNBDUFunction=1,NRSectorCarrier=<scId|1>
        """,
    "lock_NR_sector": 
        # function: lock/block/disable NR sector
        """
        bl GNBDUFunction=1,NRSectorCarrier=<scId|1>
        """,
    "cold_restart_AAS_unit_method1": 
        # Code restart AAS/RU. 
        """
        acc Equipment=1,FieldReplaceableUnit=<aasId|1> restartunit
        1
        0
        0
        """,
    "cold_restart_AAS_unit_method2": 
        # Code restart AAS/RU. 
        """
        accn Equipment=1,FieldReplaceableUnit=<aasId|1> restartUnit 1 0 0
        """,
    "warm_restart_AAS_unit": 
        # Warm restart AAS/RU (type=0)
        """
        accn Equipment=1,FieldReplaceableUnit=AAS-1 restartUnit 0 0 0
        """,
    "coldwithtest_restart_AAS_unit": 
        # Coldwithtest restart AAS/RU
        """
        accn Equipment=1,FieldReplaceableUnit=<aasId|1> restartUnit 2 0 0
        """,
    "cold_restart_DU_unit": 
        # Restart DU/BPU. MUST use BPU-1 (not AAS-1)
        """
        accn Equipment=1,FieldReplaceableUnit=<bpuId|1> restartUnit 1 0 0
        """,
    "warm_restart_BPU_unit": 
        # Warm restart DU/BPU
        """
        accn Equipment=1,FieldReplaceableUnit=<bpuId|1> restartUnit 0 0 0
        """,
    "coldwithtest_restart_DU_unit": 
        # Cold restart DU/BPU with test
        """
        accn Equipment=1,FieldReplaceableUnit=<bpuId|1> restartUnit 2 0 0
        """,
    "simulate_rilink_break": 
        # function: simulate Rilink break, <riPort>: ri_a to ri_i, <ms>: duration in milliseconds
        """
        eeds linkbreak <riPort> --duration <ms>
        """,
}

RADIO_OPERATION_TEMPLATES = {
    "clear_RADIO_telog": 
        # function: clear AAS/Radio te log
        """
        lh ru te log clear
        """,
    "clear_RADIO_hwlog": 
        # function: clear AAS/Radio hw(hardware) log
        """
        lh ru hwlog delete
        """,
    "clear_RADIO_llog": 
        # function: clear AAS/Radio llog
        """
        lh ru llog -c
        """,
    "clear_RADIO_elog": 
        # function: clear AAS/Radio elog
        """
        lh ru elog clear
        """,
    "restart_on_specific_slot": 
        # function: restart AAS on specific LMC slot, <slot>: 2 or 3
        """
        lhsh <fruId|fru_2048> restart <slot>
        # mr -s <slot> -m AUAPPLIC
        """,
    "delete_LMC": 
        # function: Delete/remove specific LMC, <LMC>: check by check_AAS_LMC
        """
        lhsh <fruId|fru_2048> lmcdelete <LMC>
        """,
    "mute_AAS_single_branch": 
        # function: mute AAS single branch,<branchId>:0,1,2...
        """
        lhsh <fruId|fru_2048> tc mute branch <branchId>
        """,
    "unmute_AAS_single_branch": 
        # function: mute AAS single branch,<branchId>:0,1,2...
        """
        lhsh <fruId|fru_2048> tc unmute branch <branchId>
        """,
    "mute_AAS_single_rx_branch": 
        # function: mute AAS single rx/UL branch,<branchId>:0,1,2...
        """
        lhsh <fruId|fru_2048> sw s RxEnable:<branchId> off
        """,
    "unmute_AAS_single_rx_branch": 
        # function: unmute AAS single rx/UL branch,<branchId>:0,1,2...
        """
        lhsh <fruId|fru_2048> sw s RxEnable:<branchId> on
        """,
    "store_all_AC_result_enable": 
        # function: enable AC (Antenna Calibration) result storage
        """
        lhsh <fruId|fru_2048> antCalAdv saveAlg off
        lhsh <fruId|fru_2048> antCalAdv savedata off
        lhsh <fruId|fru_2048> antCalAdv saveAlg on
        lhsh <fruId|fru_2048> antCalAdv savedata on
        """,
    "clear_all_AC_result_log": 
        # function: clear all AC (Antenna Calibration) result logs
        """
        lhsh <fruId|fru_2048> antCalAdv saveAlg off
        lhsh <fruId|fru_2048> antCalAdv savedata off
        lhsh <fruId|fru_2048> filemgr clear
        """,
    "stop_DL_AC_function": 
        # function: stop DL(downlink) AC function
        """
        lhsh <fruId|fru_2048> antCalAdv stopDl on
        """,
    "start_DL_AC_function": 
        # function: start DL(downlink) AC function
        """
        lhsh <fruId|fru_2048> antCalAdv stopDl off
        """,
    "stop_UL_AC_function": 
        # function: stop UL(uplink) AC function
        """
        lhsh <fruId|fru_2048> antCalAdv stopUl on
        """,
    "start_UL_AC_function": 
        # function: start UL(uplink) AC function
        """
        lhsh <fruId|fru_2048> antCalAdv stopUl off
        """,
    "reset_one_group_AC_result": 
        # function: reset 1 client 1 group AC result or status, <clientId> <groupId>: get from check_AAS_AC
        """
        lhsh fru_2048 antCalAdv reset <clientId> <groupId>
        """,
    "start_saving_AC_fault_data_to_dump": 
        # function: start saving AC fault data to dump file
        """
        lhsh <fruId|fru_2048> antCalAdv saveFaultData on
        """,
    "stop_saving_AC_fault_data_to_dump": 
        # function: stop saving AC fault data to dump file
        """
        lhsh <fruId|fru_2048> antCalAdv saveFaultData off
        """,
}