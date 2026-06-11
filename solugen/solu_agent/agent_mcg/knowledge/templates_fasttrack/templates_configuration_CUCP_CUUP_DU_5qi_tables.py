
CUCP_CUUP_DU_5QI_TABLES_TEMPLATES = {
    "config_CUCP_CUUP_DU_5qi_tables": 
        # function: 配置CUCP/CUUP/DU三层5QI表和QoS配置 | Configure CUCP/CUUP/DU 5QI tables and QoS profiles
        # profile5qi: 5QI配置标识(5QI profile ID), dscp: 差分服务代码点(DSCP), priorityLevel: 优先级(priority level)
        """
        l+
        gs+
        
        crn GNBDUFunction=1,DU5qiTable=1
        default5qiTable true
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=1
        aqmMode 2
        dscp 46
        logicalChannelGroupId 1
        packetDelayBudget 80
        packetDelayBudgetOffset 50
        priorityLevel 20
        profile5qi 1
        rlcSNLength 12
        tReassemblyDl 35
        tReassemblyUl 35
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=2
        aqmMode 2
        dscp 36
        logicalChannelGroupId 5
        packetDelayBudget 130
        packetDelayBudgetOffset 0
        priorityLevel 40
        profile5qi 2
        rlcSNLength 12
        tReassemblyDl 35
        tReassemblyUl 35
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=3
        aqmMode 2
        dscp 34
        logicalChannelGroupId 5
        packetDelayBudget 30
        packetDelayBudgetOffset 0
        priorityLevel 30
        profile5qi 3
        rlcSNLength 12
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=4
        aqmMode 2
        dscp 38
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 50
        profile5qi 4
        rlcSNLength 12
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=5
        aqmMode 0
        dscp 40
        logicalChannelGroupId 3
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        priorityLevel 10
        profile5qi 5
        rlcSNLength 18
        tReassemblyDl 25
        tReassemblyUl 25
        userLabel 
        end
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=auto5qi6
        aqmMode 1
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
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=auto5qi7
        aqmMode 1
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
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=auto5qi8
        aqmMode 1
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
        
        crn GNBDUFunction=1,DU5qiTable=1,DU5qi=auto5qi9
        aqmMode 1
        dscp 12
        logicalChannelGroupId 5
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        priorityLevel 90
        profile5qi 9
        rlcSNLength 18
        schedulingProfileRef
        tReassemblyDl 20
        tReassemblyUl 20
        userLabel
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1
        default5qiTable true
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=1
        aqmMode 2
        counterActiveMode false
        dscp 46
        estimatedE2ERTT 0
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        profile5qi 1
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=2
        aqmMode 2
        counterActiveMode false
        dscp 36
        estimatedE2ERTT 0
        packetDelayBudget 130
        packetDelayBudgetOffset 0
        profile5qi 2
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=3
        aqmMode 2
        counterActiveMode false
        dscp 34
        estimatedE2ERTT 0
        packetDelayBudget 30
        packetDelayBudgetOffset 0
        profile5qi 3
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=4
        aqmMode 2
        counterActiveMode false
        dscp 38
        estimatedE2ERTT 0
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 4
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=5
        aqmMode 0
        counterActiveMode false
        dscp 40
        estimatedE2ERTT 0
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        profile5qi 5
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=6
        aqmMode 1
        counterActiveMode false
        dscp 26
        estimatedE2ERTT 50
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 6
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=7
        aqmMode 1
        counterActiveMode false
        dscp 10
        estimatedE2ERTT 50
        packetDelayBudget 80
        packetDelayBudgetOffset 0
        profile5qi 7
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=8
        aqmMode 1
        counterActiveMode false
        dscp 12
        estimatedE2ERTT 50
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 8
        userLabel 
        end
        
        crn GNBCUUPFunction=1,CUUP5qiTable=1,CUUP5qi=9
        aqmMode 1
        counterActiveMode false
        dscp 14
        estimatedE2ERTT 50
        packetDelayBudget 280
        packetDelayBudgetOffset 0
        profile5qi 9
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1
        default5qiTable true
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=1
        pdcpSnSize 12
        profile5qi 1
        rlcMode 1
        tPdcpDiscard 150
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=2
        pdcpSnSize 12
        profile5qi 2
        rlcMode 1
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=3
        pdcpSnSize 12
        profile5qi 3
        rlcMode 1
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=4
        pdcpSnSize 12
        profile5qi 4
        rlcMode 1
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=5
        pdcpSnSize 12
        profile5qi 5
        rlcMode 0
        tPdcpDiscard 200
        tReorderingDl 200
        tReorderingUl 20
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=auto5qi6
        pdcpSnSize 18
        profile5qi 6
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 200
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=auto5qi7
        pdcpSnSize 18
        profile5qi 7
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 200
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=auto5qi8
        pdcpSnSize 18
        profile5qi 8
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 200
        userLabel 
        end
        
        crn GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=auto5qi9
        pdcpSnSize 18
        profile5qi 9
        rlcMode 0
        tPdcpDiscard 1500
        tReorderingDl 200
        tReorderingUl 200
        userLabel 
        end
        
        
        
        set GNBDUFunction=1,DU5qiTable=1,DU5qi=auto5qi9 priorityLevel 90
        
        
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
        l-
        """,
}
