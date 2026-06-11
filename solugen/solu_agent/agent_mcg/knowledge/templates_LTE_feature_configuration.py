
LTE_VoLTE_TEMPLATES = {
    "enable_VoLTE_related_licenses": 
        # 打开VoLTE相关的license | enable VoLTE related licenses
        """
        # CXC4011258 - Variable SR and CQI Periodicity
        # CXC4011064 - Delay-Based Scheduling and Grant Estimation
        # CXC4010618 - GERAN Session Continuity Coverage-Triggered
        # CXC4011346 - SRVCC Handover to GERAN
        # CXC4010723 - Multiple Radio Bearers per User
        # CXC4011061 - Dynamic QoS Modification
        # CXC4010959 - QoS-Aware Scheduler
        # CXC4010961 - RLC in Unacknowledged Mode
        # CXC4010990 - Robust Header Compression
        # CXC4010912 - Efficient DRX/DTX for Connected UE
        # CXC4011050 - TCP Optimization
        # CXC4011327 - Service Specific DRX
        
        set CXC4011258 featureState 1
        set CXC4011064 featureState 1
        set CXC4010618 featureState 1
        set CXC4011346 featureState 1
        set CXC4010723 featureState 1
        set CXC4011061 featureState 1
        set CXC4010959 featureState 1
        set CXC4010961 featureState 1
        set CXC4010990 featureState 1
        set CXC4010912 featureState 1
        set CXC4011050 featureState 1
        set CXC4011327 featureState 1
        """,
    "config_VoLTE_related_MOMs": 
        # 配置VoLTE相关的MOM参数| config VoLTE related MOMs
        """
        set QciTable=default,QciProfilePredefined=qci1 pdcpSNLength 7
        set QciTable=default,QciProfilePredefined=qci1 rlcMode 1
        set QciTable=default,QciProfilePredefined=qci1 rlcSNLength 5
        set QciTable=default,QciProfilePredefined=qci1 servicetype 1
        set QciTable=default,QciProfilePredefined=qci1 schedulingAlgorithm 6
        set QciTable=default,QciProfilePredefined=qci1 rohcEnabled true
        set QciTable=default,QciProfilePredefined=qci5 aqmMode 0
        set QciTable=default,QciProfilePredefined=qci5 absPrioOverride 1
        set . noOfPucchSrUsers 100
        set . noOfPucchCqiUsers 100
        """,
}

