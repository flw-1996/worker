
NR_BoCS_BOOSTER_CARRIER_SLEEP_TEMPLATES = {
    "config_NR_BoCS1.1_Booster_Carrier_Sleep_1.1": 
        # function: 配置NR BoCS1.1(Booster Carrier Sleep版本1.1) | enable BoCS1.1(NR Booster Carrier Sleep v1.1) (epBoCSMode=1)
        # wakeupPeriodicEsDuration: 0,5-1440 分钟, default=0
        # sleepEvaluateTimeWindow: 60-3600 秒, default=600
        # sleepFilterTimePercentage: 0-100 %, default=90, recommend=100
        # wakeupRequiredTime: 2-600 秒, default=180
        # stopTime: 格式 YYYYMMDD hh:mm
        """
        bl cell
        bl nrsec
        set . altDepHBoCSEnabled true
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterAdvCfg=1
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterCellProfile=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1

        set TimeSchedulingGroup=1,TimeSchedulingWindow=1 epBoosterCellProfileRef EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 epBoosterAdvCfgRef EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1
        set GNBCUCPFunction=1,NRCellCU= epBoCSTimeSchedulingGroupRef ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1

        setm GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 wakeupRequiredTime <wakeupRequiredTime|180>
        setm EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg wakeupPeriodicEsDuration <wakeupPeriodicEsDuration|5>
        setm EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg sleepEvaluateTimeWindow <sleepEvaluateTimeWindow|600>
        set EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg sleepFilterTimePercentage <sleepFilterTimePercentage|100>
        set GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1 stopTime <stopTime|23:59>

        deb nrsec
        deb cell
        wait 20
        lt all
        setm . epBoCSTimeSchedulingGroupRef ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        setm . epBoCSMode 1
        """,
    "config_NR_BoCS1.0_Booster_Carrier_Sleep_1.0": 
        # function: 配置NR BoCS1.0(Booster Carrier Sleep版本1.0) | enable BoCS1.0(NR Booster Carrier Sleep v1.0) (epBoCSMode=1)
        # wakeupPeriodicEsDuration: 0,5-1440 分钟, default=0
        # sleepEvaluateTimeWindow: 60-3600 秒, default=600
        # sleepFilterTimePercentage: 0-100 %, default=90, recommend=100
        # wakeupRequiredTime: 2-600 秒, default=180
        # stopTime: 格式 YYYYMMDD hh:mm
        """
        bl cell
        bl nrsec
        set . altDepHBoCSEnabled true
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterAdvCfg=1
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterCellProfile=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1

        set TimeSchedulingGroup=1,TimeSchedulingWindow=1 epBoosterCellProfileRef EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 epBoosterAdvCfgRef EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1
        set GNBCUCPFunction=1,NRCellCU= epBoCSTimeSchedulingGroupRef ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1

        setm GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 wakeupRequiredTime <wakeupRequiredTime|180>
        setm EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg wakeupPeriodicEsDuration <wakeupPeriodicEsDuration|5>
        setm EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg sleepEvaluateTimeWindow <sleepEvaluateTimeWindow|600>
        set EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg sleepFilterTimePercentage <sleepFilterTimePercentage|100>
        set GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1 stopTime <stopTime|23:59>

        deb nrsec
        deb cell
        wait 20
        lt all
        setm . epBoCSTimeSchedulingGroupRef ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        setm . epBoCSMode 1
        """,
    "config_NR_BoCS1.5_Booster_Carrier_Sleep_1.5": 
        # function: 配置NR BoCS1.5(Booster Carrier Sleep版本1.5) | enable BoCS1.5(NR Booster Carrier Sleep v1.5) (epBoCSMode=2)
        # 前提条件: 必须先配置NR_Xn_NEIGHBOR_CELL_TEMPLATES
        # wakeupRequiredTime: 2-600 秒, default=300
        # sleepEvaluateTimeWindow: 60-3600 秒, default=300
        # wakeupEvaluateTimeWindow: 60-3600 秒, default=300
        # stopTime: 格式 hh:mm
        """
        # DU1 configuration:
        set GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1 interfaceList 4 5 7 6 3
        crn Transport=1,SctpEndpoint=XN
        localIpAddress Transport=1,Router=Traffic,InterfaceIPv4=1,AddressIPv4=1
        portNumber 38422
        sctpProfile SctpProfile=1
        end
        crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4
        interfaceUsed 6
        sctpEndpointRef Transport=1,SctpEndpoint=XN
        end
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>
        gNBId <peerGnbId>
        pLMNId mcc=<mcc>,mnc=<mnc>
        gNBIdLength <gNBIdLength|22>
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>,TermPointToGNodeB=1 ipv4Address <peerIpAddress>
        deb TermPointToGNodeB=1
        crn NRCellCU=<localNci>,NRFreqRelation=<localFreqRelName>
        nRFrequencyRef NRNetwork=1,NRFrequency=<localNrFrequency>
        end
        crn NRCellCU=<localNci>,NRFreqRelation=<peerFreqRelName>
        nRFrequencyRef NRNetwork=1,NRFrequency=<peerNrFrequency>
        end
        crn NRCellCU=<localNci>,NRCellRelation=<cellRelationName>
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>,ExternalNRCellCU=<peerExternalNci>
        nRFreqRelationRef NRCellCU=<localNci>,NRFreqRelation=<peerFreqRelName>
        end
        deb TermPointToGNodeB
        
        lt all
        
        set NrdcControl=1,NrdcMnCellProfile=Default,NrdcMnCellProfileUeCfg=Base nrdcEnabled false
        set TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base mlcEnabled false
        set TrafficSteering=1,TrStSaCellProfile=Default,TrStSaCellProfileUeCfg=Base mlcPeriodicEnabled false
        
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterAdvCfg=1
        cr ManagedElement=1,GNBCUCPFunction=1,EnergyPerformance=1,EPBoCS=1,EPBoosterCellProfile=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        cr ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1
        
        set TimeSchedulingGroup=1,TimeSchedulingWindow=1 epBoosterCellProfileRef EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 epBoosterAdvCfgRef EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1
        
        set GNBCUCPFunction=1,NRCellCU=<nci> epBoCSTimeSchedulingGroupRef ManagedElement=1,GNBCUCPFunction=1,TimeSchedulingGroup=1
        set GNBCUCPFunction=1,NRCellCU=<nci> epBoCSMode 2
        set NRCellCU=<nci>,NRCellRelation=<cellRelationName> epLoadMonitoringEnabled true
        
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterCellProfile=1 wakeupRequiredTime <wakeupRequiredTime|300>
        set GNBCUCPFunction=1,TimeSchedulingGroup=1,TimeSchedulingWindow=1 stopTime <stopTime|23:59>
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1 sleepEvaluateTimeWindow <sleepEvaluateTimeWindow|300>
        set GNBCUCPFunction=1,EnergyPerformance=1,EpBoCS=1,EpBoosterAdvCfg=1 wakeupEvaluateTimeWindow <wakeupEvaluateTimeWindow|300>
        
        # DU2 configuration:
        set GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1 interfaceList 4 5 7 6 3
        crn Transport=1,SctpEndpoint=XN
        localIpAddress Transport=1,Router=Traffic,InterfaceIPv4=1,AddressIPv4=1
        portNumber 38422
        sctpProfile SctpProfile=1
        end
        crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4
        interfaceUsed 6
        sctpEndpointRef Transport=1,SctpEndpoint=XN
        end
        crn NRCellCU=<localNci>,NRFreqRelation=<localFreqRelName>
        nRFrequencyRef NRNetwork=1,NRFrequency=<localNrFrequency>
        end
        crn NRCellCU=<localNci>,NRFreqRelation=<peerFreqRelName>
        nRFrequencyRef NRNetwork=1,NRFrequency=<peerNrFrequency>
        end
        crn NRCellCU=<localNci>,NRCellRelation=<cellRelationName>
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>,ExternalNRCellCU=<peerExternalNci>
        nRFreqRelationRef NRCellCU=<localNci>,NRFreqRelation=<peerFreqRelName>
        end
        deb TermPointToGNodeB
        """,
        "check_BoCS_energy_saving_status": 
        # 检查BoCS energy saving(ES) 状态 | check AAS BoCS energy saving(ES) status
        """
        get NRCellCU epBoCSEnergySavingState
        """,
        "check_NR_cell_barredOrNot": 
        # 检查cell 状态是否barred| check cell barred or not
        """
        get NRCellCU cellBarredStatus
        get NRCellCU cellBarredReason
        """,
        "check_NR_cell_status":
        """
        get NRCellDU cellState|operationalState|serviceState|availabilityStatus
        """,
        "check_BoCS_pm_counter":
        # 检查BoCS 相关的PM counter| check BoCS related PM counter
        """
        pget . pmCellBoosterCarrWakeUp|pmCellBoosterCarrSleep|pmCellSleepTimeEnergySaving|pmFruDeepSleepTime|pmConsumedEnergy|pmPowerConsumption
        """,

    "Deep_Sleep_1.0/2.0/4.0_Trigger_by_MO":  
        #function: 用MO来trigger Deep Sleep 1.0/2.0/4.0，active过程 | Deep Sleep 1.0/2.0/4.0 Trigger by MO, activate feature
        """
        bl nrs
        acc FieldReplaceableUnit=AAS-1 activateDeepSleep
        deb nrs
        """
        #function: 用MO来trigger Deep Sleep 1.0/2.0/4.0，deactive过程 | Deep Sleep 1.0/2.0/4.0 Trigger by MO, deactivate feature
        """
        bl nrs
        acc FieldReplaceableUnit=AAS-1 deactivateDeepSleep
        deb nrs
        """,

    "Deep_Sleep_5.0_Trigger_by_MO":
        #function: 用MO来trigger Deep Sleep 5.0, 时间到会自动退出deep sleep 5.0 | MO trigger deep sleep 5.0, automatic exit deep sleep 5.0 after timer
        """
        bl nrs
        accn FieldReplaceableUnit=AAS-1 activateDeepSleepWithDuration 60
        deb nrs
        """,

    "Deep_Sleep_Radio_db_Set":
        #function: 查看当前的deep sleep等级 | check current deep sleep level
        """
        lh ru db list */deepSleepLevel
        """
        #function: 如需修改database所需的预设置 | pre-setting for radio database change
        """
        lh ru db prod del /id_prdType_8.1.x/deepSleepLevel
        lh ru db prod del /id_prdType_8.1.x/deepSleepProtectLevel
        lh ru db prod copy /id_prdType_8.1.x/deepSleepLevel
        lh ru db prod copy /id_prdType_8.1.x/deepSleepProtectLevel
        """
        #function: deep sleep 1.0 相关的radio database设置, 设置好后请重启radio | Deep sleep 1.0 related DB value set, please reboot Radio after setting
        """
        lh ru db resize /id_prdType_8.1.x/deepSleepLevel 1
        lh ru db write /id_prdType_8.1.x/deepSleepLevel 10 
        lh ru db resize /id_prdType_8.1.x/deepSleepProtectLevel 1
        lh ru db write /id_prdType_8.1.x/deepSleepProtectLevel 10
        lh ru db prod save
        """
        
        #function: deep sleep 2.0 相关的radio database设置, 设置好后请重启radio | Deep sleep 2.0 related DB value set, please reboot Radio after setting
        """
        lh ru db resize /id_prdType_8.1.x/deepSleepProtectLevel 2
        lh ru db write /id_prdType_8.1.x/deepSleepProtectLevel 20 10
        lh ru db resize /id_prdType_8.1.x/deepSleepLevel 2
        lh ru db write /id_prdType_8.1.x/deepSleepLevel  20 10
        lh ru db prod save
        """

        #function: deep sleep 4.0 & 5.0 相关的radio database设置, 设置好后请重启radio | Deep sleep 4.0 and 5.0 related DB value set, please reboot Radio after setting
        """
        lh ru db resize /id_prdType_8.1.x/deepSleepProtectLevel 4
        lh ru db write /id_prdType_8.1.x/deepSleepProtectLevel 50 40 20 10
        lh ru db resize /id_prdType_8.1.x/deepSleepLevel 4
        lh ru db write /id_prdType_8.1.x/deepSleepLevel  50 40 20 10
        lh ru db prod save
        """,
    

}

