# ==================== 转换后的独立字典 ====================

enable_FDM_feature = {
    "enable_FDM_feature":
        # function: FDM General Configuration
        # Enable NR Downlink Data and PDCCH Multiplexing feature license on the gNBs
        # Set pdcchReuseForPdschRef to PdcchReuseForPdsch
        # Set pdcchReuseForPdschEnabled to true
                """
        set CXC4012668 featureState 1
        set NRCellDU=<cellId> pdcchReuseForPdschRef  GNBDUFunction=1,UeCC=1,PdcchReuseForPdsch=Default
        set PdcchReuseForPdschUeCfg=Base pdcchReuseForPdschEnabled true
        """,
}

Configure_PDCCH_Symbols = {
    "Configure_PDCCH_Symbols":
        # function: Configure PDCCH Symbols for different kind of cells
        # Configure the NR TDD cell(s) with dynamic 2 symbol PDCCH (NRCellDU::PdcchSymbConfig set to ADAPT_MAX_2)
        # Configure the NR FDD cell(s) with dynamic 3 symbol PDCCH (NRCellDU::PdcchSymbConfig set to ADAPT_MAX_3)
        # For ESS cell(s) if used, NRCellDU::PdcchSymbConfig set to ADAPT_MAX_2
                """
        set NRCellDU=<cellId> pdcchSymbConfig ADAPT_MAX_2
        set NRCellDU=<cellId> pdcchSymbConfig ADAPT_MAX_3
        """,
}

enable_DL256_QAM = {
    "enable_DL256_QAM":
        # function: enable DL 256 QAM Modulation
                """
        set NRCellDU=<cellId> dl256QamEnabled true
        """,
}

enable_UL256_QAM = {
    "enable_UL256_QAM":
        # function: enable UL 256 QAM Modulation
                """
        set NRCellDU=<cellId> ul256QamEnabled true
        """,
}

enable_UL_Tx_Switching_feature = {
    "enable_UL_Tx_Switching_feature":
        # function: enable UL CA T+F UL Tx Switching
        # Enable license for NR Switched Uplink for Throughput Boost [CXC 401 2786] on both PCell node and UL SCell node.
        # Ensure that NRCellDU.ulTxSwitchingEnabled is set to true both PCell and UL SCell .
    	# CaCellProfileUeCfg.ulTxSwitchingAllowed is set to true only on PCell.
    	# CaCellProfileUeCfg.effectiveBwImpactUl2Layer set to 200 (on both PCell and UL SCell)
    	# UL SU MIMO (on PCell only) and NR UL CA (both PCell node and UL SCell node) are prerequisite features
                """
        set CXC4012786 featureState 1
        set NRCellDU=<cellId> ulTxSwitchingEnabled true
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitchingAllowed true
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base effectiveBwImpactUl2Layer 200
        set CXC4012493 featureState 1
        set CXC4012690 featureState 1
        """,
}

enable_NR_SSB_Time_Shift_Mid_Band = {
    "enable_NR_SSB_Time_Shift_Mid-Band":
        # function: Enable NR SSB Time Shift feature TDD cell
                """
        set CXC4012634 featureState 1
        set NRCellDU=<cellId> ssbTimeShiftEnabled true
        """,
}

set_nr_tdd_pattern_sprint = {
    "set_nr_tdd_pattern_sprint":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for Sprint: DDDSUUDDDD(3:8:3)
                """
        set NRCellDU=<cellId> tddUlDlPattern 1
        set NRCellDU=<cellId> tddSpecialSlotPattern 1
        """,
}

set_nr_tdd_pattern_Telstra = {
    "set_nr_tdd_pattern_Telstra":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for Telstra: DDDSUUDDDD(6:4:4)
                """
        set NRCellDU=<cellId> tddUlDlPattern 1
        set NRCellDU=<cellId> tddSpecialSlotPattern 3
        """,
}

set_nr_tdd_pattern_Vodafone = {
    "set_nr_tdd_pattern_Vodafone":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for Vodafone: DDDSUUDDDD(4:6:4)
                """
        set NRCellDU=<cellId> tddUlDlPattern 1
        set NRCellDU=<cellId> tddSpecialSlotPattern 4
        """,
}

set_nr_tdd_pattern_Korea = {
    "set_nr_tdd_pattern_Korea":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for Korea: DDDSU(10:2:2)
                """
        set NRCellDU=<cellId> tddUlDlPattern 2
        set NRCellDU=<cellId> tddSpecialSlotPattern 2
        """,
}