LTE_Broadcast_eMBMS_TEMPLATES = {
    "enable_Boradcast_eMBMS_related_licenses": 
        # 打开LTE Boradcast(eMBMS)相关的license | enable LTE Boradcast(eMBMS) licenses
        """
        # CXC4011558 - Activate the MBMS Multi-Carrier Support
        # CXC4011365 - Activate LTE Broadcast
        # CXC4011555 - Activate Internal MCE
        # CXC4011618 - Activate SIB16 Time Information Broadcast
        # CXC4040008 - Activate PTP Slave for Time and Phase Synchronization

        
        set CXC4011558 featureState 1
        set CXC4011365 featureState 1
        set CXC4011555 featureState 1
        set CXC4011618 featureState 1
        set CXC4040008 featureState 1
        """,
    "config_Broadcast_eMBMS_related_MOMs": 
        # 配置LTE Boradcast(eMBMS)相关的MOM参数| config LTE Boradcast(eMBMS) related MOMs
        """
        set . timeAndPhaseSynchAlignment true
        set . timePhaseMaxDeviationSib16 100
        set . frameStartOffset 0
        set EUtranCellFDD mappingInfo mappingInfoSIB13=1
        set EUtranCellFDD mappingInfo mappingInfoSIB15=1
        set EUtranCellFDD mappingInfo mappingInfoSIB16=1

        cr ManagedElement=1,MceFunction=1
        cr ManagedElement=1,MceFunction=1,TermPointToMmeM3=1
        set ManagedElement=1,MceFunction=1,TermPointToMmeM3=1 ipAddress1 10.163.43.13
        set ManagedElement=1,MceFunction=1,TermPointToMmeM3=1 administrativeState 1

        cr ManagedElement=1,ENodeBFunction=1,Mbms=1
        set ENodeBFunction=1,Mbms=1 m1IpInterfaceRef Transport=1,Router=Traffic,InterfaceIPv4=Traffic

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1
        mbsfnAreaIdentity 10
        signallingMCS 7
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2
        mbsfnAreaIdentity 11
        signallingMCS 7
        end
        deb ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1
        deb ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2
        set Mbms=1,MbsfnArea=1 serviceAreaId 89 90
        set Mbms=1,MbsfnArea=2 serviceAreaId 91 92 

        set ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1 commonSFAllocList radioframeAllocationPeriod=1,radioframeAllocationOffset=0,subframeAllocation=1,subframeAllocationOneFrame=111111,subframeAllocationFourFrame=000000000000000000000000
        set ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2 commonSFAllocList radioframeAllocationPeriod=1,radioframeAllocationOffset=0,subframeAllocation=1,subframeAllocationOneFrame=111111,subframeAllocationFourFrame=000000000000000000000000

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1,PmchMch=1
        dataMcs 14
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2,PmchMch=1
        dataMcs 14
        end
        set ENodeBFunction=1,Mbms=1,MbsfnArea=1,PmchMch=1 sfAllocEnd 95
        set ENodeBFunction=1,Mbms=1,MbsfnArea=2,PmchMch=1 sfAllocEnd 191

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1,PmchMch=1,MbmsService=1
        tgmiList mcc=460,mnc=99,mncLength=2,serviceId=15728647
        logicalChannelIdentity 1
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2,PmchMch=1,MbmsService=1
        tgmiList mcc=460,mnc=99,mncLength=2,serviceId=15728649
        logicalChannelIdentity 1
        end

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1,MbsfnAreaCellRelation=FDD1
        mbsfnAreaCellRef ENodeBFunction=1,EUtranCellFDD=1
        isReservedCell false
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2,MbsfnAreaCellRelation=FDD2
        mbsfnAreaCellRef ENodeBFunction=1,EUtranCellFDD=2
        isReservedCell false
        end

        set1 . neighCellConfig 0

        """,
}

LTE_TDD_TM8_SRS_MU_MIMO_TEMPLATES = {
    "enable_LTE_TDD_MU_MIMO_related_licenses": 
        # 打开LTE TDD TM8 SRS MUMIMO相关的license(DL 12/UL 8 layer) | enable LTE TDD Cell TM8 SRS MUMIMO licenses(DL 12/UL 8 layer)
        """
        # CXC4012183 - Activate Multiuser MIMO Downlink
        # CXC4011943 - Activate Multiuser MIMO Uplink
        # CXC4010319 - Activate Interference  Rejection Combining
        # CXC4011074 - Deactivate Uplink Frequency-Selective Scheduling
        # CXC4011255 - Deactivate Downlink Frequency-Selective Scheduling
        # CXC4012023 - Deactivate UpPTS Interference Reporting
        # CXC4011482 - Activate Enhanced PDCCH Link Adaptation
        # CXC4011515 - Activate PDCCH Power Boost
        # CXC4011946 - Activate Uplink 64QAM
        # CXC4011969 - Activate Downlink 256QAM
        
        set CXC4012183 featureState 1
        set CXC4011943 featureState 1
        set CXC4010319 featureState 1
        set CXC4011074 featureState 0
        set CXC4011255 featureState 0
        set CXC4012023 featureState 0
        set CXC4011482 featureState 1
        set CXC4011515 featureState 1
        set CXC4011946 featureState 1
        set CXC4011969 featureState 1
        """,
    "config_LTE_TDD_MU_MIMO_related_MOMs": 
        # 配置LTE TDD TM8 SRS MUMIMO相关的MOM参数(DL 12/UL 8 layer)| config LTE TDD TM8 SRS MUMIMO related MOMs(DL 12/UL 8 layer)
        """
        bl cell
        set . dl256QamEnabled true
        set . ul64qamEnabled true
        set . transmissionMode 8
        set . ulSrsEnable true
        set . srsAllocationV2TddAasEnabled true
        set . dlMaxMuMimoLayers 12
        set . ulMaxMuMimoLayers 8
        set . pdcchCfiMode 0
        """,
}


LTE_enable_3DS = {
    "enable_3DS":
        # function: enable Digital Sectorization with 3DS
                """
        set CXC4012254 featureState 1
        set CXC4012369 featureState 1
        set SectorCarrier=1 sectorCarrierType 3
        set SectorCarrier=2 sectorCarrierType 4
        set SectorCarrier=3 sectorCarrierType 5
        """,
}

