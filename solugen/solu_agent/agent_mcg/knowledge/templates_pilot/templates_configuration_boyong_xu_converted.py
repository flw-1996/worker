# ==================== 转换后的独立字典 ====================

SSB_Power_Enhancement = {
    "SSB_Power_Enhancement":
        # SSB功率提升 信号增强 NR小区功率配置 SSB power boost signal enhancement - SSB power boost for NR cells
        # 功能：提升NR小区SSB信号功率和覆盖范围
        # 关键词：SSB功率 信号增强 功率提升 NR小区 power boost
                """
        bl GNBDUFunction=1,NRCellDU
        bl GNBDUFunction=1,NRSectorCarrier
        set CXC4012500 featureState 1
        set NRCellDU ssbPowerBoost 3
        deb GNBDUFunction=1,NRSectorCarrier
        deb GNBDUFunction=1,NRCellDU
        """,
}

SSB_Power_Enhancement = {
    "SSB_Power_Enhancement":
        # SSB功率提升 信号增强 NR小区功率配置 SSB power boost signal enhancement - SSB power boost for NR cells
        # 功能：提升NR小区SSB信号功率和覆盖范围
        # 关键词：SSB功率 信号增强 功率提升 NR小区 power boost
                """
        bl GNBDUFunction=1,NRCellDU
        bl GNBDUFunction=1,NRSectorCarrier
        set CXC4012500 featureState 1
        set NRCellDU ssbPowerBoost 3
        deb GNBDUFunction=1,NRSectorCarrier
        deb GNBDUFunction=1,NRCellDU
        """,
}

DU_Low_DC_voltage_indication = {
    "DU_Low_DC_voltage_indication":
        # DU低电压提示开启 低电压告警配置 电压指示 - DU low voltage indication enable low DC voltage alarm
        # 功能：在DU上开启低电压提示和告警配置测试
        # 关键词：低电压 电压告警 DU告警 voltage indication alarm
        # step 1: how to enable indication
        # step 2: how to trigger indication via coli command, then check alarm
        # step 3: cease alarm
                """
        get EnergyMeter lowDcInputVoltageNotification
        acl FieldReplaceableUnit=DU,EnergyMeter=1
        accn FieldReplaceableUnit=DU,EnergyMeter=1 configureLowDcInputVoltageNotification 5 -430 -600 50 50
        get EnergyMeter lowDcInputVoltageNotification
        upmivoltage set -40000
        alt
        upmivoltage reset
        alt
        """,
}

Rilink_Cable_Delay_Check = {
    "Rilink_Cable_Delay_Check":
        # 链路时延检查 rilink电缆延迟 链路可观测性 cable delay check - Check rilink cable delay link observability
        # 功能：检查rilink和cable的时延性能
        # 关键词：rilink时延 rilink delay, rilink latency, rilink端口时延
                """
        inv
        sdi
        pmx rilink -m <time_period>
        """,
}

DRX_Retransmission_Timer_Feature = {
    "DRX_Retransmission_Timer_Feature":
        # DRX重传定时器 节能功能激活 NR自适应DRX - DRX retransmission timer NR Service-Adaptive DRX activation
        # 功能：激活DRX重传定时器节能功能
        # 关键词：DRX定时器 重传功能 节能模式 自适应DRX
                """
        set CXC4012548 featureState 1
        cr ManagedElement=1,GNBCUCPFunction=1,UeGroupSelection=1
        crn ManagedElement=1,GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=1
        prefUeGroupId 1
        prefUeGroupPriority 10
        selectionCriteria 5qi==1
        end
        crn ManagedElement=1,GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=1
        UeGroupId 1
        UeGroupPriority 20
        selectionCriteria 5qi==1
        end
        cr GNBDUFunction=1,UeCC=1,DrxProfile=ejoytre
        lpr GNBDUFunction=1,UeCC=1,DrxProfile=
        set NRCellDU=1 drxProfileRef GNBDUFunction=1,UeCC=1,DrxProfile=ejoytre
        get . drxProfileRef
        crn ManagedElement=1,GNBDUFunction=1,UeCC=1,DrxProfile=ejoytre,DrxProfileUeCfg=1
        drxEnabled            true
        drxInactivityTimer                   8
        drxLongCycle                         10
        drxOnDurationTimer                   40
        drxRetransmissionTimerDl             6
        drxRetransmissionTimerUl             6
        ueGroupList                          1
        end
        pget NRCELLDU pmDrxSleepTime|pmDrxTotalTime|MacHarqDl
        """,
}