set_nr_tdd_pattern_China_Unicom = {
    "set_nr_tdd_pattern_China_Unicom":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for China Unicom: DDDSUDDSUU(10:2:2)
                """
        set NRCellDU=<cellId> tddUlDlPattern 3
        set NRCellDU=<cellId> tddSpecialSlotPattern 2
        """,
}

set_nr_tdd_pattern_CMCC = {
    "set_nr_tdd_pattern_CMCC":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for China Mobile CMCC: DDDDDDDSUU(6:4:4)
                """
        set NRCellDU=<cellId> tddUlDlPattern 4
        set NRCellDU=<cellId> tddSpecialSlotPattern 3
        """,
}

set_nr_tdd_pattern_CMCC = {
    "set_nr_tdd_pattern_CMCC":
        # function: Configure NR TDD Pattern and TDD Special Slot pattern for China Mobile CMCC: DDDDDDDSUU(6:4:4)
                """
        set NRCellDU=<cellId> tddUlDlPattern 4
        set NRCellDU=<cellId> tddSpecialSlotPattern 3
        """,
}

set_HB_Uplink_Heavy_tdd_pattern = {
    "set_HB_Uplink_Heavy_tdd_pattern":
        # function: Configure Uplink Heavy TDD Pattern for High Band FR2: DSUUU(12:2:0)
        # Enable license Uplink-Heavy TDD Pattern for Private 5G.
                """
        set CXC4012614 featureState 1
        set NRCellDU=<cellId> tddUlDlPattern 6
        set NRCellDU=<cellId> tddSpecialSlotPattern 6
        """,
}

set_HB_Balanced_tdd_pattern = {
    "set_HB_Balanced_tdd_pattern":
        # function: Configure Balanced TDD Pattern for High Band FR2: DDSUU(12:2:0)
        # Enable license Balanced TDD Pattern for Private 5G.
                """
        set CXC4012613  featureState 1
        set NRCellDU=<cellId> tddUlDlPattern 5
        set NRCellDU=<cellId> tddSpecialSlotPattern 6
        """,
}

set_HB_Default_tdd_pattern = {
    "set_HB_Default_tdd_pattern":
        # function: Configure default TDD Pattern for High Band FR2: DDDSU(10:2:2)
                """
        set NRCellDU=<cellId> tddUlDlPattern 2
        set NRCellDU=<cellId> tddSpecialSlotPattern 2
        """,
}

How_to_configure_intra_frequency_Pcell_Change = {
    "How_to_configure_intra-frequency_Pcell_Change":
        # function: How to configure intra-frequency Pcell change; 如何配置同频切换
                """
        set NRCellCU=<cellId> mcpcPCellEnabled true
        set GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Default,UeMCNrFreqRelProfileUeCfg=Base connModeAllowedPCell true
        """,
}

How_to_configure_inter_frequency_Pcell_Change = {
    "How_to_configure_inter-frequency_Pcell_Change":
        # function: How to configure inter-frequency Pcell change; 如何配置异频切换
        # Set proper A2 and A5 measurement threshold.
                """
        set NRCellCU=<cellId> mcpcPCellEnabled true
        set GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Default,UeMCNrFreqRelProfileUeCfg=Base connModeAllowedPCell true
        set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpSearchZone threshold=-100
        set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpCandidateA5 threshold1=-110,threshold2=-105
        set NRCellCU=<cellId> mcpcPCellProfileRef Mcpc=1,McpcPCellProfile=Default
        """,
}

How_to_configure_inter_frequency_PScell_Change = {
    "How_to_configure_inter-frequency_PScell_Change":
        # function: How to configure inter-frequency PScell change; 如何配置异频切换
        # Set proper A2 and A5 measurement threshold.
                """
        set NRCellCU=<cellId> mcpcPSCellEnabled true
        set GNBCUCPFunction=1,UeMC=1,UeMCNrFreqRelProfile=Default,UeMCNrFreqRelProfileUeCfg=Base connModeAllowedPSCell true
        set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base rsrpSearchZone threshold=-100
        set GNBCUCPFunction=1,Mcpc=1,McpcPSCellProfile=Default,McpcPSCellProfileUeCfg=Base rsrpCandidateA5 threshold1=-110,threshold2=-105
        set NRCellCU=<cellId> mcpcPSCellProfileRef Mcpc=1,McpcPSCellProfile=Default
        """,
}