NR_DS_DEEP_SLEEP_TEMPLATES = {
    "check_ds_deepsleep_status": 
        # 检查AAS DS(deepsleep) 状态 | check AAS DS(deepsleep) status
        """
        get FieldReplaceableUnit=AAS-1 deepSleepStatus
        
        # deepSleepStatus enum values:
        # 0 - NOT_SUPPORTED: Deep sleep capability not supported on this hardware unit
        # 1 - DEACTIVATED: Deep sleep is deactivated
        # 2 - ACTIVATED: Deep sleep is activated
        # 3 - REQUESTED: Deep sleep requested from one node but not from other node
        # 4 - ACTIVATION_IN_PROGRESS: Activation in progress, going to sleep
        # 5 - DEACTIVATION_IN_PROGRESS: Deactivation in progress, waking up
        """,
    "check_NRCellCU_EnergySavingState": 
        # 检查NRCellCU energy saving 状态 | check NRCellCU energy saving status
        """
        get NRCellCU EnergySavingState
        
        # EnergySavingState enum values:
        # 0 - NOT_ENERGYSAVING: Cell is not in energy saving state
        # 1 - ENERGYSAVING: Cell is in energy saving state
        """,
}

NR_Activate_Feature_DRX_Retransmission_Timer_TEMPLATES = {
    "enable_NR_Service-Adaptive_DRX_license": 
        # 打开NR Service-Adaptive DRX的license, 该feature基于 NR Service-Adaptive DRX (FAJ 121 5325) | enable NR Service-Adaptive DRX license
        """
        set CXC4012548 featureState 1
        """,
    "config_NR_DRX_Retransmission_Timer_related_MOMs": 
        # 配置NR DRX Retransmission Timer相关的MOM参数| config NR DRX Retransmission Timer related MOMs
        """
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
        """,
     "check_related_counters": 
        # 检查相关的counter | check related counters
        """
        pget NRCELLDU pmDrxSleepTime$|pmDrxTotalTime$|MacHarqDl$
        """,
}

