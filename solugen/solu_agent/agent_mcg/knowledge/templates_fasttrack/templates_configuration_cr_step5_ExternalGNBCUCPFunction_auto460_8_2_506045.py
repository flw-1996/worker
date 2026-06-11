
CR_STEP5_EXTERNALGNBCUCPFUNCTION_AUTO460_8_2_506045_TEMPLATES = {
    "config_cr_step5_ExternalGNBCUCPFunction_auto460_8_2_506045": 
        # function: 创建外部gNB CUCP功能(gNB 506045, PLMN 460-08) | Create ExternalGNBCUCPFunction for gNB 506045 (PLMN 460-08)
        # gNBId: gNB标识(gNB ID), pLMNId: PLMN标识(PLMN ID), nRTAC: NR跟踪区编码(NR TAC)
        """
        #DoNotEditThisLine: UndoCommandFile 10.170.32.173 21.0y MSRBS_NODE_MODEL_22.Q2_554.28044.130_4e84_TESTMOM stopfile=/tmp/33081
        
        gs+
        
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=auto460_8_2_506045
        amfRegionInfoList amfRegionId=200,mcc=460,mnc=01;amfRegionId=200,mcc=460,mnc=06;amfRegionId=200,mcc=460,mnc=08;amfRegionId=48,mcc=460,mnc=01;amfRegionId=48,mcc=460,mnc=06;amfRegionId=48,mcc=460,mnc=08
        gNBId 506045
        gNBIdLength 22
        isRemoveAllowed true
        pLMNId mcc=460,mnc=08
        end
        
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=auto460_8_2_506045,ExternalNRCellCU=auto8291041281
        cellLocalId 1
        nRFrequencyRef NRNetwork=1,NRFrequency=513000-30-20-0-1
        nRPCI 299
        nRTAC 23
        plmnIdList mcc=460,mnc=08
        sNSSAIList sd=1,sst=1
        end
        
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=auto460_8_2_506045,ExternalNRCellCU=auto8291041281,ExternalBroadcastPLMNInfo=1
        nRTAC 23
        pLMNIdList mcc=460,mnc=08
        end
        
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=auto460_8_2_506045,ExternalNRCellCU=auto8291041282
        cellLocalId 2
        nRFrequencyRef NRNetwork=1,NRFrequency=528960-30-20-0-1
        nRPCI 300
        nRTAC 23
        plmnIdList mcc=460,mnc=08
        sNSSAIList sd=1,sst=1
        end
        
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=auto460_8_2_506045,ExternalNRCellCU=auto8291041282,ExternalBroadcastPLMNInfo=1
        nRTAC 23
        pLMNIdList mcc=460,mnc=08
        end
        
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=auto460_8_2_506045,TermPointToGNodeB=auto1
        administrativeState 1
        ipsecEpAddress 
        ipv4Address 10.164.183.184
        ipv6Address ::
        portNumber 38422
        upIpAddress 
        end
        gs-
        """,
}