How_to_configure_IRAT_HO_NRtoLTE = {
    "How_to_configure_IRAT_HO_NRtoLTE":
        # function: How to configure IRAT mobility: handover from NR to LTE; 如何配置NR到LTE的切换
        # Enable feature license Incoming NR IRAT Handover on eNB;
        # Enable feature license Multiple Radio Bearers per User on eNB;
        # Set proper refernce relation and A1/A2/B2 measurement threshold on gNB;
                """
        # On eNB
        set FeatureState=CXC4012385 featureState 1 
        set FeatureState=CXC4010723 FeatureState 1
        # On gNB
        set NRCellCU=<cellId> mcpcPCellProfileRef Mcpc=1,McpcPCellProfile=Default
        set GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpSearchZone threshold=-100
        setm GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpCandidateB2 threshold1=-110,threshold2EUtra=-105  
        
        cr GNBCUCPFunction=1,NRCellCU=<cellId>,EUtranFreqRelation
        set GNBCUCPFunction=1,NRCellCU=<cellId>,EUtranFreqRelation UeMCEUtranFreqRelProfileRef UeMC=1,UeMCEUtranFreqRelProfile=Default
        set UeMC=1,UeMCEUtranFreqRelProfile=Default,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed   true
        set UeMC=1,UeMCEUtranFreqRelProfile=Default,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
        """,
}

How_to_configure_IRAT_HO_LTEtoNR = {
    "How_to_configure_IRAT_HO_LTEtoNR":
        # function: How to configure IRAT mobility: handover from LTE to NR; 如何配置LTE到NR的切换
        # Enable feature license Outgoing NR IRAT Handover;
        # Enable feature license NR Coverage-Triggered NR Session Continuity;
        # Set proper refernce relation and measurement threshold;
                """
        set FeatureState=CXC4012580 FeatureState 1 
        set FeatureState=CXC4012324 featureState 1

        set UeMeasControl=1 ueMeasurementsActive 1
        set UeMeasControl=1 nrB1MeasEnabled   true   // B1 based HO
        set UeMeasControl=1 nrB1MeasEnabled   false  // B2 based HO
        set GUtranCellRelation= isHoAllowed 1
        set GUtraNetwork=1,ExternalGNodeBFunction= dirDataPathAvail 1

        set EUtranCellFDD=<cellId>,UeMeasControl=1 nrB1MeasAtEndcEnabled false    // disable B1 measurement for ENDC setup
        set EUtranCellFDD=<cellId>   mobCtrlAtPoorCovActive True

        set EUtranCellFDD=<cellId>,UeMeasControl=1,ReportConfigSearch=1    a1a2SearchThresholdRsrp -100
        set EUtranCellFDD=<cellId>,UeMeasControl=1,ReportConfigB2NR=1      b2Threshold1Rsrp  -110       // HO when LTE worse than -100 
        set EUtranCellFDD=<cellId>,UeMeasControl=1,ReportConfigB2NR=1      b2Threshold2Rsrp  -105        // and NR better than -95
        """,
}

How_to_configure_IRAT_RwR_NRtoLTE = {
    "How_to_configure_IRAT_RwR_NRtoLTE":
        # function: How to configure IRAT mobility: release with redirection from NR to LTE; 如何配置NR到LTE的重定向
        # Set proper refernce relation and measurement threshold;
                """
        set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=Default,UeMCEUtranFreqRelProfileUeCfg=Base blindRwrAllowed true
        set GNBCUCPFunction=1,UeMC=1,UeMCEUtranFreqRelProfile=Default,UeMCEUtranFreqRelProfileUeCfg=Base connModeAllowedPCell true
        set GNBCUCPFunction=1,NRCellCU=<cellId>,EUtranFreqRelation ueMCEUtranFreqRelProfileRef UeMC=1,UeMCEUtranFreqRelProfile=Default

        set Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpCriticalEnabled true   // if set to TRUE, if no frequency is found for A5 and signal will drop below threshold for A2 critical, once measurement event is sent UE will be released with redirection or just released to idle.
        set Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpSearchZone threshold=-110    // measurement report criteria that define entering and leaving search zone.
        set Mcpc=1,McpcPCellProfile=Default,McpcPCellProfileUeCfg=Base rsrpCritical threshold=-115   // measurement report criteria that define critical zone
        """,
}

How_to_configure_IRAT_RwR_LTEtoNR = {
    "How_to_configure_IRAT_RwR_LTEtoNR":
        # function: How to configure IRAT mobility: release with redirection from NR to LTE; 如何配置LTE到NR的重定向
        # Set proper refernce relation and measurement threshold;
                """
        set EUtranCellFDD=<cellId>,UeMeasControl=1 nrB1MeasAtEndcEnabled false    // disable B1 measurement for ENDC setup
        set EUtranCellFDD=1,UeMeasControl=1,ReportConfigB1NR=1      b1ThresholdRsrp   -110
        """,
}