NR_Configurable_Maximum_UE_Throughput_TEMPLATES = {
    "Configure_Limitation_of_Max_DL_MAC_Throughput_by_dlDataSizeLimit(dlMaxBitrate)_related_MOMs":
        #配置limitation of max DL MAC throughput by dlDataSizeLimit(dlMaxBitrate), 限制DL MAC层的最大速率 | configure limitation of max DL MAC throughput by dlDataSizeLimit(dlMaxBitrate), to limit DL MAC Max Tput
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
        """,
    "Check_the_Configured_MOMs":
        #检查配置，确保无误 | check the configured MOMs, to make sure everything is fine
        """
        lpr UeGroupSelection=
        get UeGroupSelectionProfile=
        lpr LinkAdaptation
        get LinkAdaptationUeCfg=
        lpr UeBbProfile
        get UeBbProfileUeCfg=
        get NRCellDU= ueBbProfileRef
        """,
}

NR_PUSCH_Repetition_TypeA_TEMPLATES = {
    "enable_license_NR_Dynamic_Slot_Aggregation_for_VoNR": 
        # 打开license NR Dynamic Slot Aggregation for VoNR | enable license NR Dynamic Slot Aggregation for VoNR
        """
        set CXC4012621 featureState 1
        """,
    "setup_CUCP5qiTable_related_MO": 
        # Setup CUCP5qiTable related MO to trigger Basic voice scheduling and LA
        """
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
        """,
    "enable_Priority_Controlled_Scheduling_and_setup_PriorityDomainMapping_related_MO": 
        # enable Priority Controlled Scheduling and setup PriorityDomainMapping related MO
        """
        set CXC4012475 featureState 1
        cr GNBDUFunction=1,QosPriorityMapping=1
        cr GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1
        setm GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1 priorityDomain 16 priorityLevelsList 20
        """,
    "setup_PuschRep_related_MO": 
        # setup PuschRep related MO to be able to trigger Pusch repetition Type A
        """
        cr GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1
        set GNBCUCPFunction=1,NRCellCU= mcfbCellProfileRef GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=1
        cr GNBDUFunction=1,UeCC=1,PuschRep=1
        set GNBDUFunction=1,DU5qiTable=1,DU5qi=1 puschRepRef GNBDUFunction=1,UeCC=1,PuschRep=1
        """,
    "setup_uegroupselection_related_MO": 
        # setup uegroupselection related MO to be able to control Pusch repetition Type A config using UE group
        """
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
        """,
    "setup_PuschRepUeCfg_and_PuschRepMode": 
        # setup PuschRepUeCfg and set puschRepMode to DYNAMIC enable PUSCH repetition Type A for the VoNR UE
        """
        crn GNBDUFunction=1,UeCC=1,PuschRep=1,PuschRepUeCfg=1
        puschRepMode 1
        ueGroupList 1
        end
        """,
    "setup_Drx_Profile": 
        # setup Drx profile
        """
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
        """,
    "set_SystemConstant_if_needed": 
        # set SystemConstant PuschRepetitionSinrTrigger to a reasonable value
        """
        labsysconwrite RP1721 <RP1721 value>
        """,
     "check_related_counters": 
        # check related counters
        """
        pget . pmMacRBSymUsedPdcchTypeA
        pget . pmPuschSchedActivityDynSlotAggr
        pmx -m 2 NRCellDU=1 pmPuschSchedActivityDynSlotAggr
        pmx -m 2 NRCellDU=1 pmMacRBSymUsedPdcchTypeA$|pmMacRBSymUsedPdcchTypeAAggrLvl1$|pmMacRBSymUsedPdcchTypeAAggrLvl2$|pmMacRBSymUsedPdcchTypeAAggrLvl4$|pmMacRBSymUsedPdcchTypeAAggrLvl8$|pmMacRBSymUsedPdcchTypeAAggrLvl16$
        """,
}


NR_MIMO_Sleep_TEMPLATES = {
    "MIMO_Sleep":
        #function: 设置NR的MIMO Sleep功能 | how_to_add_mimo_sleep_mom
        """
        set CXC4012378 FeatureState 1
        set CXC4012740 FeatureState 1
        cr GNBDUFunction=1,MassiveMimoSleep=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr MassiveMimoSleep=1,MMimoSleepProfile=1
        crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 
        mMimoSleepProfileRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        end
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

NR_ECO_Mode_Sleep_TEMPLATES = {
    "ECO Mode Sleep":
        #function: 设置NR的ECO Mode Sleep功能 | NR ECO mode sleep
        """
        bl cell
        bl NRSectorCarrier
        set CXC4012740 FeatureState 1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 
        mMimoSleepProfileRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        end
        set MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 mMimoSleepProfileRef MassiveMimoSleep=1,MMimoSleepProfile=1
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1 sleepMode 1
        setm MMimoSleepTimeWindow=1 startTime 00:00 stopTime 23:59
        set NRSectorCarrier=1 mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        set NRSectorCarrier massiveMimoSleepEnabled 1
        scw RP2041:60,RP2042:60,RP2043:60"
        """,
}

NR_TX_Mute_Sleep_TEMPLATES = {
    "TX Mute Sleep":
        #function: 设置NR的TX Mute Sleep功能 | NR TX mute sleep
        """
        bl cell
        bl NRSectorCarrier
        set CXC4012378 FeatureState 1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 
        mMimoSleepProfileRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        end
        set  MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 mMimoSleepProfileRef MassiveMimoSleep=1,MMimoSleepProfile=1
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1 sleepMode 0
        setm MMimoSleepTimeWindow=1 startTime 00:00 stopTime 23:59
        set NRSectorCarrier=1 mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        set NRSectorCarrier massiveMimoSleepEnabled 1
        """,
}

NR_TX_Mute_Sleep_TEMPLATES = {
    "TX Mute Sleep":
        #function: 设置NR的TX Mute Sleep功能 | NR TX mute sleep
        """
        bl cell
        bl NRSectorCarrier
        set CXC4012378 FeatureState 1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        cr GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        crn GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 
        mMimoSleepProfileRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1
        end
        set  MassiveMimoSleep=1,MMimoSleepTimeGroup=1,MMimoSleepTimeWindow=1 mMimoSleepProfileRef MassiveMimoSleep=1,MMimoSleepProfile=1
        set GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepProfile=1 sleepMode 0
        setm MMimoSleepTimeWindow=1 startTime 00:00 stopTime 23:59
        set NRSectorCarrier=1 mMimoSleepTimeGroupRef GNBDUFunction=1,MassiveMimoSleep=1,MMimoSleepTimeGroup=1
        set NRSectorCarrier massiveMimoSleepEnabled 1
        """,
}


NR_config_CSI_RSCSIRS_32port_8x2 = {
    "config_CSI_RS(CSIRS)_32port_8x2":
        # function: configure 32port CSI-RS/CSIRS 8x2
        """
        setm NRCellDU csiRsConfig2P csiRsControl2Ports=OFF,aRestriction=
        setm NRCellDU csiRsConfig4P csiRsControl4Ports=OFF,i11Restriction=
        setm NRCellDU csiRsConfig8P csiRsControl8Ports=FOUR_ONE_N1AZ,i11Restriction=FFFF,i12Restriction=
        setm NRCellDU csiRsConfig16P csiRsControl16Ports=OFF,i11Restriction=,i12Restriction=
        setm NRCellDU csiRsConfig32P csiRsControl32Ports=EIGHT_TWO_N1AZ,i11Restriction=FFFFFFFF,i12Restriction=FF
        """,
}

NR_config_CSI_RSCSIRS_16port_8x1 = {
    "config_CSI_RS(CSIRS)_16port_8x1":
        # function: configure 16port CSI-RS/CSIRS 8x1
        """
        setm NRCellDU csiRsConfig2P csiRsControl2Ports=OFF,aRestriction=
        setm NRCellDU csiRsConfig4P csiRsControl4Ports=OFF,i11Restriction=
        setm NRCellDU csiRsConfig8P csiRsControl8Ports=FOUR_ONE_N1AZ,i11Restriction=FFFF,i12Restriction=
        setm NRCellDU csiRsConfig32P csiRsControl32Ports=OFF,i11Restriction=,i12Restriction=
        setm NRCellDU csiRsConfig16P csiRsControl16Ports=EIGHT_ONE_N1AZ,i11Restriction=FFFFFFFF,i12Restriction=
        """,
}

NR_config_CSI_RSCSIRS_8port_4x1 = {
    "config_CSI_RS(CSIRS)_8port_4x1":
        # function: configure 8port CSI-RS/CSIRS 4x1
        """
        setm NRCellDU csiRsConfig2P csiRsControl2Ports=OFF,aRestriction=
        setm NRCellDU csiRsConfig4P csiRsControl4Ports=OFF,i11Restriction=
        setm NRCellDU csiRsConfig8P csiRsControl8Ports=FOUR_ONE_N1AZ,i11Restriction=FFFF,i12Restriction=
        setm NRCellDU csiRsConfig16P csiRsControl16Ports=OFF,i11Restriction=,i12Restriction=
        setm NRCellDU csiRsConfig32P csiRsControl32Ports=OFF,i11Restriction=,i12Restriction=
        """,
}

NR_enable_AILG = {
    "enable_NR_AILG":
        # function: enable NR AILG, ailgModType: 0=QPSK, 1=16QAM, 2=64QAM, 3=256QAM
        """
        bl cell
        set NRCellDU ailgModType <ailgModType|3>
        set NRCellDU ailgDlPrbLoadLevel 100
        set NRCellDU ailgPdcchLoadLevel 100
        deb cell
        """,
}

NR_disable_AILG = {
    "disable_NR_AILG":
        # function: disable NR AILG, ailgModType: 0=QPSK, 1=16QAM, 2=64QAM, 3=256QAM
                """
        bl cell
        set NRCellDU ailgModType 3
        set NRCellDU ailgDlPrbLoadLevel 0
        set NRCellDU ailgPdcchLoadLevel 0
        deb cell
        """,
}

NR_enable_PMI_based_PDCCH_Beamforming = {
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

NR_enable_SSB_power_boost = {
    "enable_NR_SSB_power_boost":
        # function: enable NR SSB power boost, note the value should be set according to test requirement
                """
		bl cell
		set CXC4012500 featureState 1
		set . trsPowerBoosting <trsPowerBoosting value|3>
		set . ssbPowerBoost <ssbPowerBoost value|4> 
		deb cell
        """,
}

NR_enable_PRACH_format1_support_for_FDD = {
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

NR_enable_extended_range_upto_15km = {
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

NR_enable_Staic_2symbol_PDCCH_for_FDD = {
    "enable_NR_Staic_2symbol_PDCCH_for_FDD":
        # function: enable NR Static 2 symbol PDCCH for FDD
                """
		bl cell
		set . pdcchSymbConfig <STATIC_2|1>
		deb cell
        """,
}

NR_enable_Dynamic_3symbol_PDCCH_in_LB = {
    "enable_NR_Dynamic_3symbol_PDCCH_in_LB":
        # function: enable Dynamic 3 symbol NR PDCCH in LB
                """
		bl cell
		set . pdcchSymbConfig <ADAPT_MAX_3|3>
		deb cell
        """,
}

NR_enable_flexible_channel_bandwidth_PRB_blanking = {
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

NR_config_coverageShape = {
    "config_NR_coverageShape":
        # function: configure NR coverageShape, 0=PRODUCT_DEAFULT, 1=MACRO_1, 2=HIGHRISE_1, 3=HOTSPOT_1, 7=STREET_COVERAGE_1, 8=STREET_HOTSTPOT_1, 9=STREET_HOTSPOT_WIDE_1, 10=FLEXIBLE_COVERAGE_1
                """
        lt all
        bl cell
        bl nrsec
        set NRSectorCarrier=<scId|1>,CommonBeamforming=1 coverageShape <coverageShape|1>
        set NRSectorCarrier=<scId|2>,CommonBeamforming=1 coverageShape <coverageShape|1>
        deb nrsec
        deb cell
        """,
}

NR_config_digitalTilt = {
    "config_NR_digitalTilt":
        # function: configure NR digitalTilt, supportedTiltRange [20-120]
                """
        lt all
        bl cell
        bl nrsec
        set NRSectorCarrier=<scId|1>,CommonBeamforming=1 digitalTilt <digitalTilt|30>
        set NRSectorCarrier=<scId|2>,CommonBeamforming=1 digitalTilt <digitalTilt|30>
        deb nrsec
        deb cell
        """,
}

NR_config_flexible_coverageshape = {
    "config_NR_flexible_coverageshape":
        #function: NR Cell flexible cell shape or coverage shape setting
        #note: azimuthCoverageWidth and elevationCoverageWidth setting depends on what the radio supports
        """
        lt all
        bl cell
        bl nrsec
        set CXC4012756 featureState 1
        set NRSectorCarrier=<scId|1>,CommonBeamforming=<scId|1> coverageShape 10
        set NRSectorCarrier=<scId|1>,CommonBeamforming=<scId|1> digitalTilt <digitalTilt|30>
        set . azimuthCoverageWidth <radio supported azimuthCoverageWidth | 1200>
        set . elevationCoverageWidth <radio supported elevationCoverageWidth | 80>
        deb nrsec
        deb cell
        """,
}

NR_enable_reciprocity_MU_MIMO = {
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

NR_enable_reciprocity_SU_MIMO = {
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

NR_EMF = {
    "NR_EMF":
        #function: EMF
                """
        set CXC4012631 FeatureState 1
        scw RP1245:1
        crn GNBDUFunction=1,NRSectorCarrier=1,PowerBackoffDir=1
        powerBackoffDirAvgTime 360
        powerBackoffDirEnabled true
        powerBackoffDirThresh powerBackoffDirThresh1=1000,powerBackoffDirThresh2=1000,powerBackoffDirThresh3=250,powerBackoffDirThresh4=250,powerBackoffDirThresh5=250,powerBackoffDirThresh6=1000,powerBackoffDirThresh7=1000,powerBackoffDirThresh8=1000
        end
        """,
}

NR_enable_Cell_basic_EIRP_and_CBRS_setting = {
    "enable_NR_Cell_basic_EIRP_and_CBRS_setting":
        #function: NR Cell basic EIRP and CBRS setting
                """
        bl sector
        bl cell
        set CXC4012491 featureState 1
        set NRSectorCarrier= cbrsEnabled  true
        accn NRSectorCarrier= setCbrsTxExpireTime 360000
        set NRSectorCarrier= maxAllowedEirpPsd 3700
        deb sector
        deb cell
        """,
}

NR_enable_UL_CLPC = {
    "enable_UL_CLPC":
        # function: enable uplink Closed Loop Power Control
                """
        set CXC4012673 featureState 1
        cr GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=1
        set UeBbProfileUeCfg=Base powerControlUeCfgRef GNBDUFunction=1,UeCC=1,PowerControl=1,PowerControlUeCfg=1
        set PowerControlUeCfg=1 puschPowerControlModeFr1 1
        """,
}

NR_disable_UL_CLPC = {
    "disable_UL_CLPC":
        # function: disable uplink Closed Loop Power Control
                """
        set CXC4012673 featureState 0
        """,
}

NR_enable_UL_DMRS_Multiplexing = {
    "enable_UL_DMRS_Multiplexing":
        # function: enable Uplink Data DMRS Multiplexing
                """
        set CXC4012587 featureState 1
        set . puschAllowedInDmrsSym true
        """,
}

NR_enable_DL_DMRS_Multiplexing = {
    "enable_DL_DMRS_Multiplexing":
        # function: enable Downlink Data DMRS Multiplexing
                """
        set CXC4012558 featureState 1
        set CXC4012554 featureState 1
        set . pdschAllowedInDmrsSym true
        """,
}

NR_enable_PDCCH_PDSCH_FDM = {
    "enable_PDCCH_PDSCH_FDM":
        # function: enable PDCCH/PDSCH FDM for LB/MB
                """
        set CXC4012668 featureState 1
        set . pdcchReuseForPdschEnabled true
        """,
}

NR_disable_PDCCH_PDSCH_FDM = {
    "disable_PDCCH_PDSCH_FDM":
        # function: disable PDCCH/PDSCH FDM
                """
        set CXC4012668 featureState 0
        set . pdcchReuseForPdschEnabled false
        """,
}

NR_enable_UL_MU_MIMO = {
    "enable_UL_MU_MIMO":
        # function: enable uplink MU-MIMO (MidBand)
                """
        set CXC4011943 featureState 1
        set CXC4012330 featureState 1
        set . ulMaxMuMimoLayers 2
        """,
}

NR_disable_UL_MU_MIMO = {
    "disable_UL_MU_MIMO":
        # function: disable uplink MU-MIMO
                """
        set CXC4011943 featureState 0
        set CXC4012330 featureState 0
        set . ulMaxMuMimoLayers 0
        """,
}

NR_enable_DL_MU_MIMO = {
    "enable_DL_MU_MIMO":
        # function: enable downlink MU-MIMO (MidBand)
                """
        set CXC4012183 featureState 1
        set CXC4012406 featureState 1
        set . dlMaxMuMimoLayers 2
        """,
}

NR_disable_DL_MU_MIMO = {
    "disable_DL_MU_MIMO":
        # function: disable downlink MU-MIMO
                """
        set CXC4012183 featureState 0
        set CXC4012406 featureState 0
        set . dlMaxMuMimoLayers 0
        """,
}

NR_enable_NR_UL_256QAM = {
    "enable_NR_UL_256QAM":
        # function: enable NR uplink 256QAM
                """
        set CXC4012492 featureState 1
        set . ul256QamEnabled true
        """,
}

NR_disable_NR_UL_256QAM = {
    "disable_NR_UL_256QAM":
        # function: disable NR uplink 256QAM
                """
        set CXC4012492 featureState 0
        set . ul256QamEnabled false
        """,
}

NR_enable_UL_SU_MIMO = {
    "enable_UL_SU_MIMO":
        # function: enable uplink SU-MIMO
                """
        set CXC4012493 featureState 1
        """,
}

NR_disable_UL_SU_MIMO = {
    "disable_UL_SU_MIMO":
        # function: disable uplink SU-MIMO
                """
        set CXC4012493 featureState 0
        """,
}

NR_enable_DL_SU_MIMO = {
    "enable_DL_SU_MIMO":
        # function: enable downlink SU-MIMO (RP78:61)
                """
        labsysconwrite RP78 61
        """,
}

NR_disable_DL_SU_MIMO = {
    "disable_DL_SU_MIMO":
        # function: disable downlink SU-MIMO (RP78:60)
                """
        labsysconwrite RP78 60
        """,
}

NR_enable_PriorityControlledScheduling = {
    "enable_PriorityControlledScheduling":
        # function: enable Priority Controlled Scheduling
                """
        set CXC4012475 featureState 1
        """,
}

NR_disable_PriorityControlledScheduling = {
    "disable_PriorityControlledScheduling":
        # function: disable Priority Controlled Scheduling
                """
        set CXC4012475 featureState 0
        """,
}

NR_enable_Prescheduling = {
    "enable_Prescheduling":
        # function: enable Prescheduling
                """
        set CXC4012547 featureState 1
        crn GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=1
        preschedulingUeMode 1
        end
        set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=1,UeBbProfileUeCfg=1 preschedulingUeCfgRef GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=1
        set NRCellDU=1 ueBbProfileRef GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=1
        """,
}

NR_disable_Prescheduling = {
    "disable_Prescheduling":
        # function: disable Prescheduling
                """
        set CXC4012547 featureState 0
        set . preschedulingUeMode 0
        """,
}

NR_enable_NRLargeBandwidthSupportLowBand = {
    "enable_NRLargeBandwidthSupportLowBand":
        # function: enable NR Large Bandwidth Support Low Band
                """
        set CXC4012671 featureState 1
        """,
}

NR_disable_NRLargeBandwidthSupportLowBand = {
    "disable_NRLargeBandwidthSupportLowBand":
        # function: disable NR Large Bandwidth Support Low Band
                """
        set CXC4012671 featureState 0
        """,
}


NR_enable_SRS_feature = {
    "LTE_enable_aperiodic_AP_SRS_feature":
        #function: set aperiodic SRS feature
        """
        set NRCellDU=1 aperiodicSrsEnabled true
        # slot pattern depends on your configuration
        setm . tddSpecialSlotPattern 3 tddUlDlPattern 1
        """,
    "LTE_enable_periodic_P_SRS_feature":
        #function: set periodic SRS feature
        """
        # slot pattern depends on your configuration
        setm . tddSpecialSlotPattern 1 tddUlDlPattern 1
        set NRCellDU=1 srsPeriodicity 40
        set NRCellDU=1 aperiodicSrsEnabled false
        """,
    "LTE_check_SRS_KPI_and_status":
        #function: check SRS KPI and state by pm counter
        """
        # check SRS kpi
        pdiff . pmMacRBSymUsedPdschAdvSuMimoLayerDistr|pmMacRBSymUsedPdschAdvSuMimoTxRankDistr|pmRadioSrsResAvailAntSwitching|pmRadioSrsResUsedAntSwitching
        # AP KPI
        pdiff . pmMacVolDlRat|pmMacActiveSrsUe|pmMacSrsPdschAgeDistr|pmMacRbSymUsedPdschCbRatDistr
        """,
}

NR_enable_RedCap = {
    "enable_NR_RedCap_n66_30MHz":
        # function: configure NR RedCap (Reduced Capability) for n66 band with 30MHz bandwidth | NR Reduced UE Bandwidth Support
        """
        #################################################
        #n66 
        #arfcnDL 430000
        #arfcnUL 350000
        #Bandwidth 30M
        #################################################
        crn GNBDUFunction=1,NRSectorCarrier=3
        arfcnDL 430000
        arfcnUL 350000
        bSChannelBwDL 30
        bSChannelBwUL 30
        sectorEquipmentFunctionRef  NodeSupport=1,SectorEquipmentFunction=AAS-1
        scInternalId  d
        end

        crn GNBDUFunction=1,NRCellDU=Cell3_n66_30MHz
        cellLocalId 3
        nRPCI  3
        nRTAC  1
        pLMNIdList mcc=460,mnc=99   
        sNSSAIList sd=3,sst=1
        ssbSubCarrierSpacing 15
        subCarrierSpacing 15
        nRSectorCarrierRef GNBDUFunction=1,NRSectorCarrier=3
        secondaryCellOnly false
        end

        ###########################################################################BWP RedCap

        crn GNBDUFunction=1,BWP=DL
        bwpContext 0
        isInitialBwp true
        numberOfRBs 106
        startRB 0
        userLabel
        end

        crn GNBDUFunction=1,BWP=UL
        bwpContext 1
        isInitialBwp true
        numberOfRBs 106
        startRB 0
        userLabel
        end

        crn GNBDUFunction=1,BWP=3
        bwpContext 0
        isInitialBwp false
        numberOfRBs 106
        startRB 0
        userLabel
        end

        crn GNBDUFunction=1,BWP=4
        bwpContext 1
        isInitialBwp false
        numberOfRBs 106
        startRB 0
        userLabel
        end

        crn GNBDUFunction=1,BWP=5
        bwpContext 0
        isInitialBwp false
        numberOfRBs 160
        startRB 0
        userLabel
        end

        crn GNBDUFunction=1,BWP=6
        bwpContext 1
        isInitialBwp false
        numberOfRBs 160
        startRB 0
        userLabel
        end

        crn1x GNBDUFunction=1,BWPSet=1
        allBWPRegularRef GNBDUFunction=1,BWP=3 GNBDUFunction=1,BWP=4 GNBDUFunction=1,BWP=5 GNBDUFunction=1,BWP=6
        startBWPDlRef BWP=3
        startBWPUlRef BWP=4
        end

        crn1x GNBDUFunction=1,BWPSet=1,BWPSetUeCfg=1
        prefUeGroupList
        ueConfGroupList
        ueGroupList
        userLabel
        end

        crn1x GNBDUFunction=1,BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=1
        bWPDlRef BWP=3
        bWPUlRef BWP=4
        userLabel
        end

        crn1x GNBDUFunction=1,BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=2
        bWPDlRef BWP=5
        bWPUlRef BWP=6
        userLabel
        end

        commit

        set NRCellDU=Cell3_n66_30MHz  bWPSetRef  BWPSet=1
        lset NRCellDU=Cell3_n66_30MHz  bWPRef    GNBDUFunction=1,BWP=DL GNBDUFunction=1,BWP=UL
        set NRCellDU=Cell3_n66_30MHz redCap2RxEnabled true
        set NRCellDU=Cell3_n66_30MHz redCap1RxEnabled true
        set NRCellDU=Cell3_n66_30MHz  redCapUeLimit 1

        # NR Reduced UE Bandwidth Support licenses (FAJ 121 5801, FAJ 121 5800, FAJ 121 5606)
        set CXC4012801 featureState 1
        set CXC4012800 featureState 1
        set CXC4012606 featureState 1
        """,
}

NR_enable_UL_TX_Switching = {
    "enable_NR_UL_TX_Switching_basic":
        # function: enable NR Switched Uplink for Throughput Boost (requires UL CA and UL SU-MIMO)
        """
        # Prerequisites: NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        # Prerequisites: Uplink Single-User MIMO
        set CXC4012493 featureState 1
        
        # Activate UL TX Switching license on both Pcell and Scell Nodes
        set CXC4012786 featureState 1
        
        # Set MoM attributes on both Pcell and Scell Nodes
        bl NRCellDU
        set NRCellDU ulTxSwitchingEnabled true
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitchingAllowed true
        deb NRCellDU
        scw RP2694:1
        scw RC898:1
        """,
    "enable_NR_UL_TX_Switching_TDD_FDD_CA":
        # function: enable Switched Uplink with FDD and TDD Uplink MIMO (TDD PCell + FDD SCell) | Rel-17 2TX-2TX switching
        """
        # Configuration: TDD PCell Node and FDD SCell Node
        # Rel-17: FAJ 121 5846, License: CXC4012874, Switched Uplink with FDD and TDD Uplink MIMO
        # Value Package: FAJ 801 4029 (5G Advanced Performance Boost)
        # Rel-16: FAJ 121 5772 (1Tx-2Tx Uplink Tx Switching), FAJ 121 5583 (NR Uplink Carrier Aggregation)
        
        # Prerequisites: Enable NR Uplink Carrier Aggregation (FAJ 121 5583)
        set CXC4012690 featureState 1
        
        # Prerequisites: Enable Uplink Single-User MIMO (FAJ 121 5234)
        set CXC4012493 featureState 1
        
        # Enable NR Switched Uplink for Throughput Boost (FAJ 121 5772)
        set CXC4012786 featureState 1
        
        # Enable Rel-17 Switched Uplink with FDD and TDD Uplink MIMO (FAJ 121 5846)
        set CXC4012874 featureState 1
        
        # Set ulTxSwitchingEnabled=True for PCell and SCell
        bl NRCellDU
        set NRCellDU ulTxSwitchingEnabled true
        
        # Common settings for both PCell and SCell
        set NRCellDU dftSOfdmPuschEnabled false
        set NRCellDU puschAllowedInDmrsSym true
        deb NRCellDU
        
        # Only on TDD PCell Node
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitching2T2T true
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitchingAllowed true
        """,
    "activate_UL_TX_Switching_MidBand_PCell":
        # function: activate Switched Uplink with FDD and TDD Uplink MIMO in Mid-Band PCell
        """
        # Lock all NRCellDU instances
        set NRCellDU administrativeState LOCKED
        
        # Activate feature license
        set CXC4012874 featureState 1
        
        # Enable ulTxSwitchingEnabled in all Mid-Band NRCellDU instances
        set NRCellDU ulTxSwitchingEnabled true
        
        # Configure UE group settings
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitching2T2T true
        
        # Unlock all NRCellDU instances
        set NRCellDU administrativeState UNLOCKED
        """,
    "activate_UL_TX_Switching_LowBand_SCell":
        # function: activate Switched Uplink with FDD and TDD Uplink MIMO in Low-Band SCell
        """
        # Lock all NRCellDU instances
        set NRCellDU administrativeState LOCKED
        
        # Activate feature license
        set CXC4012874 featureState 1
        
        # Enable ulTxSwitchingEnabled in all Low-Band NRCellDU instances
        set NRCellDU ulTxSwitchingEnabled true
        
        # Unlock all NRCellDU instances
        set NRCellDU administrativeState UNLOCKED
        """,
    "configure_UL_TX_Switching_all_UE":
        # function: configure Switched Uplink with FDD and TDD Uplink MIMO for all UE connections
        """
        # Prerequisites: CarrierAggregation MO and CaCellProfile MO created in Mid-Band PCell
        # Prerequisites: E5 connectivity established between Mid-Band PCell and Low-Band SCell
        # Prerequisites: NRCellRelation.sCellCandidate set to ALLOWED for Low-Band neighbor cells
        # Prerequisites: NRCellDU.ulTxSwitchingEnabled set to true in both PCell and SCell
        
        # Configure base CaCellProfileUeCfg attributes
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base servingCellSelectionPolicy PRIORITIZE_UL_THP
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base maxUlCcAllowed 2
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitching2T2T true
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base effectiveBwImpactUl2Layer 200
        
        # Reference CaCellProfile in NRCellCU
        set NRCellCU caCellProfileRef CarrierAggregation=1,CaCellProfile=Default
        """,
    "configure_UL_TX_Switching_UE_groups":
        # function: configure Switched Uplink with FDD and TDD Uplink MIMO for different UE groups (VoNR vs eMBB)
        """
        # Prerequisites: User- and Service-Specific Carrier Aggregation feature activated
        # Prerequisites: CarrierAggregation MO and CaCellProfile MO created
        # Prerequisites: NRCellDU.ulTxSwitchingEnabled set to true in both PCell and SCell
        
        # Create UE group selection profiles
        crn UeGroupSelection=1,UeGroupSelectionProfile=VoNR
        selectionCriteria 5qi == 1
        end
        
        crn UeGroupSelection=1,UeGroupSelectionProfile=eMBB
        selectionCriteria 5qi >= 6
        end
        
        # Create CaCellProfile and CaCellProfileUeCfg instances
        crn CarrierAggregation=1,CaCellProfile=Custom
        end
        
        # Configure VoNR UE group (disable 2TX-2TX switching)
        crn CarrierAggregation=1,CaCellProfile=Custom,CaCellProfileUeCfg=VoNR
        servingCellSelectionPolicy PRIORITIZE_DL_THP
        maxUlCcAllowed 1
        ulTxSwitchingAllowed false
        ulTxSwitching2T2T false
        ueGroupList VoNR
        end
        
        # Configure eMBB UE group (enable 2TX-2TX switching)
        crn CarrierAggregation=1,CaCellProfile=Custom,CaCellProfileUeCfg=eMBB
        servingCellSelectionPolicy PRIORITIZE_UL_THP
        maxUlCcAllowed 2
        ulTxSwitchingAllowed true
        ulTxSwitching2T2T true
        effectiveBwImpactUl2Layer 200
        ueGroupList eMBB
        end
        
        # Reference CaCellProfile in NRCellCU
        set NRCellCU caCellProfileRef CarrierAggregation=1,CaCellProfile=Custom
        """,
    "deactivate_UL_TX_Switching":
        # function: deactivate Switched Uplink with FDD and TDD Uplink MIMO
        """
        # Lock all NRCellDU instances
        set NRCellDU administrativeState LOCKED
        
        # Disable ulTxSwitching2T2T for all UE configurations in Mid-Band PCells
        set CarrierAggregation=1,CaCellProfile=Default,CaCellProfileUeCfg=Base ulTxSwitching2T2T false
        
        # Deactivate feature license
        set CXC4012874 featureState 0
        
        # Unlock all NRCellDU instances
        set NRCellDU administrativeState UNLOCKED
        """,
}

NR_Lean_Carrier_TEMPLATES = {
    "test_NR_Lean_Carrier":
        # function: test NR Lean Carrier (SP296H) with same DL/UL arfcn but different PCI on 2 cells
        # Test steps: 1) Configure neighbor cells 2) Test without RP22 3) Test with RP22=15
        """
        # Step 1: Configure same DL/UL arfcn but different PCI on 2Cells and configure 2Cells to be neighbor cell to each other
        
        # Step 2: Don't configure RP22 (default ELC is enabled) on 2Cells, UE attach to Cell1, no UE is attached on Cell2, load DL/UL traffic
        # Check Point: UE can reach peak, check MTD counter on neighbor cell, noOfSlotsRsMuted is not pegged up
        
        # Step 3: Don't configure RP22 (default ELC is enabled) on 2Cells, UE1 attach to Cell1 and UE2 attach to Cell2, load DL/UL traffic on UE1
        # Check Point: UE can not reach peak, UE SINR is lower than step2 and has bler, check MTD counter on neighbor cell, noOfSlotsRsMuted is pegged up
        
        # Step 4: Configure RP22=15 on Cell2, and then block/deblock cell, UE attach to Cell1, no UE is attached on Cell2, load DL/UL traffic
        labsysconwrite RP22 15
        bl cell
        deb cell
        # Check Point: UE can not reach peak, UE SINR is lower than step2 and has bler, check MTD counter on neighbor cell, noOfSlotsRsMuted is pegged up
        """,
    "check_NR_Lean_Carrier_MTD_counters":
        # function: check NR Lean Carrier MTD counters for noOfSlotsRsMuted
        """
        mtd @N_R4_1 debug -ta draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getTdrStats() -dest RTS_WAIT | grep -E noOfSlotsRsMuted
        mtd @N_R4_1 debug -ta draCtrlNrMdbfCeIfC -fun DRACTRLNRMDBFCE_XBMPARALLELTOR_getTdrStatsCell(1) -dest RTS_WAIT | grep -E noOfSlotsRsMuted
        """,
}


