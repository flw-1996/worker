NR_NODE_POST_CONFIG_TEMPLATES = {
    "config_NR_Node_POST_Config":
        # function: 节点228 POST配置脚本(CV备份/参数设置) | Node 228 POST configuration script (CV backup/parameter settings)
        # userLabel: 用户标签(user label), featureState: 特性状态(feature state), nRTAC: NR跟踪区编码(NR tracking area code)
        # ipv4Address: IPv4地址(IPv4 address), mcc: 移动国家码(mobile country code), mnc: 移动网络码(mobile network code)
        # ipAddress: IP地址(IP address), administrativeState: 管理状态(0=LOCKED,1=UNLOCKED)(admin state(0=LOCKED,1=UNLOCKED))
        """
        
        
        
        
        confb+
        gs+
        
        lt all
        
        cvms 228cv2001_before_POST
        cvms 228cv2002_temp
        
        
        set NetconfSsh  port  2022
        set ManagedElement=  userLabel  sekiitrbs00228
        set BrmBackupHousekeeping   maxStoredManualBackups  30
        set GtpuSupervisionProfile=  gtpuEchoEnabled  true
        
        
        ### the 2 lines below can be removed when we are sure the default values are already (2,1)  (EEA2 EEA1) (NEA2 NEA1)
        set ENodeBFunction=1,SecurityHandling=1 cipheringAlgoPrio 2,1
        set GNBCUCPFunction=1,SecurityHandling=1 cipheringAlgoPrio 2,1
        
        
        
        ### RIB TM   
        set FeatureState=CXC4012388 featureState 1
        
        ###  RAN Slicing Framework
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012379  featureState 1
        
        # activate  L1bpInterfaceTestLicense
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012270   featureState  1
        
        
        
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011559   featureState  1
        set  SystemFunctions=1,Lm=1,FeatureState=CXC4011476  featureState  1
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011922  featureState 1
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011666  featureState  1
        
        ###TM9Rank4OctAntDlPerfPkg         CXC4012198    FAJ1214793     TM9 8x4 Octal Antenna Downlink Performance Package. Restricted. R1 GA: N/A (LTETDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012198  featureState  1
        
        ###ResourceOptimizedUlScheduling   CXC4012261    FAJ1214888    Resource-Optimized Uplink Scheduling (LTEFDD/TDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012261  featureState  1
        
        ###DualLayerDownlinkMultiUserMIMO  CXC4012571    FAJ1215370   Dual-Layer Downlink Multi-User MIMO (LTETDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012571  featureState  1
        
        ### EnhancedPdcchLa                 CXC4011482    Enhanced PDCCH Link Adaptation (LTEFDD/TDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011482  featureState  1
        
        
        ###UlDynamicResourceAllocation     CXC4012036    FAJ1214619    Dynamic Uplink Resource Allocation (LTEFDD/TDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012036  featureState  1
        
        
        ###EnhancedPdcchLa                 CXC4011482    FAJ1213051    Enhanced PDCCH Link Adaptation (LTEFDD/TDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011482  featureState  1
        
        
        ###DlComp                          CXC4011913    FAJ1214223     Downlink Coordinated Multi-Point (LTEFDD/TDD)
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011913  featureState  1
        
        
        bl NRCell
        bl EUtranCell
        bl sector
        
        bl NRCell
        bl EUtranCell
        bl sector
        
        
        ### CN30
        set1x NRCellDU= nRTAC 38144
        commit
        
        set NRCellDU= secondaryCellOnly false
        
        ###set 256QAM
        set NRCellDU= ailgModType 3
        
        ### some lines below are not needed any more since noOfRxAntennas & noOfTxAntennas have been included in netconf xml file.
        gs
        lt all
        setm NRCellDU=nr1$ rachPreambleFormat 0 cellRange 15000 nrLteCoexistence true
        ###setm   SectorCarrier=1$  noOfRxAntennas 2 noOfTxAntennas 2
        ###setm nrSectorCarrier=NR801$ noOfRxAntennas 2 noOfTxAntennas 2
        ###setm NRSectorCarrier=NR801$   arfcnDL 373960 arfcnUL 354960   bSChannelBwDL  20 bSChannelBwUL  20
        ###setm EUtranCellFDD=1$  dlChannelBandwidth 5000  ulChannelBandwidth 5000
        gs+
        
        
        #need to ask XFT or SP driver: which TDD pattern shall we focus ? then change the TDD pattern settings for both NR and LTE accordlingly
        ### normally all NRcells in one node should use the same TDD pattern.
        set1x NRCellDU=  tddUlDlPattern 2
        commit
        
        set1x NRCellDU=  tddSpecialSlotPattern 2
        commit
        
        set1x NRCellDU=  tddUlDlPattern 2
        commit
        
        set1x NRCellDU=  tddSpecialSlotPattern 2
        commit
        
        
        ### nrLteCoexistence  false ? or true ?
        set NRCellDU=nr1$   nrLteCoexistence  true
        
        
        ###  !!!!! to get NSA traffic HO back, must set endcMeasTime=-1 
        set UeMeasControl  endcMeasTime  -1    
        
        set ENodeBFunction  timeAndPhaseSynchAlignment true
        set ENodeBFunction  timeAndPhaseSynchCritical  false
        
        
        
        ### set CarrierAggregationFunction=1 endcCaPolicy 0 to be able set up NSA traffic at bands B41-n41.
        # 20211019
        set CarrierAggregationFunction=1 endcCaPolicy 0
        
        
        
        
        deb sector
        deb NRCell
        deb EUtranCell
        
        
        deb sector
        deb NRCell
        deb EUtranCell
        
        
        
        
        wait 20
        lt all
        
        bl NRCell
        bl EUtranCell
        bl sector
        
        #### normally the 5 lines below are not needed since TermPointToMmes are created automatically
        #cr ENodeBFunction=1,TermPointToMme=MME_010088242006
        #set TermPointToMme=MME_010088242006  ipAddress1 10.88.242.6
        
        #cr ENodeBFunction=1,TermPointToMme=MME_010088242014
        #set TermPointToMme=MME_010088242014  ipAddress1 10.88.242.14
        #deb TermPointToMme=MME
        
        
        
        ### SA core CN30:
        cr GNBCUCPFunction=1,TermPointToAmf=1
        
        set GNBCUCPFunction=1,TermPointToAmf=  ipv4Address1    10.93.174.197
        set GNBCUCPFunction=1,TermPointToAmf=  ipv4Address2    10.93.174.229
        
        
        bl GNBCUCPFunction=1,TermPointToAmf=1
        deb GNBCUCPFunction=1,TermPointToAmf=1
        
        
        wait 5
        lt all
        
        
        #############################################################
         
        ### set false if uctool is not working well.  set true if uctool is working well.
        ###set EUtranCellFDD=  cellSimulated   true  
        set EUtranCell  cellSimulated   false 
        
        
        ### EUtranCellFDD=1$ is on real radio Radio2238
        set EUtranCellFDD=  cellSimulated   false
        
        #please use set. do not use setm. setm command does not work at gs+.
        set EUtranCellFDD=    noOfPucchCqiUsers 880
        set EUtranCellFDD=    noOfPucchSrUsers 640
        
        
        ### the setting below helps viavi set up as many as possible UEs in the real cell, cell1.
        ### please use set. do not use setm. setm command does not work at gs+.
        set EUtranCellFDD=1$  noOfPucchCqiUsers 2000
        set EUtranCellFDD=1$  noOfPucchSrUsers 1600
        
        
        ### scw 4631:1 to protect gutrancellrelations
        labsysconwrite 4631 1
        lt all
        
        ####################################################
        
        
        
        deb sector
        deb NRCell
        deb EUtranCell
        
        
        wait 20
        
        
        ### in moshell scripts, it is always safer and better to do lt all again after creating or changing MO. 
        lt all
        
        
        pcr MacVolDlSCell . pmMacVolDlSCell
        
        
        ### the systemconstants below are used to relax UE capablity to ease viavi traffic setup.   this is not the best way.  the best way is to create better UE Capabilty String and include it in viavi MTS script.
        ###scw  RP270:0,RP827:0,RP1016:1
        
        labsysconwrite RP270 0
        labsysconwrite RP827 0
        labsysconwrite RP1016 1
        
        
        
        # activate SP4760-2 (UE Capability Check for NR SA with Non-compliant UEs Handling)
        #scw RP827:1
        
        
        # due to viavi limit.   DU cold restart is needed after setting RP750.
        ## labsysconwrite RP750 1
        labsysconwrite  RP750 1
        
        
        ### SC 4631:1 protects gutrancellrelations from being deleted.
        labsysconwrite 4631:1
        
        
        lt all
        
        
        
        
        ### cold restart BB to ensure both LTEcell and NRcells get enabled, and NRNetwork=1 is automatically created.
        acc Equipment=1,FieldReplaceableUnit=1$ restartunit
        1
        0
        ccccc
        
        
        wait 30
        
        lt all
        
        ### XN:
        cr GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=120230
        120230
        mcc=262,mnc=80
        22
        
        lt all
        
        ###  ExternalGNBCUCPFunction is probably created automatically. so the lines below shall be updated/corrected.
        cr GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=120230,TermPointToGNodeB=120230
        set GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=120230,TermPointToGNodeB=120230 ipv4Address 10.209.3.14
        deb GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=120230,TermPointToGNodeB=120230
        
        
        
        
        ### create X2 link to gNB 170909
        cr ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909
        mcc=262,mnc=80,mncLength=2
        170909
        d
        
        cr ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909,TermPointToGNB=170909
        ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909,TermPointToGNB=170909 ipAddress 10.209.163.72
        deb ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909,TermPointToGNB=170909
        
        
        
        
        
        lt all
        cvms 228cv1060_without_NRcellrelations
        cvms 228cv1061_temp
        
        
        wait 720
        
        
        lt all
        ###NRcellrelation
        
        ###cr GNBCUCPFunction=1,NRCellCU=2798568225,NRFreqRelation=517230-30
        ###GNBCUCPFunction=1,NRNetwork=1,NRFrequency=517230-30
        
        cr GNBCUCPFunction=1,NRCellCU=2789016150,NRFreqRelation=505230-30
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=505230-30
        
        
        cr GNBCUCPFunction=1,NRCellCU=2789016150,NRCellRelation=node228nr2_node230nrc3
        GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=120230,ExternalNRCellCU=auto1969848323
        GNBCUCPFunction=1,NRCellCU=2789016150,NRFreqRelation=505230-30
        
        
        wait 60
        set GNBCUCPFunction ribTmAutoMax 20
        
        
        lt all
        
        
        lset ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=120230,TermPointToGNB=NRsekiitdus00230$ administrativeState 1
        
        wait 360
        
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=230B77D
        gUtranSyncSignalFrequencyRef ENodeBFunction=1,GUtraNetwork=1,GUtranSyncSignalFrequency=651334-30
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=230B77D,GUtranCellRelation=26280-0000000000120230-1
        neighborCellRef ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=120230,ExternalGUtranCell=26280-0000000000120230-1
        end
        
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=air6419B42
        gUtranSyncSignalFrequencyRef ENodeBFunction=1,GUtraNetwork=1,GUtranSyncSignalFrequency=627360-30
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=air6419B42,GUtranCellRelation=26280-0000000000120230-2
        neighborCellRef ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=120230,ExternalGUtranCell=26280-0000000000120230-2
        end
        
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=air6449B41K
        gUtranSyncSignalFrequencyRef ENodeBFunction=1,GUtraNetwork=1,GUtranSyncSignalFrequency=505230-30
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=air6449B41K,GUtranCellRelation=26280-0000000000120230-3
        neighborCellRef ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=120230,ExternalGUtranCell=26280-0000000000120230-3
        end
        
        
        
        
        
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=909_988
        gUtranSyncSignalFrequencyRef ENodeBFunction=1,GUtraNetwork=1,GUtranSyncSignalFrequency=659424-30
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=909_988,GUtranCellRelation=26280-0000000000170909-988
        neighborCellRef ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-988
        end
        
        
        
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=air6419B42,GUtranCellRelation=26280-0000000000170909-900
        neighborCellRef ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-900
        end
        
        
        st cell
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=909_801
        gUtranSyncSignalFrequencyRef ENodeBFunction=1,GUtraNetwork=1,GUtranSyncSignalFrequency=507870-30
        end
        
        crn ENodeBFunction=1,EUtranCellFDD=1,GUtranFreqRelation=909_801,GUtranCellRelation=26280-0000000000170909-801
        neighborCellRef ENodeBFunction=1,GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-801
        end
        
        
        
        SEKIITRBS00228> hget ExternalGUtranCell=26280-0000000000170909  ref
        
        230121-01:51:05+0100 10.209.15.12 22.0y MSRBS_NODE_MODEL_23.Q1_598.28122.116_f38e_TESTMOM stopfile=/tmp/5376
        ..
        =================================================================================================================
        MO                                                                                         gUtranSyncSignalFrequencyRef                      
        =================================================================================================================
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-612 GUtraNetwork=1,GUtranSyncSignalFrequency=373250-15
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-701 GUtraNetwork=1,GUtranSyncSignalFrequency=502590-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-801 GUtraNetwork=1,GUtranSyncSignalFrequency=507870-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-900 GUtraNetwork=1,GUtranSyncSignalFrequency=627360-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-901 GUtraNetwork=1,GUtranSyncSignalFrequency=520110-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-915 GUtraNetwork=1,GUtranSyncSignalFrequency=637440-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-916 GUtraNetwork=1,GUtranSyncSignalFrequency=637440-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-917 GUtraNetwork=1,GUtranSyncSignalFrequency=637440-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-929 GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-988 GUtraNetwork=1,GUtranSyncSignalFrequency=659424-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-994 GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-995 GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-996 GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-997 GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        =================================================================================================================
        
        
        
        pr 
        
        
        
        
        SEKIITRBS00909> get  externalgutrancell ref
        230121-01:34:13+0100 10.209.15.13 22.0y MSRBS_NODE_MODEL_23.Q1_586.28048.113_8720_LN_TESTMOM stopfile=/tmp/12609
        =================================================================================================================
        MO                                                      Attribute         Value
        =================================================================================================================
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-612 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=373250-15
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-701 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=502590-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-801 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=507870-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-900 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=627360-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-901 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=520110-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-915 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=637440-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-916 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=637440-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-917 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=637440-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-929 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-988 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=659424-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-994 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-995 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-996 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        GUtraNetwork=1,ExternalGNodeBFunction=170909,ExternalGUtranCell=26280-0000000000170909-997 gUtranSyncSignalFrequencyRef GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        =================================================================================================================
        Total: 14 MOs
        SEKIITRBS00909> 
        
        
        
        
        
        
        
        
        lt all
        
        confb-
        gs-
        
        
        
        
        #################  all lines above have been checked OK.
        #################   need to change/update the lines below.
        
        
        # Function added by erapwen 201112 to create GutranFreqRelation for Sim cell
        # Script to create GutranFreqRelations 
        gs+
        confb+
        lt all
        func GutranFreqRelations
        for $targetCell = 102 to 118
        
        
        #For AIR6449
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=5
        GUtraNetwork=1,GUtranSyncSignalFrequency=517230-30
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=5,GUtranCellRelation=26280-0000000000120400-603
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-603
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=5,GUtranCellRelation=26280-0000000000120400-604
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-604
        
        
        #For AIR3239 and G4 radio air6419B42
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=6
        GUtraNetwork=1,GUtranSyncSignalFrequency=634080-30
        
         
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=6,GUtranCellRelation=26280-0000000000120400-602
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-602
        
        
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=6,GUtranCellRelation=26280-0000000000120400-601
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-601
        
        
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=6,GUtranCellRelation=26280-0000000000120400-605
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-605
        
        
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=6,GUtranCellRelation=26280-0000000000120400-606
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-606
        
        
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=6,GUtranCellRelation=26280-0000000000120400-607
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-607
        
        
        # for AIR6488
        
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=NR609
        GUtraNetwork=1,GUtranSyncSignalFrequency=628704-30
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=NR609,GUtranCellRelation=26280-0000000000120400-609
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-609
        
        
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=NR692
        GUtraNetwork=1,GUtranSyncSignalFrequency=632064-30
        cr ENodeBFunction=1,EUtranCellFDD=$targetCell,GUtranFreqRelation=NR692,GUtranCellRelation=26280-0000000000120400-692
        GUtraNetwork=1,ExternalGNodeBFunction=120400,ExternalGUtranCell=26280-0000000000120400-692
        
        
        done       
        endfunc
        GutranFreqRelations
        
        cvms 811cv4007_Ready
        cvms 811cv4008_temp
        
        
        acc Equipment=1,FieldReplaceableUnit=1$ restartunit
        1
        0
        ccccc
        
        wait 30
        lt all
        
        confb-
        gs-
        
        
        #####################  all lines below must be deleted.
        
        
        
        
        """,
}