DL_MAC_Throughput_Limitation = {
    "DL_MAC_Throughput_Limitation":
        # 下行MAC吞吐量限制 速率控制配置 DL MAC限速 - DL MAC throughput limitation rate control configuration
        # 功能：配置和限制DL MAC层的最大传输速率
        # 关键词：MAC限速 下行限制 吞吐量控制 速率配置
                """
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012611 featureState 1
        cr ManagedElement=1,GNBCUCPFunction=1,UeGroupSelection=1
        crn ManagedElement=1,GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=1
        UeGroupId 1
        UeGroupPriority 10
        selectionCriteria  plmn == {262-80}
        end
        crn GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1
        linkAdaptationUeMode 0
        dlMaxBitrate 4
        end
        set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base dlMaxBitrate -1
        set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base
        cr1x GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=1
        linkAdaptationUeCfgRef GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1
        UeGroupList 1
        PrefUeGroupList 
        end
        set NRCellDU=1 ueBbProfileRef GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default
        lpr UeGroupSelection=
        get UeGroupSelectionProfile=
        lpr LinkAdaptation
        get LinkAdaptationUeCfg=
        lpr UeBbProfile
        get UeBbProfileUeCfg=
        get NRCellDU= ueBbProfileRef
        """,
}

PUSCH_Repetition_TypeA_Config = {
    "PUSCH_Repetition_TypeA_Config":
        # PUSCH重复传输A类型 上行重传配置 UE能力配置 - PUSCH repetition Type A uplink retransmission configuration
        # 功能：配置PUSCH重复传输A类型和UE能力
        # 关键词：PUSCH重传 上行重复 TypeA配置 UE能力
                """
        set CXC4012621 featureState 1
        cr1x GNBDUFunction=1,DU5qiTable=1
        set1x GNBDUFunction=1,DU5qiTable=1 default5qiTable true
        cr1x GNBDUFunction=1,DU5qiTable=1,DU5qi=1
        1
        set1x GNBDUFunction=1,DU5qiTable=1,DU5qi=1 aqmMode MODE2
        commit
        setm GNBDUFunction=1,DU5qiTable=1,DU5qi=1 logicalChannelGroupId 1
        cr1x GNBDUFunction=1,DU5qiTable=1,DU5qi=9
        9
        set1x GNBDUFunction=1,DU5qiTable=1,DU5qi=9 aqmMode MODE1
        commit
        setm GNBDUFunction=1,DU5qiTable=1,DU5qi=9 logicalChannelGroupId 5
        set CXC4012475 featureState 1
        cr GNBDUFunction=1,QosPriorityMapping=1
        cr GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1
        setm GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1 priorityDomain 16 priorityLevelsList 20
        cr GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1
        set GNBCUCPFunction=1,NRCellCU= mcfbCellProfileRef GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1
        cr GNBDUFunction=1,UeCC=1,PuschRep=1
        set GNBDUFunction=1,DU5qiTable=1,DU5qi=1 puschRepRef GNBDUFunction=1,UeCC=1,PuschRep=1
        cr GNBCUCPFunction=1,uegroupselection=1
        crn GNBCUCPFunction=1,UeGroupSelection=1,UeGroupSelectionProfile=1
        ueGroupId 1
        ueGroupPriority 1
        selectionCriteria 5qi==1
        end
        crn GNBCUCPFunction=1,UeGroupSelection=1,PrefUeGroupSelectionProfile=1
        prefUeGroupId 1
        prefUeGroupPriority 1
        selectionCriteria 5qi==1
        end
        crn GNBDUFunction=1,UeCC=1,PuschRep=1,PuschRepUeCfg=1
        puschRepMode 1
        ueGroupList 1
        end
        set NRCellDU drxProfileEnabled true
        cr GNBDUFunction=1,UeCC=1,DrxProfile=1 
        set NRCellDU drxProfileRef GNBDUFunction=1,UeCC=1,DrxProfile=1 
        set GNBDUFunction=1,UeCC=1,DrxProfile=1,DrxProfileUeCfg=Base drxInactivityTimer 15
        set GNBDUFunction=1,UeCC=1,DrxProfile=1,DrxProfileUeCfg=Base drxLongCycle 10
        set GNBDUFunction=1,UeCC=1,DrxProfile=1,DrxProfileUeCfg=Base drxOnDurationTimer 39
        crn GNBDUFunction=1,UeCC=1,DrxProfile=1,DrxProfileUeCfg=1
        drxEnabled true
        drxInactivityTimer 8
        drxLongCycle 4
        drxOnDurationTimer 39
        drxRetransmissionTimerDl 8
        drxRetransmissionTimerUl 8
        ueGroupList 1
        end
        labsysconwrite RP1721
        """,
}

