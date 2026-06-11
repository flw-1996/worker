
NR_MCFB_EPS_FALLBACK_5QI_DELTA_TEMPLATES = {
    "config_NR_Mcfb_EPS_Fallback_5QI_Delta": 
        # function: NR Mcfb/EPS Fallback/5QI增量配置 | NR Mcfb/EPS Fallback/5QI incremental delta configuration
        """
        #DoNotEditThisLine: UndoCommandFile 10.163.225.49 21.0t MSRBS_NODE_MODEL_22.Q1_541.28036.130_7ccd_TESTMOM stopfile=/tmp/16471
        
        gs+
        
        crn GNBCUCPFunction=1,Mcfb=1
        mcfbCellProfileEnabled true
        voiceEpsFbPossible true
        end
        
        crn GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default
        epsFbAtSessionSetup 0
        ueConfGroupType 0
        end
        
        crn GNBCUCPFunction=1,Mcfb=1,McfbCellProfile=Default,McfbCellProfileUeCfg=Base
        epsFallbackOperation 2
        epsFallbackOperationEm 1
        epsFbTargetSearchTimer 500
        prefUeGroupList 
        rejectVoiceIncHoAtEpsFb false
        rsrpCellCandidate hysteresis=10,threshold=-140,timeToTrigger=40
        rsrpCriticalCoverage hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
        rsrqCellCandidate hysteresis=10,threshold=-195,timeToTrigger=40
        rsrqCriticalCoverage hysteresis=10,threshold=-435,timeToTrigger=160,timeToTriggerA1=-1
        triggerQuantity 0
        ueConfGroupList 
        ueGroupList 
        userLabel 
        end
        
        crn GNBCUCPFunction=1,Mcpc=1,McpcPCellProfile=1,McpcPCellProfileUeCfg=Base
        lowHighFreqPrioClassification 7
        mcpcQuantityList 0
        prefUeGroupList 
        rsrpCandidateA5 hysteresis=10,threshold1=-90,threshold2=-120,timeToTrigger=640
        rsrpCandidateB2 hysteresis=10,threshold1=-156,threshold2EUtra=-140,timeToTrigger=640
        rsrpCritical hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
        rsrpCriticalEnabled false
        rsrpSearchTimeRestriction -1
        rsrpSearchZone hysteresis=10,threshold=-156,timeToTrigger=160,timeToTriggerA1=-1
        ueConfGroupList 
        ueGroupList 
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1
        default5qiTable true
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=1
        aqmMode 2
        drbDlRef 
        drbUlRef 
        dscp 46
        logicalChannelGroupId 1
        packetDelayBudget 80
        packetDelayBudgetOffset 50
        priorityLevel 20
        profile5qi 1
        rlcSNLength 12
        schedulingProfileRef 
        tReassemblyDl 35
        tReassemblyUl 35
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=2
        aqmMode 2
        drbDlRef 
        drbUlRef 
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 40
        profile5qi 2
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=3
        aqmMode 2
        drbDlRef 
        drbUlRef 
        dscp 34
        logicalChannelGroupId 5
        packetDelayBudget 30
        packetDelayBudgetOffset 0
        priorityLevel 30
        profile5qi 3
        rlcSNLength 12
        schedulingProfileRef 
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=4
        aqmMode 2
        drbDlRef 
        drbUlRef 
        dscp 38
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 50
        profile5qi 4
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=5
        aqmMode 0
        drbDlRef 
        drbUlRef 
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 10
        profile5qi 5
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=6
        aqmMode 1
        drbDlRef 
        drbUlRef 
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 80
        profile5qi 6
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 20
        tReassemblyUl 20
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=7
        aqmMode 1
        drbDlRef 
        drbUlRef 
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 80
        profile5qi 7
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 20
        tReassemblyUl 20
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=8
        aqmMode 1
        drbDlRef 
        drbUlRef 
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 80
        profile5qi 8
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 20
        tReassemblyUl 20
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=9
        aqmMode 1
        drbDlRef 
        drbUlRef 
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 90
        profile5qi 9
        rlcSNLength 18
        schedulingProfileRef 
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,LogicalChannelGroup=1
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1
        default5qiTable true
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=1
        aqmMode 2
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 46
        estimatedE2ERTT 0
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        profile5qi 1
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=2
        aqmMode 2
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 36
        estimatedE2ERTT 0
        packetDelayBudget 130
        packetDelayBudgetOffset 0
        profile5qi 2
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=3
        aqmMode 2
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 34
        estimatedE2ERTT 0
        packetDelayBudget 30
        packetDelayBudgetOffset 0
        profile5qi 3
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=4
        aqmMode 2
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 38
        estimatedE2ERTT 0
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 4
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5
        aqmMode 0
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 40
        estimatedE2ERTT 0
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        profile5qi 5
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=6
        aqmMode 1
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 26
        estimatedE2ERTT 50
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 6
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=7
        aqmMode 1
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 10
        estimatedE2ERTT 50
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        profile5qi 7
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=8
        aqmMode 1
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 12
        estimatedE2ERTT 50
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 8
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=9
        aqmMode 1
        counterActiveMode false
        dcDlPdcpAggrPrioCg 3
        dcDlPdcpAggrTimeDiffCg 2
        dcDlPdcpAggrTimeDiffProhibit 200
        dcDlPdcpAggrTimeDiffThresh 150
        dscp 14
        estimatedE2ERTT 50
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 9
        tOooUlDelivery 150
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1
        default5qiTable true
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=1
        nrdcSnTerminationRef 
        pdcpSnSize 12
        profile5qi 1
        rlcMode 1
        tPdcpDiscard 150
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=2
        nrdcSnTerminationRef 
        pdcpSnSize 12
        profile5qi 2
        rlcMode 1
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=3
        nrdcSnTerminationRef 
        pdcpSnSize 12
        profile5qi 3
        rlcMode 1
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=4
        nrdcSnTerminationRef 
        pdcpSnSize 12
        profile5qi 4
        rlcMode 1
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5
        nrdcSnTerminationRef 
        pdcpSnSize 12
        profile5qi 5
        rlcMode 0
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=6
        nrdcSnTerminationRef 
        pdcpSnSize 18
        profile5qi 6
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 200
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=7
        nrdcSnTerminationRef 
        pdcpSnSize 18
        profile5qi 7
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=8
        nrdcSnTerminationRef 
        pdcpSnSize 18
        profile5qi 8
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=9
        nrdcSnTerminationRef 
        pdcpSnSize 18
        profile5qi 9
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=1
        priorityDomain 15
        priorityLevelsList 10
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=2
        priorityDomain 16
        priorityLevelsList 20
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=3
        priorityDomain 45
        priorityLevelsList 40
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=4
        priorityDomain 46
        priorityLevelsList 60
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=5
        priorityDomain 47
        priorityLevelsList 70
        end
        
        crn GNBDUFunction=1,QosPriorityMapping=1,PriorityDomainMapping=6
        priorityDomain 48
        priorityLevelsList 80,90
        end
        gs-
        """,
}