LTE_enable_2DS = {
    "enable_2DS":
        # function: enable Digital Sectorization with 3DS
                """
        set CXC4012254 featureState 1
        set CXC4012369 featureState 1
        set SectorCarrier=1 sectorCarrierType 1
        set SectorCarrier=2 sectorCarrierType 2
        """,
}

LTE_enable_4DS = {
    "enable_4DS":
        # function: enable Digital Sectorization with 3DS
                """
        set CXC4012254 featureState 1
        set CXC4012369 featureState 1
        set CXC4012791 featureState 1
        """,
}

LTE_disable_Digital_Sectorization = {
    "disable_Digital_Sectorization":
        # function: disable Digital Sectorization
                """
        set CXC4012369 featureState 0
        set CXC4012791 featureState 0
        """,
}

LTE_config_sectorShape = {
    "config_sectorShape":
        # function: configure sector shape, 0=MACRO, 1=HIGHRISE, 2=HOTSPOT, 3=MACRO_NARROW, 4=MACRO_WIDE, 5=MACRO_2LOBE, 6=MACRO_NARROW_H33
                """
        set SectorCarrier=<scId|1> sectorShape <sectorShape|0>
        """,
}

LTE_config_verticalTaperType  = {
    "config_LTE_verticalTaperType ":
        # function: configure vertical taper type to reduce upper side-lobes in elevation beamforming, 0=NO_TAPERING, 1=TYPE1, 2=TYPE2, 3=TYPE3, 4=TYPE4, 5=TYPE5. Only for AAS radios with digital tilt.
        """
        set SectorCarrier=<scId|1> verticalTaperType <verticalTaperType|0>
        """,
}


LTE_enable_UL_64QAM = {
    "enable_UL_64QAM":
        # function: enable uplink 64QAM
                """
        set CXC4011946 featureState 1
        set . ul64qamEnabled true
        """,
}

LTE_disable_UL_64QAM = {
    "disable_UL_64QAM":
        # function: disable uplink 64QAM
                """
        set CXC4011946 featureState 0
        set . ul64qamEnabled false
        """,
}

LTE_enable_DL_256QAM = {
    "enable_DL_256QAM":
        # function: enable downlink 256QAM
                """
        set CXC4011969 featureState 1
        set . dl256QamEnabled true
        """,
}

LTE_disable_DL_256QAM = {
    "disable_DL_256QAM":
        # function: disable downlink 256QAM
                """
        set CXC4011969 featureState 0
        set . dl256QamEnabled false
        """,
}

LTE_enable_UL_256QAM = {
    "enable_UL_256QAM":
        # function: enable uplink 256QAM
                """
        set CXC4012344 featureState 1
        set . ul256QamEnabled true
        """,
}

LTE_disable_UL_256QAM = {
    "disable_UL_256QAM":
        # function: disable uplink 256QAM
                """
        set CXC4012344 featureState 0
        set . ul256QamEnabled false
        """,
}

LTE_enable_Dual_Antenna_DL = {
    "enable_Dual_Antenna_DL":
        # function: enable Dual-Antenna Downlink Performance Package
                """
        set CXC4010609 featureState 1
        """,
}

LTE_enable_4x2_Quad_Antenna_DL = {
    "enable_4x2_Quad_Antenna_DL":
        # function: enable 4x2 Quad Antenna Downlink, requires Dual-Antenna DL first
                """
        set CXC4010609 featureState 1
        set CXC4011427 featureState 1
        """,
}

LTE_enable_4x4_Quad_Antenna_DL = {
    "enable_4x4_Quad_Antenna_DL":
        # function: enable 4x4 Quad Antenna Downlink, requires 4x2 Quad Antenna DL first
                """
        set CXC4011427 featureState 1
        set CXC4011667 featureState 1
        """,
}

LTE_enable_Octal_Antenna_UL = {
    "enable_Octal_Antenna_UL":
        # function: enable Octal Antenna Uplink Performance Package
                """
        set CXC4011254 featureState 1
        """,
}

LTE_enable_TM9_8x2_Octal_DL = {
    "enable_TM9_8x2_Octal_DL":
        # function: enable TM9 8x2 Octal Antenna DL, requires Octal Antenna UL first
                """
        set CXC4011254 featureState 1
        set CXC4011840 featureState 1
        set . transmissionMode 9
        set . csiRsConfigType8TxFDD
        """,
}