BoCS_Deep_Sleep_Energy_Saving = {
    "BoCS_Deep_Sleep_Energy_Saving":
        # BoCS深度睡眠 节能模式激活 能耗优化配置 - BoCS deep sleep energy saving mode activation
        # 功能：激活BoCS1.0和深度睡眠节能功能
        # 关键词：BoCS睡眠 深度节能 能耗优化 睡眠模式
                """
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterAdvCfg=1
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterCellProfile=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1
        set TimeSchedulingGroup=1,TimeSchedulingWindow=1 epBoosterCellProfileRef EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 epBoosterAdvCfgRef EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1
        set EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1          wakeupPeriodicEsDuration  5
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 wakeupRequiredTime 300 
        set GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1 stopTime 23:59
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1 sleepEvaluateTimeWindow 300
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1 wakeupEvaluateTimeWindow 300
        set . altDepHBoCSEnabled true
        set GNBCUCPFunction=1,NRCellCU= epBoCSTimeSchedulingGroupRef ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        set GNBCUCPFunction=1,NRCellCU= epBoCSMode 1
        """,
}

UL_SBPS_Feature_Control = {
    "UL_SBPS_Feature_Control":
        # 上行SBPS功能 特征开关控制 状态查询管理 - UL SBPS feature switch control status query
        # 功能：控制UL SBPS功能开关和查询当前状态
        # 关键词：SBPS开关 上行功能 状态查询 功能控制
                """
        lh ru rxm brc all sbps-disable
        lh ru rxm brc all sbps-enable
        lh ru rxm sbps all dump | grep -E 'currentState|SbpsService|isSbpsCapable|carrierId'"
        """,
}

NR_MIMO_Sleep_Configuration = {
    "NR_MIMO_Sleep_Configuration":
        # MIMO睡眠模式 大规模MIMO节能 睡眠配置管理 - MIMO sleep mode massive MIMO energy saving configuration
        # 功能：添加和配置MIMO睡眠模式节能功能
        # 关键词：Massive MIMO Sleep, MIMO Sleep, MIMO睡眠 大规模天线 节能配置 睡眠管理
                """
        set CXC4012378 FeatureState 1
        set CXC4012740 FeatureState 1
        cr GNBDUFunction=1,MassiveMimoSleep=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr MassiveMimoSleep=1,MMimoSleepProfile=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1
        MassiveMimoSleep=1,MMimoSleepProfile=1
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 startTime 00:00
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 stopTime 23:59
        bl cell
        bl NRSectorCarrier
        set NRSectorCarrier= mMimoSleepTimeGroupRef MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        set NRSectorCarrier= massiveMimoSleepEnabled 0
        set NRCellDU= ssbPowerBoostMMimoSleep 3
        deb NRSectorCarrier
        deb cell
        """,
}

