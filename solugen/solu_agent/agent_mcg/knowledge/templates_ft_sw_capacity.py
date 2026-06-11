#有MOM配置增删改的情况叫 configuration
FT_FastTrack_SW_CAPACITY_TEMPLATES = {
    "set_CAPS_parameters": 
        # function: set CAPS required parameters/MOs,配置Fast Track 软件大容量 CAPS 需要得MO或者属性
        """
        set NRCellDU drxProfileRef GNBDUFunction=1,UeCC=1,DrxProfile=Default
        Set GNBDUFunction=1,UeCC=1,DrxProfile=Default,DrxProfileUeCfg=Base drxEnabled false
        lset NRCellDU ueSpecificDrxMode 1
        lset GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base$ linkAdaptationUeMode 3
        lset GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base,UlLinkAdaptation=1$ ulMaxMcsIndex 23
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    dlMaxRetxThreshold 16
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    ulMaxRetxThreshold 32
        lset GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1$ dlMaxRetxThreshold 32
        lset GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1$ ulMaxRetxThreshold 32
        set . tPollRetransmitDl 500
        set . tPollRetransmitUl 500
        set . t300     1000
        set . tInactivityTimer 20
        set . rachPreambleTransMax 3
        lset NRCellDU prachConfigIndex 159
        lset NRCellDU rachPreambleDetThrFraction 20
        Set nrcelldu totalNoOfRaPreambles 52
        set . integrityProtectionActive false
        set . cipheringAlgoPrio 0
        set PreschedulingUeCfg=Base preschedulingUeMode 0
        set 5qi9 rlcMode 1
        """,
    "activate_FT_SW_capacity_features": 
        # function: activate FT software capacity related features, 配置Fast Track 软件大容量 CAPS 需要得特性
        """
        lset Lm=1,FeatureState=CXC4012475$ featureState 1
        lset Lm=1,FeatureState=CXC4012510$ featureState 1
        lset Lm=1,FeatureState=CXC4012637$ featureState 1
        """,
    "parameters_alignment_with_CP7": 
        # function: other parameters aligned with CP7, 配置Fast Track CP7 软件大容量 CAPS 需要得特性
        """
        lset GNBCUCPFunction=1$ nrNeedForGapsSupported false
        lset GNBCUCPFunction=1$ tCellStateSupervision 30
        lset GNBCUCPFunction=1,SecurityHandling=1$ featCtrlIntegProtUserPlane 1
        lset GNBCUCPFunction=1,SecurityHandling=1$ personalDataProtectionEnabled false
        lset GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1$ interfaceList 4,5,3
        lset NRCellDU endcUlCgSwitchRef 
        lset NRCellDU nrdcUlCgSwitchRef 
        lset NRCellDU pZeroNomPucch -110
        lset NRCellDU pairwiseSrsCorrelationThresh 850,900
        lset NRCellDU pdschStartPrbStrategy 0
        lset NRCellDU ssbFrequency 513870
        set . cellRange 500
        lset NRSectorCarrier ulGainScalingEnabled true
        lset PowerSaving=1$ bbPowerSavingsEnabled true
        lset CUCP5qiTable=1,CUCP5qi=1$ tPdcpDiscard 250
        lset CUCP5qiTable=1,CUCP5qi=1$ tReorderingDl 200
        lset CUCP5qiTable=1,CUCP5qi=1$ tReorderingUl 20
        lset CUCP5qiTable=1,CUCP5qi=5$ tPdcpDiscard 200
        """,
    "set_ft_cp7_caps_system_constants": 
        # function: set SC(system constants), 配置Fast Track 软件大容量 CAPS 需要得SC
        """
        labsysconwrite RP100 39000
        labsysconwrite RP1050 82837505
        labsysconwrite RP1052 10000
        labsysconwrite RP111 16
        labsysconwrite RP112 1
        labsysconwrite RP1367 100
        labsysconwrite RP1407 570540157
        labsysconwrite RP1410 85
        labsysconwrite RP145 80
        labsysconwrite RP15 3700
        labsysconwrite RP151 2
        labsysconwrite RP1532 3700
        labsysconwrite RP1595 6
        labsysconwrite RP16 11
        labsysconwrite RP1834 48
        labsysconwrite RP190 2
        labsysconwrite RP1909 60
        labsysconwrite RP2481 0
        labsysconwrite RP25 109
        labsysconwrite RP2523 1
        labsysconwrite RP2621 48
        labsysconwrite RP27 400
        labsysconwrite RP2731 0
        labsysconwrite RP290 1
        labsysconwrite RP291 18
        labsysconwrite RP292 20
        labsysconwrite RP335 25
        labsysconwrite RP336 12
        labsysconwrite RP354 0
        labsysconwrite RP36 17
        labsysconwrite RP37 25
        labsysconwrite RP40 12
        labsysconwrite RP45 13000
        labsysconwrite RP46 1
        labsysconwrite RP50 4
        labsysconwrite RP6 50
        labsysconwrite RP634 10000000
        labsysconwrite RP7 90
        labsysconwrite RP74 8211
        labsysconwrite RP750 1
        labsysconwrite RP828 12
        labsysconwrite RP829 10
        labsysconwrite RP86 0
        labsysconwrite RP898 2
        labsysconwrite RP906 7200
        labsysconwrite RP907 7200
        labsysconwrite RP909 1635434527
        labsysconwrite RP915 182
        labsysconwrite RP929 7740
        labsysconwrite RP930 7740
        labsysconwrite RP999 8692
        """,
    "disable_traces": 
        # function: shut down/disable/remove all traces and monitors, 删除/关闭Fast Track trace和trace monitor
        """
        lttng destroy rcs
        lttng destroy rcs_2
        lttng destroy startuplog
        mtd kill -all
        lh mp mtd kill -all
        monuk-
        te default *
        """,
}