LTE_enable_TM9_8x4_Octal_DL = {
    "enable_TM9_8x4_Octal_DL":
        # function: enable TM9 8x4 Octal Antenna DL, requires TM9 8x2 first
                """
        set CXC4011254 featureState 1
        set CXC4011840 featureState 1
        set CXC4012198 featureState 1
        set . noOfTxAntennas 8
        """,
}

LTE_enable_TM9_AAS_TDD = {
    "enable_TM9_AAS_TDD":
        # function: enable TM9 with AAS TDD, disable other TM9 licenses
                """
        set CXC4011840 featureState 0
        set CXC4012198 featureState 0
        set CXC4012212 featureState 0
        set CXC4012421 featureState 1
        set . tm9Allowed 1
        """,
}

LTE_disable_TM9_AAS_TDD = {
    "disable_TM9_AAS_TDD":
        # function: disable TM9 with AAS TDD
                """
        set CXC4012421 featureState 0
        set . tm9Allowed 0
        """,
}

LTE_enable_TM9_AAS_FDD = {
    "enable_TM9_AAS_FDD":
        # function: enable TM9 with AAS FDD, enables LTE CSI-RS
                """
        set CXC4012243 featureState 1
        set . tm9Allowed 1
        """,
}

LTE_disable_TM9_AAS_FDD = {
    "disable_TM9_AAS_FDD":
        # function: disable TM9 with AAS FDD
                """
        set CXC4012243 featureState 0
        set . tm9Allowed 0
        """,
}

LTE_enable_AILG = {
    "enable_LTE_AILG":
        # function: enable LTE AILG (Adaptive Interference Load Generator)
                """
        set CXC4010955 featureState 1
        cr ENodeBFunction=1,AirIfLoadProfile=1
        set ENodeBFunction=1,AirIfLoadProfile=1 dlPrbLoadLevel 100
        set ENodeBFunction=1,EUtranCellFDD=<cellName|Cell1> ailgref ENodeBFunction=1,AirIfLoadProfile=1
        deb cell
        """,
}

LTE_start_AILG = {
    "start_LTE_AILG":
        # function: start LTE AILG
                """
        acc ENodeBFunction=1,EUtranCellFDD=<cellName|Cell1> startailg
        """,
}

LTE_stop_AILG = {
    "stop_LTE_AILG":
        # function: stop LTE AILG
                """
        acc ENodeBFunction=1,EUtranCellFDD=<cellName|Cell1> stopailg
        """,
}

LTE_config_digitalTilt = {
    "config_LTE_digitalTilt":
        # function: configure LTE digitalTilt, supportedTiltRange [20-120]
                """
        bl cell
        set SectorCarrier=<scId|1> digitalTilt <digitalTilt|30>
        deb cell
        """,
}

LTE_enable_Carrier_Aggregation = {
    "enable_LTE_Carrier_Aggregation":
        # function: enable LTE Carrier Aggregation, note: please enable license according to test requirements, whether it's DL 2CC, 3CC, or up to 7CC, FDD+TDD, or UL CA
                """
        set CXC4011476 featureState 1
        set CXC4011714 featureState 1
        set CXC4011980 featureState 1
        set CXC4011981 featureState 1
        set CXC4012345 featureState 1
        set CXC4012346 featureState 1
        set CXC4011922 featureState 1
        set CXC4011973 featureState 1
        """,
}

LTE_disable_Carrier_Aggregation = {
    "disable_LTE_Carrier_Aggregation":
        # function: disable LTE Carrier Aggregation, note: please disable license according to test requirements, whether it's DL 2CC, 3CC, or up to 7CC, FDD+TDD, or UL CA
        """
        set CXC4011476 featureState 0
        set CXC4011714 featureState 0
        set CXC4011980 featureState 0
        set CXC4011981 featureState 0
        set CXC4012345 featureState 0
        set CXC4012346 featureState 0
        set CXC4011922 featureState 0
        set CXC4011973 featureState 0
        """,
}