MR7304_SP4_Intelligent_Power_Emission_Control = {
    "MR7304 SP4: Intelligent Power Emission Control":
        #function: MR7304 SP4: Intelligent Power Emission Control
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

ECO_Mode_Sleep = {
    "ECO Mode Sleep":
        #function: ECO mode sleep
                """
        bl cell
        bl NRSectorCarrier
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 
        GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        set  MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 mMimoSleepProfileRef MassiveMimoSleep=1,MMimoSleepProfile=1
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1 sleepMode 1
        setm MMimoSleepTimeWindow=1 startTime 00:00 stopTime 23:59
        set NRSectorCarrier=1 mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        set NRSectorCarrier massiveMimoSleepEnabled 1
        set CXC4012740 FeatureState 1
        scw RP2041:60,RP2042:60,RP2043:60"
        """,
}

TX_Mute_Sleep = {
    "TX Mute Sleep":
        #function: TX mute sleep
                """
        bl cell
        bl NRSectorCarrier
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 
        GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        set  MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 mMimoSleepProfileRef MassiveMimoSleep=1,MMimoSleepProfile=1
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1 sleepMode 0
        setm MMimoSleepTimeWindow=1 startTime 00:00 stopTime 23:59
        set NRSectorCarrier=1 mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        set NRSectorCarrier massiveMimoSleepEnabled 1
        set CXC4012378 FeatureState 1
        """,
}

EMF = {
    "EMF":
        #function: EMF
                """
        set CXC4012631 FeatureState 1
        scw RP1245:1
        cr GNBDUFunction=1,NRSectorCarrier=1,PowerBackoffDir=1
        360
        true
        powerBackoffDirThresh1=1000,powerBackoffDirThresh2=1000,powerBackoffDirThresh3=250,powerBackoffDirThresh4=250,powerBackoffDirThresh5=250,powerBackoffDirThresh6=1000,powerBackoffDirThresh7=1000,powerBackoffDirThresh8=1000
        """,
}

DSDeep_Sleep_DB_Set = {
    "DS(Deep Sleep) DB Set":
        #function: Deep sleep DB value set
                """
        lh ru db list */deepSleepLevel
        //pre-setting
        lh ru db prod del /id_prdType_8.1.x/deepSleepLevel
        lh ru db prod del /id_prdType_8.1.x/deepSleepProtectLevel
        lh ru db prod copy /id_prdType_8.1.x/deepSleepLevel
        lh ru db prod copy /id_prdType_8.1.x/deepSleepProtectLevel
        //deep sleep 1.0
        lh ru db resize /id_prdType_8.1.x/deepSleepLevel 1
        lh ru db write /id_prdType_8.1.x/deepSleepLevel 10 
        lh ru db resize /id_prdType_8.1.x/deepSleepProtectLevel 1
        lh ru db write /id_prdType_8.1.x/deepSleepProtectLevel 10
        lh ru db prod save
        Reboot RU
        //deep sleep 2.0
        lh ru db resize /id_prdType_8.1.x/deepSleepProtectLevel 2
        lh ru db write /id_prdType_8.1.x/deepSleepProtectLevel 20 10
        lh ru db resize /id_prdType_8.1.x/deepSleepLevel 2
        lh ru db write /id_prdType_8.1.x/deepSleepLevel  20 10
        lh ru db prod save
        Reboot RU
        //deep sleep 4.0 & 5.0
        lh ru db resize /id_prdType_8.1.x/deepSleepProtectLevel 4
        lh ru db write /id_prdType_8.1.x/deepSleepProtectLevel 50 40 20 10
        lh ru db resize /id_prdType_8.1.x/deepSleepLevel 4
        lh ru db write /id_prdType_8.1.x/deepSleepLevel  50 40 20 10
        lh ru db prod save
        Reboot RU
        """,
}

DSDeep_Sleep_1_0_2_0_4_0_Trigger_by_MO = {
    "DS(Deep Sleep) 1.0/2.0/4.0 Trigger by MO":
        #function: Deep Sleep 1.0/2.0/4.0 Trigger by MO
                """
        //enter deep sleep
        bl nrs
        acc FieldReplaceableUnit=AAS-1 activateDeepSleep
        deb nrs
        //exit deep sleep
        bl nrs
        acc FieldReplaceableUnit=AAS-1 deactivateDeepSleep
        deb nrs
        """,
}

DSDeep_Sleep_5_0_Trigger_by_MO = {
    "DS(Deep Sleep) 5.0 Trigger by MO":
        #function: MO trigger deep sleep 5.0
                """
        bl nrs
        acc FieldReplaceableUnit=AAS-1 activateDeepSleepWithDuration
        60 // automatic exit deep sleep 5.0 after 60 minutes
        deb nrs
        """,
}

Mute_Branch_to_Degrade_Cell = {
    "Mute Branch to Degrade Cell":
        #function: Mute branch to degrade cell
                """
        lh ru tc dump  //check branch status
        lh ru tc sensor getlimit mibTempSv:2 //check threshold
        lh ru ts r | grep mibtemp //check current temperature
        lh ru tc sensor setlimit mibTempSv:2 300 400 1150 //set mute branch threshold to 40°
        """,
}

Trigger_High_Temperature_Alarm = {
    "Trigger High Temperature Alarm":
        #function: Trigger high temperature alarm
                """
        lh ru ts r | grep -i temp // check current temperature
        lh ru eqpm svte get PaFinal:30 // check current threshold
        lh ru eqpm svte set PaFinal:30 0 -5 -300 -430 //set high temp threshold to 0°, low temp threshold to -43°
        lh ru fm getfaults detail
        lh ru llog -l
        """,
}

TDD_LTE_Cell_TM8_SRS_MUMIMO_setDL_12_UL_8_layer = {
    "TDD LTE Cell TM8 SRS MUMIMO set(DL 12/UL 8 layer)":
        #function: function: TDD LTE Cell TM8 SRS MUMIMO set(DL 12/UL 8 layer)
                """
        bl cell
        set TDD pattern and power etc. as requested.
        set CXC4011969 featureState 1 (DL256QAM)
        set . dl256QamEnabled true
        set CXC4011946 featureState 1 (UL64QAM)
        set . ul64qamEnabled true
        set . transmissionMode 8
        set . ulSrsEnable true
        set CXC4012183 featureState 1   //Multiuser MIMO Downlink
        set CXC4010319 featureState 1   //Interference  Rejection Combining
        set CXC4011074 featureState 0   //Uplink Frequency-Selective Scheduling
        set CXC4011255 featureState 0   //Downlink Frequency-Selective Scheduling
        set CXC4012023 featureState 0   //UpPTS Interference Reporting
        set CXC4011482 featureState 1   //Enhanced PDCCH Link Adaptation
        set CXC4011515 featureState 1   //PDCCH Power Boost-7
        set . dlMaxMuMimoLayers: 12
        set . ulMaxMuMimoLayers: 8
        set . pdcchCfiMode :0
        deb cell
        """,
}

LTE_feature_Adjustable_CRS_Power = {
    "LTE feature Adjustable CRS Power":
        #function: LTE feature Adjustable CRS Power
                """
        bl cell
        set  CXC4011480 featureState  1  
        set . adjustCrsPowerEnhEnabled true
        deb cell
        """,
}

LTE_Cell_basic_EIRP_and_CBRS_setting = {
    "LTE Cell basic EIRP and CBRS setting":
        #function: LTE Cell basic EIRP and CBRS setting
                """
        bl cell
        set CXC4012491 featureState 1
        set . cbrsCell  true
        accn EUtranCellTDD setCbrsTxExpireTime 90000
        set . maxAllowedEirpPsd 3477
        deb cell
        """,
}

NR_Cell_basic_EIRP_and_CBRS_setting = {
    "NR Cell basic EIRP and CBRS setting":
        #function: NR Cell basic EIRP and CBRS setting
                """
        bl sector
        bl cell
        set CXC4012491 featureState 1
        set . cbrsCell  true
        accn EUtranCellTDD setCbrsTxExpireTime 90000
        set . maxAllowedEirpPsd 3477
        deb sector
        deb cell
        """,
}

LTE_feature_PDCCH_Power_Boost = {
    "LTE feature PDCCH Power Boost":
        #function: LTE feature PDCCH Power Boost
                """
        bl cell
        set CXC4011515 featureState  1  
        set CXC4011482 featurestate 1
        set . pdcchCongCtrlParamEnabled true
        set . pdcchPowerBoostMax  6
        set . pdcchPowerBoostMaxCong 6 
        deb cell
        """,
}

enable_PMI_based_PDCCH_Beamforming_in_NR = {
    "enable_PMI_based_PDCCH_Beamforming_in_NR":
        # function: enable PMI based PDCCH Beamforming in NR, SC RP1988 might be optional
                """
		bl cell
		set CXC4012589 featureState 1
		set CXC4012832 FeatureState 1
		set . pdcchBeamOptMode 2
		labsysconwrite RP1988 7 
		deb cell
        """,
}

enable_NR_SSB_power_boost = {
    "enable_NR_SSB_power_boost":
        # function: enable NR SSB power boost, note the value should be set according to test requirement
                """
		bl cell
		set CXC4012500 featureState 1
		set . trsPowerBoosting <trsPowerBoosting value>
		set . ssbPowerBoost <ssbPowerBoost value> 
		deb cell
        """,
}

enable_NR_PRACH_format1_support_for_FDD = {
    "enable_NR_PRACH_format1_support_for_FDD":
        # function: enable NR PRACH format 1 support for FDD
                """
		bl cell
		set CXC4012424 featureState 1
		set . rachPreambleFormat 2
		set . cellRange 100000
		deb cell
        """,
}

enable_NR_extended_range_upto_15km = {
    "enable_NR_extended_range_upto_15km":
        # function: enable NR Extended range up to 15 km, note: CXC4012347 is the license used for Mid-band, and CXC4012424 is used for Low-band
                """
		bl cell
		set CXC4012347 featureState 1
		set . rachPreambleFormat 0
		set . cellRange 15000
		deb cell
        """,
}

enable_NR_Staic_2symbol_PDCCH_for_FDD = {
    "enable_NR_Staic_2symbol_PDCCH_for_FDD":
        # function: enable NR Static 2 symbol PDCCH for FDD
                """
		bl cell
		set . pdcchSymbConfig STATIC_2<1>
		deb cell
        """,
}

enable_NR_Dynamic_3symbol_PDCCH_in_LB = {
    "enable_NR_Dynamic_3symbol_PDCCH_in_LB":
        # function: enable Dynamic 3 symbol NR PDCCH in LB
                """
		bl cell
		set . pdcchSymbConfig ADAPT_MAX_3 <3>
		deb cell
        """,
}

enable_NR_flexible_channel_bandwidth_PRB_blanking = {
    "enable_NR_flexible_channel_bandwidth_PRB_blanking":
        # function: enable NR flexible channel bandwidth PRB blanking, note: the value should be set according to test requirement
                """
		bl cell
		set . dlStartCrb 0
		set . ulStartCrb 0
		set . dlAvailableCrbs <dlAvailableCrbs>
		set . ulAvailableCrbs <ulAvailableCrbs>
		deb cell
        """,
}

config_NR_coverageShape = {
    "config_NR_coverageShape":
        # function: configure NR coverageShape, 0=PRODUCT_DEAFULT, 1=MACRO_1, 2=HIGHRISE_1, 3=HOTSPOT_1, 7=STREET_COVERAGE_1, 8=STREET_HOTSTPOT_1, 9=STREET_HOTSPOT_WIDE_1, 10=FLEXIBLE_COVERAGE_1
                """
        bl cell
        set NRSectorCarrier=<scId|1>,CommonBeamforming=<scId|1> coverageShape <coverageShape|1>
        deb cell
        """,
}

config_NR_digitalTilt = {
    "config_NR_digitalTilt":
        # function: configure NR digitalTilt, supportedTiltRange [20-120]
                """
        bl cell
        set NRSectorCarrier=<scId|1>,CommonBeamforming=<scId|1> digitalTilt <digitalTilt|30>
        deb cell
        """,
}

enable_NR_reciprocity_MU_MIMO = {
    "enable_NR_reciprocity_MU_MIMO":
        # function: configure NR reciprocity MU MIMO, for TDD ONLY, FDD doesn't support
                """
        bl cell
        set CXC4011969 featureState 1
        set CXC4012493 featureState 0
        set CXC4012492 featureState 1
        set CXC4012510 featureState 1
        set CXC4012590 featureState 1
        set CXC4012406 featureState 1
        set CXC4012330 featureState 1
        set NRCellDU dl256QamEnabled true
        set NRCellDU ul256QamEnabled true
        set NRCellDU advancedDlSuMimoEnabled true
        set NRCellDU srsPeriodicity 40
        set NRCellDU ulMaxMuMimoLayers <ulMaxMuMimoLayers|4>
        set NRCellDU dlMaxMuMimoLayers <ulMaxMuMimoLayers|8>
        set . maxNoOfAdvancedDlMuMimoLayers <maxNoOfAdvancedDlMuMimoLayers|16>
        set . coverageShape 3
        set GNBDUFunction=1,NRCellDU= maxPf3Resources 4
        deb cell
        """,
}

enable_NR_reciprocity_SU_MIMO = {
    "enable_NR_reciprocity_SU_MIMO":
        # function: configure NR reciprocity SU MIMO, for TDD ONLY, FDD doesn't support
                """
        bl cell
        set CXC4011969 featureState 1
        set CXC4012493 featureState 1
        set CXC4012492 featureState 1
        set NRCellDU dl256QamEnabled true
        set NRCellDU ul256QamEnabled true
        set NRCellDU advancedDlSuMimoEnabled true
        set NRCellDU srsPeriodicity 40
        deb cell
        """,
}

config_LTE_digitalTilt = {
    "config_LTE_digitalTilt":
        # function: configure LTE digitalTilt, supportedTiltRange [20-120]
                """
        bl cell
        set SectorCarrier=<scId|1> digitalTilt <digitalTilt|30>
        deb cell
        """,
}

enable_LTE_Carrier_Aggregation = {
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

disable_LTE_Carrier_Aggregation = {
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

enable_LTE_TM9_ModeSwitching = {
    "enable_LTE_TM9_ModeSwitching":
        # function: enable LTE TM9 ModeSwitching, note: TM9 enable is the prerequisite, and for FDD it's TM9-TM4 switching, for TDD it's TM9-TM3 switching
                """
        set CXC4012212 featureState 1
        set . tm9ModeSwitchingEnabled true
        """,
}

disable_LTE_TM9_ModeSwitching = {
    "disable_LTE_TM9_ModeSwitching":
        # function: disable LTE TM9 ModeSwitching
                """
        set CXC4012212 featureState 0
        set . tm9ModeSwitchingEnabled false
        """,
}

enable_Boradcast_eMBMS_related_licenses = {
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
}

config_Broadcast_eMBMS_related_MOMs = {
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
        10
        7
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2
        11
        7
        end
        deb ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1
        deb ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2
        set Mbms=1,MbsfnArea=1 serviceAreaId 89 90
        set Mbms=1,MbsfnArea=2 serviceAreaId 91 92 

        set ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1 commonSFAllocList radioframeAllocationPeriod=1,radioframeAllocationOffset=0,subframeAllocation=1,subframeAllocationOneFrame=111111,subframeAllocationFourFrame=000000000000000000000000
        set ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2 commonSFAllocList radioframeAllocationPeriod=1,radioframeAllocationOffset=0,subframeAllocation=1,subframeAllocationOneFrame=111111,subframeAllocationFourFrame=000000000000000000000000

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1,PmchMch=1
        14
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2,PmchMch=1
        14
        end
        set ENodeBFunction=1,Mbms=1,MbsfnArea=1,PmchMch=1 sfAllocEnd 95
        set ENodeBFunction=1,Mbms=1,MbsfnArea=2,PmchMch=1 sfAllocEnd 191

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1,PmchMch=1,MbmsService=1
        mcc=460,mnc=99,mncLength=2,serviceId=15728647
        1
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2,PmchMch=1,MbmsService=1
        mcc=460,mnc=99,mncLength=2,serviceId=15728649
        1
        end

        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=1,MbsfnAreaCellRelation=FDD1
        ENodeBFunction=1,EUtranCellFDD=1
        false
        end
        crn ManagedElement=1,ENodeBFunction=1,Mbms=1,MbsfnArea=2,MbsfnAreaCellRelation=FDD2
        ENodeBFunction=1,EUtranCellFDD=2
        false
        end

        set1 . neighCellConfig 0

        """,
}

enable_VoLTE_related_licenses = {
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
}

config_VoLTE_related_MOMs = {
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