FT_SW_CAPACITY_VONR_TEMPLATES = {
    "set_VONR_parameters": 
        # function: set VONR required parameters/features,配置FastTrack(FT)VONR需要得特性和MO属性
        """
        set FeatureState=CXC4012592 featureState 1
        set . tPollRetransmitDl 500
        set . tPollRetransmitUl 500
        set . drxEnable         false
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    dlMaxRetxThreshold 16
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 8
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    ulMaxRetxThreshold 32
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 8
        set . t300     1000
        set . rachPreambleTransMax 3
        set . preambleTransMax 3
        set . cellRange 500
        set Transport=1,VlanPort=Traffic isTagged false
        set . integrityProtectionActive false
        set . cipheringAlgoPrio 0
        set . imsEmSupportEnabled true
        
        set GNBDUFunction=1,UeCC=1,Prescheduling=1,PreschedulingUeCfg=Base preschedulingUeMode 1 (BASIC)
        lset CUCP5qiTable=1,CUCP5qi=1$ pdcpSnSize 12
        lset CUCP5qiTable=1,CUCP5qi=1$ tPdcpDiscard 150
        lset CUCP5qiTable=1,CUCP5qi=1$ tReorderingUl 20
        lset GNBCUCPFunction=1$ nrNeedForGapsSupported true
        lset GNBCUCPFunction=1$ tCellStateSupervision 300
        lset GNBCUCPFunction=1,SecurityHandling=1$ featCtrlIntegProtUserPlane 0
        lset GNBCUCPFunction=1,UeCC=1,InactivityProfile=Default,InactivityProfileUeCfg=Base$ tInactivityTimer 7200
        lset GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base$ linkAdaptationUeMode 0
        lset GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=Base,UlLinkAdaptation=1$ ulMaxMcsIndex 27
        lset NRCellDU dl256QamEnabled false
        lset NRCellDU imsEmSupportEnabled true
        """,
    "parameters_alignment_ft_cp7_vonr": 
        # function: other parameters aligned with CP7,配置FastTrack(FT) CP7 VONR需要得特性和MO属性
        """
        lset NRCellDU pZeroNomPucch -114
        lset NRCellDU pZeroUePuschOffset256Qam 4
        lset NRCellDU prachConfigIndex 
        lset NRCellDU puschStartPrbStrategy 0
        lset NRCellDU rachPreambleDetThrFraction 10
        lset NRCellDU ueSpecificDrxMode 0
        lset NRCellDU ul256QamEnabled false
        lset QosPriorityMapping=1,PriorityDomainMapping=1$ priorityDomain 15
        lset QosPriorityMapping=1,PriorityDomainMapping=2$ priorityDomain 16
        lset QosPriorityMapping=1,PriorityDomainMapping=3$ priorityDomain 45
        lset Lm=1,FeatureState=CXC4012475$ featureState 0
        lset Lm=1,FeatureState=CXC4012493$ featureState 0
        lset Lm=1,FeatureState=CXC4012510$ featureState 0
        lset Lm=1,FeatureState=CXC4012637$ featureState 0
        set CXC4012538 featureState 1
        """,
    "set_ft_cp7_vonr_system_constants": 
        # function: set (SC)system constants,配置FastTrack(FT) CP7 VONR需要得SC
        """
        labsysconwrite RP100 24000
        labsysconwrite RP1020 1537
        labsysconwrite RP1050 1
        labsysconwrite RP111 13
        labsysconwrite RP112 1
        labsysconwrite RP1367 160
        labsysconwrite RP145 64
        labsysconwrite RP146 6
        labsysconwrite RP148 0
        labsysconwrite RP15 1620
        labsysconwrite RP1532 1620
        labsysconwrite RP16 11
        labsysconwrite RP190 2
        labsysconwrite RP2481 0
        labsysconwrite RP25 109
        labsysconwrite RP2523 1
        labsysconwrite RP27 384
        labsysconwrite RP2731 0
        labsysconwrite RP290 1
        labsysconwrite RP291 13
        labsysconwrite RP292 8
        labsysconwrite RP2970 0
        labsysconwrite RP336 8
        labsysconwrite RP354 0
        labsysconwrite RP36 8
        labsysconwrite RP37 32
        labsysconwrite RP40 15
        labsysconwrite RP418 2
        labsysconwrite RP45 3700
        labsysconwrite RP6 50
        labsysconwrite RP61 1600
        labsysconwrite RP634 10000000
        labsysconwrite RP7 80
        labsysconwrite RP750 1
        labsysconwrite RP78 60
        labsysconwrite RP829 1200
        labsysconwrite RP872 1040639
        labsysconwrite RP909 16392
        labsysconwrite RP915 267529216
        labsysconwrite RP929 1036
        labsysconwrite RP930 3109
        labsysconwrite RP954 1000
        labsysconwrite RP955 1000
        """,
}
FT_FastTrack_SW_CAPACITY_MOCN_TEMPLATES = {
    "create_additional_PLMN": 
        # function: FastTrack(FT) create addditional PLMN, 配置FastTrack(FT) MOCN
        """
        crn GNBDUFunction=1,NRCellDU=1,AdditionalPLMNInfo=1
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=240,mnc=81
        end
        crn GNBDUFunction=1,NRCellDU=1,AdditionalPLMNInfo=2
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=460,mnc=09
        end
        
        crn GNBDUFunction=1,NRCellDU=2,AdditionalPLMNInfo=1
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=240,mnc=81
        end
        crn GNBDUFunction=1,NRCellDU=2,AdditionalPLMNInfo=2
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=460,mnc=09
        end
        
        crn GNBDUFunction=1,NRCellDU=3,AdditionalPLMNInfo=1
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=240,mnc=81
        end
        crn GNBDUFunction=1,NRCellDU=3,AdditionalPLMNInfo=2
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=460,mnc=09
        end
        
        crn GNBDUFunction=1,NRCellDU=4,AdditionalPLMNInfo=1
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=240,mnc=81
        end
        crn GNBDUFunction=1,NRCellDU=4,AdditionalPLMNInfo=2
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=460,mnc=09
        end
        
        crn GNBDUFunction=1,NRCellDU=5,AdditionalPLMNInfo=1
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=240,mnc=81
        end
        crn GNBDUFunction=1,NRCellDU=5,AdditionalPLMNInfo=2
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=460,mnc=09
        end
        
        crn GNBDUFunction=1,NRCellDU=6,AdditionalPLMNInfo=1
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=240,mnc=81
        end
        crn GNBDUFunction=1,NRCellDU=6,AdditionalPLMNInfo=2
        cellReservedForOperator 1
        nRTAC 3
        pLMNIdList mcc=460,mnc=09
        end
        """,

    "activate_feature": 
        # function: FastTrack(FT) actiavte MOCN feature license,配置FastTrack(FT) MOCN 特性
        """
        set CXC4012479 featureState 1
        """,
    "create_AMF": 
        # function: create AMF,配置FastTrack(FT) AMF
        """
        cr GNBCUCPFunction=1,TermPointToAmf=viaviCN1
        cr GNBCUCPFunction=1,TermPointToAmf=viaviCN2
        cr GNBCUCPFunction=1,TermPointToAmf=viaviCN3
        bl amf
        set GNBCUCPFunction=1,TermPointToAmf=viaviCN1 ipv4Address1 1.1.100.1
        set GNBCUCPFunction=1,TermPointToAmf=viaviCN2 ipv4Address1 1.1.100.12
        set GNBCUCPFunction=1,TermPointToAmf=viaviCN3 ipv4Address1 1.1.100.6
        set TermPointToAmf=viaviCN1  operatorPLMNId mcc=460,mnc=08
        set TermPointToAmf=viaviCN2  operatorPLMNId mcc=460,mnc=09
        set TermPointToAmf=viaviCN3  operatorPLMNId mcc=240,mnc=81
        set . defaultAmf  true
        deb amf
        """,
    "set_sNSSAIList": 
        # function: set sNSSAIList to null, clear sNSSAIList
        """
        set1 GNBCUUPFunction=1 sNSSAIList
        set1 GNBDUFunction=1,NRCellDU sNSSAIList
        """,
    "set_GNBCUUPFunction": 
        # function: set GNBCUUPFunction with all AMFs' PLMN
        """
        set1 GNBCUUPFunction pLMNIdList mcc=460,mnc=08;mcc=460,mnc=09;mcc=240,mnc=81
        """,
}
FT_FastTrack_SW_CAPACITY_Longrun_TEMPLATES = {
    "set_CP7_Longran_SC": 
        # function: FastTrack(FT) CP7 set SystemConstants for CP7 TTM long run(stability),配置FastTrack(FT) CP7 长跑/长保需要得SC
        """
        labsysconwrite PP233 1
        labsysconwrite RC778 1
        labsysconwrite RP1050 184321
        labsysconwrite RP1052 10000
        labsysconwrite RP111 7
        labsysconwrite RP112 1
        labsysconwrite RP1367 80
        labsysconwrite RP145 80
        labsysconwrite RP146 4
        labsysconwrite RP15 1000
        labsysconwrite RP1532 1000
        labsysconwrite RP16 11
        labsysconwrite RP1616 9
        labsysconwrite RP2523 1
        labsysconwrite RP27 400
        labsysconwrite RP290 1
        labsysconwrite RP291 40
        labsysconwrite RP292 40
        labsysconwrite RP354 0
        labsysconwrite RP36 11
        labsysconwrite RP37 12
        labsysconwrite RP45 8000
        labsysconwrite RP5 100
        labsysconwrite RP6 80
        labsysconwrite RP634 10000000
        labsysconwrite RP7 80
        labsysconwrite RP750 1
        labsysconwrite RP78 60
        labsysconwrite RP828 12
        labsysconwrite RP829 800
        labsysconwrite RP909 143654920
        labsysconwrite RP915 109194240
        labsysconwrite RP929 1055
        labsysconwrite RP930 1047
        labsysconwrite RP97 9
        labsysconwrite RP999 70
        """,
    "add_CP8_Longran_SC": 
        # function: FastTrack(FT) add SystemConstants for CP8 TTM long run, FastTrack(FT) CP8 长跑/长保基于CP7得SC需要再添加得SC
        """
        labsysconwrite RP2731 0    
        labsysconwrite PR998 0
        labsysconwrite RP2970 0
        labsysconwrite RP2255 0
        labsysconwrite RP2481 0
        """,
    "set_CP8_Longran_Mom": 
        # function: FastTrack(FT) set Mom for TTM long run, FastTrack(FT) CP8 长跑/长保需要配置得MO
        """
        set1 GNBCUUPFunction=1 sNSSAIList
        set1 GNBDUFunction=1,NRCellDU sNSSAIList
        set . tPollRetransmitDl 500
        set . tPollRetransmitUl 500
        set . drxEnabled         false
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    dlMaxRetxThreshold 16
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 8
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    ulMaxRetxThreshold 32
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 8
        set . t300     1000
        set . rachPreambleTransMax 3
        set . preambleTransMax 3
        set . cipheringAlgoPrio 0
        """,
}
FT_FastTrack_SW_CAPACITY_SETTI_TEMPLATES = {
    "set_CP8_SETTI_SC": 
        # function: FastTrack(FT) CP8 set SystemConstants for SETTI(se per tti),FastTrack(FT) CP8 SETTI需要配置得SC
        """
        labsysconwrite RP100 24000
        labsysconwrite RP1532 1620
        labsysconwrite RP40 15
        labsysconwrite RP634 10000000

        labsysconwrite RP1020 1537
        labsysconwrite RP1050 1
        labsysconwrite RP111 13
        labsysconwrite RP112 1
        labsysconwrite RP1367 160
        labsysconwrite RP145 64
        labsysconwrite RP146 6
        labsysconwrite RP148 0
        labsysconwrite RP15 1620
        labsysconwrite RP16 11
        labsysconwrite RP190 2
        labsysconwrite RP2481 0
        labsysconwrite RP25 109
        labsysconwrite RP2523 1
        labsysconwrite RP27 384
        labsysconwrite RP2731 0
        labsysconwrite RP290 1
        labsysconwrite RP291 13
        labsysconwrite RP292 8
        labsysconwrite RP2970 0
        labsysconwrite RP336 8
        labsysconwrite RP354 0
        labsysconwrite RP36 8
        labsysconwrite RP37 32
        labsysconwrite RP418 2
        labsysconwrite RP45 3700
        labsysconwrite RP6 50
        labsysconwrite RP61 1600
        labsysconwrite RP7 80
        labsysconwrite RP750 1
        labsysconwrite RP78 60
        labsysconwrite RP829 1200
        labsysconwrite RP872 1040639
        labsysconwrite RP909 16392
        labsysconwrite RP915 267529216
        labsysconwrite RP929 1036
        labsysconwrite RP930 3109
        labsysconwrite RP954 1000
        labsysconwrite RP955 100
        """,
    "set_CP8_SETTI_Mom": 
        # function: FastTrack(FT) CP8 set Mom for SETTI(se per tti),FastTrack(FT) CP8 SETTI需要配置得MO属性
        """
        set1 GNBCUUPFunction=1 sNSSAIList
        set1 GNBDUFunction=1,NRCellDU sNSSAIList
        set . tPollRetransmitDl 500
        set . tPollRetransmitUl 500
        set . drxEnable         false
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    dlMaxRetxThreshold 16
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 8
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    ulMaxRetxThreshold 32
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 8
        set . t300     1000
        set . rachPreambleTransMax 3
        set . preambleTransMax 3
        set . cellRange 500
        set Transport=1,VlanPort=Traffic isTagged false
        set . integrityProtectionActive false
        set . cipheringAlgoPrio 0
        set . imsEmSupportEnabled true
        set CXC4012538 featureState 1
        set Lm=1,FeatureState=CXC4012493$ featureState 0
        set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=1 tPdcpDiscard 250
        set NRCellDU dl256QamEnabled false
        set NRCellDU pZeroNomPucch -114
        set NRCellDU ul256QamEnabled false
        """,
}
FT_FastTrack_SW_CAPACITY_TTM_TYPICAL_TRAFFIC_MODEL_TEMPLATES = {
    "set_CP7_TTM_SC": 
        # function: FastTrack(FT) CP7 set SystemConstants for TTM(Typical Traffic Model),FastTrack CP7典型业务配置SC
        """
        labsysconwrite PP233 1
        labsysconwrite RC778 1
        labsysconwrite RP111 8 
        labsysconwrite RP112 1 
        labsysconwrite RP145 64 
        labsysconwrite RP15 800 
        labsysconwrite RP1532 800 
        labsysconwrite RP16 11 
        labsysconwrite RP1616 1 
        labsysconwrite RP24 5505024 
        labsysconwrite RP25 8 
        labsysconwrite RP2523 1 
        labsysconwrite RP27 400 
        labsysconwrite RP290 1 
        labsysconwrite RP291 24 
        labsysconwrite RP292 24 
        labsysconwrite RP335 12 
        labsysconwrite RP336 12 
        labsysconwrite RP354 0 
        labsysconwrite RP36 3 
        labsysconwrite RP37 13
        labsysconwrite RP418 2 
        labsysconwrite RP45 1600 
        labsysconwrite RP518 1 
        labsysconwrite RP522 1 
        labsysconwrite RP53 10 
        labsysconwrite RP6 40 
        labsysconwrite RP634 10000000 
        labsysconwrite RP7 80 
        labsysconwrite RP74 8211 
        labsysconwrite RP750 1 
        labsysconwrite RP78 61 
        labsysconwrite RP828 12 
        labsysconwrite RP829 120 
        labsysconwrite RP909 681066504 
        labsysconwrite RP915 2093304599 
        labsysconwrite RP929 9284 
        labsysconwrite RP930 9276 
        labsysconwrite RP97 1 
        labsysconwrite RP999 100
        labsysconwrite RP1050 996933697
        labsysconwrite RP1016 20
        labsysconwrite RP1014 10
        labsysconwrite RP1017 2
        labsysconwrite RP1015 4
        labsysconwrite RP1052 10000
        """,
    "add_CP8_TTM_SC": 
        # function: FastTrack(FT) add SystemConstants for CP8 TTM ,FastTrack CP8典型业务基于CP7得SC配置再添加得SC
        """
        labsysconwrite RP2731 0    
        labsysconwrite PR998 0
        labsysconwrite RP2970 0
        labsysconwrite RP2255 0
        labsysconwrite RP2481 0
        """,
    "set_CP8_TTM_Mom": 
        # function: FastTrack(FT) set Mom for CP8 TTM,FastTrack CP7典型业务配置MO属性
        """
        set . maxPf3Resources 4
        set PowerSaving=1 bbPowerSavingsEnabled true
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012637 featureState 1
        
        crn ManagedElement=1,GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1
        linkAdaptationUeMode 3
        dlMcsTable 1
        end
        
        set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1,DlLinkAdaptation=1 dlMaxMcsIndex 21
        set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base linkAdaptationUeCfgRef ManagedElement=1,GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1
        set . pZeroNomPuschGrant -86
        set . pZeroNomPucch -92
        set CUCP5qiTable=1,CUCP5qi=1 tPdcpDiscard 250
        """,
}