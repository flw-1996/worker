#有检查配置状态的情况叫 monitoring
DU_MONITORING_TEMPLATES = {
    "check_NR_cell_status": 
        # function: check NR cell state or status
        """
        st cell
        get GNBDUFunction=1,NRCellDU=<cellId|1> operationalState$
        """,
    "check_LTE_cell_status":
        # function: check LTE cell state or status
        """
        st cell
        get ENodeBFunction=1,<tddOrFdd|EUtranCellFDD>=<cellId|1> operationalState$
        """,
    "check_AAS_status": 
        # function: check AAS state or status
        """
        st unit
        get Equipment=1,FieldReplaceableUnit=<aasName|AAS-1> operationalState$
        """,
    "check_AMF_status": 
        # function: check NR AMF state or status
        """
        st amf
        get GNBCUCPFunction=1,TermPointToAmf=<amfId|1> operationalState$
        """,
    "check_NR_sector_status":
        # function: check NR sector state or status
        """
        st nrsec
        get GNBDUFunction=1,NRSectorCarrier=<scId|1> operationalState$
        """,
    "check_LTE_sector_status": 
        # function: check LTE sector state or status
        """
        st SectorCarrier
        get ENodeBFunction=1,SectorCarrier=<scId|1> operationalState$
        """,
    "wait_NR_cell_enable": 
        # function: for waiting NR cell enable in loop, if enable break, if disabled continue
        """
        func wait_cell_enable
            for ever
                get GNBDUFunction=1,NRCellDU=<cellId|1> operationalState$ > $cellstat
                if $cellstat ~ ^1
                    break
                else
                    wait 10
                fi
            done
        endfunc
        """,
    "wait_LTE_cell_enable": 
        # function: for waiting LTE FDD cell enable in loop, if enable break, if disabled continue
        """
        func wait_cell_enable
            for ever
                get ENodeBFunction=1,<tddOrFdd|EUtranCellFDD>=<cellId|1> operationalState$ > $cellstat
                if $cellstat ~ ^1
                    break
                else
                    wait 10
                fi
            done
        endfunc
        """,
    "wait_NR_cell_disable": 
        # function: for waiting NR cell disable in loop, if disable break, if enable continue
        """
        func wait_cell_enable
            for ever
                get GNBDUFunction=1,NRCellDU=<cellId|1> operationalState$ > $cellstat
                if $cellstat ~ 1
                    break
                else
                    wait 10
                fi
            done
        endfunc
        """,
    "wait_LTE_cell_disable": 
         # function: for waiting LTE FDD cell disable in loop, if disable break, if enable continue
        """
        func wait_cell_enable
            for ever
                get ENodeBFunction=1,<tddOrFdd|EUtranCellFDD>=<cellId|1> operationalState$ > $cellstat
                if $cellstat ~ 1
                    break
                else
                    wait 10
                fi
            done
        endfunc
        """,
        "check_EUtranCellFDD_enable_per": 
         # function: monitor LTE FDD cell until it becomes enabled, check every 10 seconds with 60 second timeout
        """
        zget -t 60 -i 10 ,EUtranCellFDD=<cellId|1> operationalState$ 0
        if $returncode = 0
            print "All cells disabled"
        else
            print "Timeout or error"
        fi
        """,
        "check_EUtranCellTDD_enable_per": 
         # function: monitor LTE TDD cell until it becomes enabled, check every 10 seconds with 60 second timeout
        """
        zget -t 60 -i 10 ,EUtranCellTDD=<cellId|1> operationalState$ 0
        if $returncode = 0
            print "All cells disabled"
        else
            print "Timeout or error"
        fi
        """,
        "check_NRCellDU_enable_per": 
         # function: monitor NR cell until it becomes enabled, check every 10 seconds with 60 second timeout
        """
        zget -t 60 -i 10 ,NRCellDU=<cellId|1> operationalState$ 0
        if $returncode = 0
            print "All cells disabled"
        else
            print "Timeout or error"
        fi
        """,
        "check_LTE_MME_status": 
        # function: check LTE MME state or status
        """
            st mme
            get ENodeBFunction=1,TermPointToMme=<mmeId|1> operationalState$
        """,
        "check_riport_status": 
        # function: check AAS and BPU Riport state or status
        """
            st riport
            get Equipment=1,FieldReplaceableUnit=<aasName|AAS-1>,Riport= operationalState$
            get Equipment=1,FieldReplaceableUnit=<duName|BPU-1>,Riport= operationalState$
        """,
        "check_rilink_status": 
        # function: check rilink state or status
        """
            st rilink
            get Equipment=1,Rilink=<rilinkId|1> operationalState$
            get Equipment=1,Rilink=<rilinkId|1> linkrate
        """,
        "check_NR_arfcn_status": 
        # function: check NR arfcnDL|arfcnUL state or status
        """
            get NRSectorCarrier=<scId|1> arfcnDL$|arfcnUL$
        """,
        "check_NR_sector_frequency": 
        # function: check NR frequencyDL|frequencyUL
        """
            get NRSectorCarrier=<scId|1> frequencyDL$|frequencyUL$
        """,
        "check_AAS_requencyRange": 
        # function: check AAS/RU frequency range
        """
            get FieldReplaceableUnit=AAS-1,Transceiver dlFrequencyRanges$|ulFrequencyRanges$
        """,
        "check_AC_enable_or_not": 
        # function: check NR AC ulCalibrationEnabled|dlCalibrationEnabled state or status
        """
            get NRSectorCarrier=<scId|1> ulCalibrationEnabled$|dlCalibrationEnabled$
        """,
        "check_bSChannelBwDL_status": 
        # function: check NR DL/UL BW/Bandwidth state or status
        """
            get NRSectorCarrier=<scId|1> bSChannelBwDL$|bSChannelBwUL$
        """,
        "check_NR_nrpci_status": 
        # function: check NR PCI state or status
        """
            get NRCellDU=<cellId|1> nRPCI$
        """,
        "check_LTE_earfcn_status": 
        # function: check LTE_earfcn state or status
        """
            get <tddOrFdd|EUtranCellFDD>=<cellId|1> earfcndl$|earfcnul$
        """,
        "check_LTE_Bandwidth_status": 
        # function: check LTE DL/UL BW/Bandwidth state or status
        """
            get <tddOrFdd|EUtranCellFDD>=<cellId|1> dlChannelBandwidth$|ulChannelBandwidth$
        """,
        "check_LTE_sectorCarrierType_status": 
        # function: check LTE sectorCarrierType state or status
        """
            get SectorCarrier=<scId|1> sectorCarrierType$
        """,
        "check_LTE_Physicallayercellid_status": 
        # function: check LTE Physicallayercellid state or status
        """
            get <tddOrFdd|EUtranCellFDD>=<cellId|1> Physicallayercellid$
        """,
        "check_LTE_physicalLayerCellIdGroup_status": 
        # function: check LTE physicalLayerCellIdGroup state or status
        """
            get <tddOrFdd|EUtranCellFDD>=<cellId|1> physicalLayerCellIdGroup$
        """,
        "check_LTE_PhysicallayerSubCellId_status": 
        # function: check LTE PhysicallayerSubCellId state or status
        """
            get <tddOrFdd|EUtranCellFDD>=<cellId|1> PhysicallayerSubCellId$
        """,
        "check_LTE_sectorcarrier_configuredMaxtxpower_status": 
        # function: check LTE_sectorcarrier_configuredMaxtxpower state or status
        """
            get sectorcarrier=<scId|1> configuredMaxtxpower$
        """, 
        "check_NR_sectorcarrier_configuredMaxtxpower_status": 
        # function: check NR sectorcarrier configuredMaxtxpower state or status
        """
            get NRsectorcarrier=<scId|1> configuredMaxtxpower$
        """, 
        "check_AC_config_info": 
        # function: check AAS UL/DL configuration in DU
        """
        get . ulCalibrationData$|dlCalibrationData$
        """,
        "check_SCTP_status_info": 
        # function: check SCTP status in DU
        """
            st sctp
        """,
        "check_EthernetPort_status_info": 
        # function: check EthernetPort status in DU
        """
            st ethernetport
            get Transport=<scId|1>,EthernetPort operationalState$
        """,
        "check_LTE_TAC_info":
        # function: check LTE TAC info in DU
        """
            get <tddOrFdd|EUtranCellFDD>=<cellId|1> tac$
        """,
        "check_NR_TAC_info":
        # function: check NR TAC info in DU
        """
            get NRCellDU=<cellId|1> nRTAC$
        """,    
        "check_LTE_TDD_Pattern_info":
        # function: check LTE TDD Pattern info in DU
        """
            get EUtranCellTDD=<cellId|1> subframeAssignment$|specialSubframePattern$
        """,  
        "check_NR_TDD_Pattern_info":
        # function: check NR TDD Pattern info in DU
        """
            get NRCellDU=<cellId|1> tddUlDlPattern$|tddSpecialSlotPattern$
        """, 
         "check_NR_SSB_info":
        # function: check NR cell ssb info
        """
            get NRCellDU=<cellId|1> ssbGscn$|ssbFrequency|ssbDuration|ssbFrequency|
            get NRCellCU=<nCI|8230223874> smtcArfcn$|smtcDuration$|smtcPeriodicity$|smtcOffset$|
        """,
        "check_NR_subcarrieroffset_info":
        # function: check NR subcarrieroffset info in DU, 15 for FDD, 30 for TDD
        """
            get NRCellDU=<cellId|1> subCarrierOffset$|ssbSubCarrierOffset>
        """, 
        "check_NR_subcarrierspacing_info":
        # function: check NR subcarrierspacing info in DU, 30 for TDD, 15 for FDD
        """
            get NRCellDU=<cellId|1> subCarrierSpacing$|ssbSubCarrierSpacing
        """, 
        "check_NR_CSIRS_info":
        # function: check NR CSI RS port configuration info in DU
        """
            get NRCellDU=<cellId|1> csiRsConfig
        """,
        "check_Rilink_Cable_Delay":
        # function: check Rilink cable delay info in DU
        """
            inv
            sdi
            pmx rilink -m <3|time_period>
        """,    
}
RADIO_MONITORING_TEMPLATES = {
    
    "check_AAS_AC_result_status_detail": 
        # function: check Radio AC(Attenna Calibration) all carrier result status detail
        """
        lhsh <fruId|fru_2048> antCalBasic showAlg all
        """,
    "check_AC_failed_times": 
        # function: check AAS AC result failed times
        """
        lhsh <fruId|fru_2048> 'db list */antCal/faultReportFilter'
        """,
    "check_AC_dumpcfg": 
        # function: check AAS AC dumpcfg
        """
        lhsh <fruId|fru_2048> antCalBasic dumpcfg
        """,
    "check_AC_current_state": 
        # function: check AAS AC current periodic status
        """
        lhsh <fruId|fru_2048> antCalBasic dumpcfg | grep calibration
        """,
    "check_AAS_radon_branch_power": 
        # function: check AAS radon branch tx power, need input <radonId:0,1,2,3>
        """
        lhsh <fruId|fru_2048> dfepwr txpwr dra:<radonId> 4915200 | grep -v 1000\.0
        """,
    "check_AAS_bbps_info": 
        """
        lh ru bbps
        """,
    "check_AAS_bbrsType": 
        # function: check AAS VM BBRS allocation type
        """
        lh ru te log read | grep "bbrsTypeName"
        """,
    "check_AAS_dpd_status": 
        # function: check AAS dpd running status
        """
        lh ru trx dpd status
        """,
    "check_AAS_dpd_restart_counter": 
        # function: check AAS dpd restart counter
        """
        lh ru trx status | grep dpdRestartCounter
        """,
    "check_AAS_LMC": 
        # function: check AAS LMC info
        """
        lh ru lmclist
        lhsh <fruId|fru_2048> lmclist
        """,
    "check_all_AC_result_dump_list": 
        # function: check all AC (Antenna Calibration) result dump list
        """
        lhsh <fruId|fru_2048> filemgr list
        """,
    "check_all_AC_file_mng_status": 
        # function: check AC (Antenna Calibration) file manager status
        """
        lhsh <fruId|fru_2048> filemgr status
        """,
    "check_history_AC_result_by_dump_id": 
        # function: check AC (Antenna Calibration) history result by dump ID, <dumpId>: get from check_all_AC_result_dump_list
        """
        lhsh <fruId|fru_2048> filemgr dump <dumpId>
        """,
    "check_AC_fault_data_list": 
        # function: check AC fault saved data dump list
        """
        lhsh <fruId|fru_2048> antCalAdv saveFaultData list
        """,
    "check_history_AC_fault_data_by_dump_id": 
        # function: check AC (Antenna Calibration) history fault data by dump ID, <dumpId>: get from check_all_AC_result_dump_list
        """
        lhsh <fruId|fru_2048> filemgr dump <dumpId>
        """,
    "check_carrier_handler_print_table": 
        # function: check AAS all carrier handlers tables detail
        """
        lhsh <fruId|fru_2048> carrierListHandler print table
        """,
    "check_AAS_overall_power_consumption": 
        # function: check AAS overall power consumtion
        """
        lh ru eqpm pwrc s
        """,
    "check_AAS_branch_fault_list": 
        # function: check AAS all branch fault list info
        """
        lh ru trx fault list
        """,
    "check_AAS_sbps_enableOrNot": 
        # function: check AAS SBPS is enable or not
        """
        lh ru db list *sbpsCap*
        """,
    "check_AAS_sbpr_enableOrNot": 
        # function: check AAS SBPR is enable or not
        """
        lh ru db list *sbpr* used
        """,
    "check_each_module_temperature": 
        # function: check AAS every module temperature
        """
        lh ru ts read
        """,
    "check_AAS_trx_power": 
        # function: check AAS trx power
        """
        lhsh <fruId|fru_2048> trx power | grep rfPower
        lh ru trx power
        """,
    "check_AAS_UL_SBPS_function": 
        # function: check AAS UL SBPS
        """
        lhsh <fruId|fru_2048> rxm sbps all dump | grep -E 'currentState|SbpsService|isSbpsCapable|carrierId'"
        """,
}