LTE_enable_TM9_ModeSwitching = {
    "enable_LTE_TM9_ModeSwitching":
        # function: enable LTE TM9 ModeSwitching, note: TM9 enable is the prerequisite, and for FDD it's TM9-TM4 switching, for TDD it's TM9-TM3 switching
        """
        set CXC4012212 featureState 1
        set . tm9ModeSwitchingEnabled true
        """,
}

LTE_disable_TM9_ModeSwitching = {
    "disable_LTE_TM9_ModeSwitching":
        # function: disable LTE TM9 ModeSwitching
        """
        set CXC4012212 featureState 0
        set . tm9ModeSwitchingEnabled false
        """,
}

LTE_configure_TM9_mode = {
    "configure_LTE_TM9_mode":
        # function: 
        """
        # TDD pattern depends on your configuration
        setm . tddUlDlPattern=2 tddSpecialSlotPattern=7
        # (DL256QAM)
        set CXC4011969 featureState 1
        set EUtranCell dl256QamEnabled true
        # (UL64QAM)
        set CXC4011946 featureState 1
        set EUtranCell ul64qamEnabled true
        # (UL256QAM)
        set CXC4012344 featureState 1
        set EUtranCell ul256qamEnabled true
        set . transmissionMode 9
        set . csiRsEnabled true
        set . tm9Allowed true
        set CXC4012421 featureState 1
        # (MACRO)
        set . sectorShape  0
        #Enable mandatory license for TM9
        #Octal Antenna Uplink Performance Package
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011254 featureState 1
        #TM9 8x2 Octal Antenna Downlink Performance Package
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011840 featureState 1
        """,
}

LTE_enable_Intelligent_Power_Emission_Control = {
    "enable_LTE_Intelligent_Power_Emission_Control":
        #function: enable LTE MR7304 SP4: Intelligent Power Emission Control
                """
        crn ManagedElement=1,ENodeBFunction=1,SectorCarrier=1,PowerBackoff=1
        powerBackoffEnabled true
        powerBackoffAvgTime 360
        powerBackoffThresh 500
        end
        set CXC4012486 featureState 1
        set CXC4012111 featureState 1
        set CXC4011983 featureState 1
        set CXC4012034 featureState 1
        set CXC4012020 featureState 1
        """,
}

LTE_enable_Cell_basic_EIRP_and_CBRS_setting = {
    "enable_LTE_Cell_basic_EIRP_and_CBRS_setting":
        #function: LTE Cell basic EIRP and CBRS setting
                """
        bl cell
        set . cbrsCell  true
        accn EUtranCellTDD setCbrsTxExpireTime 90000
        set . maxAllowedEirpPsd 3477
        deb cell
        """,
}

LTE_enable_PDCCH_Power_Boost = {
    "enable_LTE_PDCCH_Power_Boost":
        # function: enable LTE PDCCH Power Boost
                """
        bl cell
        set CXC4011515 featureState 1  
        set CXC4011482 featurestate 1
        set . pdcchCongCtrlParamEnabled true
        set . pdcchPowerBoostMax  <pdcchPowerBoostMax|6>
        set . pdcchPowerBoostMaxCong <pdcchPowerBoostMaxCong|6> 
        deb cell
        """,
}

LTE_enable_feature_Adjustable_CRS_Power = {
    "enable_LTE_feature_Adjustable_CRS_Power":
        #function: LTE feature Adjustable CRS Power
                """
        bl cell
        set  CXC4011480 featureState 1  
        set . adjustCrsPowerEnhEnabled true
        deb cell
        """,
}

LTE_enable_SRS_based_TM8_SU_MIMO = {
    "LTE_enable_SRS_based_TM8_SU_MIMO":
        #function: set TDD pattern and power etc. as requested
        """
        bl cell
        set CXC4011969 featureState 1
        set CXC4011946 featureState 1
        set . dl256QamEnabled true
        set . ul64qamEnabled true
        set . ul256qamEnabled true
        set . transmissionMode 8
        set . ulSrsEnable true
        set . srsAllocationV2TddAasEnabled true
        deb cell
        """,
}

LTE_enable_SRS_based_TM8_MU_MIMO = {
    "LTE_enable_SRS_based_TM8_SU_MIMO":
        #function: set TDD pattern and power etc. as requested
        """
        bl cell
        set CXC4011969 featureState 1
        set CXC4011946 featureState 1
        set . dl256QamEnabled true
        set . ul64qamEnabled true
        set . ul256qamEnabled true
        set . transmissionMode 8
        set . ulSrsEnable true
        set . srsAllocationV2TddAasEnabled true
        
        SC: 229:2100,230:1048,2346:1800,257:2000
        set CXC4012257 featureState 1
        set CXC4012185 featureState 1
        set CXC4012183 featureState 1
        set CXC4010319 featureState 1
        set CXC4011074 featureState 0
        set CXC4011255 featureState 0
        set CXC4012023 featureState 0
        set CXC4011482 featureState 1
        set CXC4011515 featureState 1
        set CXC4011714 featureState 0
        set . tm8ModeSwitchingEnabled false
        set . pdcchCfiMode 0
        set . sectorShape 2
        set . noOfPucchSrUsers 24
        set . noOfPucchCqiUsers 24
        set . dlMaxMuMimoLayers 8
        set . ulMaxMuMimoLayers 4
        deb cell
        """,
}

LTE_PDCCH_Power_Boost_configuration = {
    "LTE_PDCCH_Power_Boost_configuration":
        # function: configure LTE cell with PDCCH Power Boost and enable trace logs
        """
        crn ENodeBFunction=1,SectorCarrier=1
        sectorFunctionRef NodeSupport=1,SectorEquipmentFunction=AAS-1
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=B66
        earfcndl 66486
        earfcnul 132022
        cellId 1
        physicalLayerCellIdGroup 161
        physicalLayerSubCellId 0
        tac 8448
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=1
        dlChannelBandwidth 10000
        ulChannelBandwidth 10000
        additionalPlmnList d
        additionalPlmnReservedList d
        end
        
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=66486
        arfcnValueEUtranDl 66486
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=B66,EUtranFreqRelation=B66
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=66486
        cellReselectionPriority 7
        end
        
        cr ENodeBFunction=1,TermPointToMme=1
        set ENodeBFunction=1,TermPointToMme=1 ipAddress1 10.163.41.97
        deb ENodeBFunction=1,TermPointToMme=1
        
        set . dl256QamEnabled true
        set . ul256QamEnabled true
        set . transmissionmode 3
        set . pdcchCfiMode 5
        set . sectorShape 0
        set . verticalTaperType 4
        
        # PDCCH Power Boost (LTEFDD/TDD)
        set CXC4011515 featureState 1
        # Enhanced PDCCH Link Adaptation
        set CXC4011482 featurestate 1
        set . pdcchCongCtrlParamEnabled true
        # Range:0 to 6
        set . pdcchPowerBoostMax 6
        # Range:0 to 6
        set . pdcchPowerBoostMaxCong 6
        
        
        # useful traces for verification
        bbte @LRAT log enable bbEqm00000* UPCDL.146
        bbte @LRAT log enable bbEqm00000* UPCDL.1695
        bbte @LRAT log enable bbEqm00000* UPCDL.235
        bbte @LRAT log enable bbEqm00000* UPCDL.2368
        bbte @LRAT log enable bbEqm00000* UPCDL.459
        bbte @LRAT log enable bbEqm00000* UPCDL.460
        bbte @LRAT log enable bbEqm00000* UPCDL.478
        bbte @LRAT log enable bbEqm00000* UPCDL.479
        """,
}

LTE_CRS_Power_Boost_configuration = {
    "LTE_CRS_Power_Boost_configuration":
        # function: configure LTE cell with Adjustable CRS Power
        """
        crn ENodeBFunction=1,SectorCarrier=1
        sectorFunctionRef NodeSupport=1,SectorEquipmentFunction=AAS-1
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=Cell1_B25_20MHz
        earfcndl 8140
        earfcnul 26140
        cellId 1
        physicalLayerCellIdGroup 161
        physicalLayerSubCellId 0
        tac 1
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=1
        dlChannelBandwidth 20000
        ulChannelBandwidth 20000
        additionalPlmnList d
        additionalPlmnReservedList d
        end
        
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=8140
        arfcnValueEUtranDl 8140
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=Cell1_B25_20MHz,EUtranFreqRelation=Cell1_B25_20MHz
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=8140
        cellReselectionPriority 7
        end
        
        # enable Adjustable CRS Power
        set . adjustCrsPowerEnhEnabled true
        # set crsGain 300（3db）
        set . crsGain 300
        """,
}