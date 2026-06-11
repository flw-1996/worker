
NR_INTRA_DU_NEIGHBOR_CELL_TEMPLATES = {
    # Intra-DU neighbor cell configuration, 同gNB/同DU/同站内得5G NR邻区配置
        "get_gNBId_cellLocalId":
        """
        get GNBDUFunction=  gNBId
        get NRCellDU=<cellId|1>  cellLocalId
        """,
        "get_cell1_arfcnValueNRDl_smtcScs":
        # nCI calculation: binary(gnbId) + binary(cellLocalId) padded to 34 bits total (20-bit gNBId + 14-bit cellLocalId)
        """
        get NRCellCU=<nCI|8230223873> arfcnValueNRDl
        get NRCellCU=<nCI|8230223873> smtcScs
        """,
        "get_cell2_arfcnValueNRDl_smtcScs":
        """
        get NRCellCU=<nCI|8230223874> arfcnValueNRDl
        get NRCellCU=<nCI|8230223874> smtcScs
        """,
        "config_NR_neighbor_cell": 
        # function: configure NR cells neighbor cell mutually  within one DU
        """
        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>,NRFreqRelation=cell1-cell2                     
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=<cell2arfcnValueNRDl-cell2smtcScs|425070-15>
        end                                                                                     

        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>,NRFreqRelation=cell2-cell1
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=<cell1arfcnValueNRDl-cell1smtcScs|396030-15>
        end                                                                                     
        
        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>,NRCellRelation=Cell1-Cell2                    
        nRCellRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>
        nRFreqRelationRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>,NRFreqRelation=cell1-cell2
        end
            
        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>,NRCellRelation=Cell2-Cell1 
        nRCellRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>
        nRFreqRelationRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>,NRFreqRelation=Cell2-Cell1
        end
        """,
}

NR_CA_TEMPLATES = {
    "config_NR_CA": 
        # function: configure NR CA carrier aggregation 载波聚合, requires config_NR_neighbor_cell first
        # sCellCandidate: 0=NOT_ALLOWED, 1=ALLOWED(DL+UL), 2=AUTO, 3=ONLY_ALLOWED_FOR_DL
        # coverageIndicator: 0=NONE, 1=COVERS, 2=OVERLAP, 3=CONTAINED_IN
        """
        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>,NRFreqRelation=cell1-cell2                     
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=<cell2arfcnValueNRDl-cell2smtcScs|425070-15>
        end                                                                                     

        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>,NRFreqRelation=cell2-cell1
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=<cell1arfcnValueNRDl-cell1smtcScs|396030-15>
        end                                                                                     
        
        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>,NRCellRelation=Cell1-Cell2                    
        nRCellRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>
        nRFreqRelationRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>,NRFreqRelation=cell1-cell2
        end
            
        crn GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>,NRCellRelation=Cell2-Cell1 
        nRCellRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223873>
        nRFreqRelationRef GNBCUCPFunction=1,NRCellCU=<nCI|8230223874>,NRFreqRelation=Cell2-Cell1
        end
        
        lset NRCellRelation coverageindicator 2
        lset NRCellRelation scellcandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        """,
    "check_NR_CA_config": 
        """
        get NRCellRelation coverageIndicator|sCellCandidate
        get NRCellDU additionalPucchForCaEnabled
        """,
    "check_NR_CA_enable_or_not": 
        # function: check NR CA unlock or not
        """
        get NRCellRelation caStatusActive
        """,
    "check_NR_CA_detail": 
        # function: check NR CA details after CA enabled
        """
        /rpc/nrat/ext_cell relations
        """,
}

LTE_INTRA_DU_NEIGHBOR_CELL_TEMPLATES = {
        "config_LTE_neighbor_cell": 
        # function: Intra-DU(intra-eNB)configure LTE intra cells neighbor cell, 同站/同DU/DU内/同eNB配置LTE Cell 邻区关系
        """
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<cell1earfcndl|8390>
        arfcnValueEUtranDl <cell1earfcndl|8390>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<cell2earfcndl|8590>
        arfcnValueEUtranDl <cell2earfcndl|8590>
        end

        crn ENodeBFunction=1,EUtranCellFDD=<cell1Id|1>,EUtranFreqRelation=Cell1-Cell1
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<cell1earfcndl|8390>
        cellReselectionPriority <cellReselectionPriority|7>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<cell1Id|1>,EUtranFreqRelation=Cell1-Cell2
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<cell2earfcndl|8590>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn ENodeBFunction=1,EUtranCellFDD=<cell2Id|2>,EUtranFreqRelation=Cell2-Cell1
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<cell1earfcndl|8390>
        cellReselectionPriority <cellReselectionPriority|7>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<cell2Id|2>,EUtranFreqRelation=Cell2-Cell2
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<cell2earfcndl|8590>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn ENodeBFunction=1,EUtranCellFDD=<cell1Id|1>,EUtranFreqRelation=Cell1-Cell2,eutrancellrelation=Cell1-Cell2
        neighborCellRef ENodeBFunction=1,EUtranCellFDD=<cell2Id|2>
        end

        crn ENodeBFunction=1,EUtranCellFDD=<cell2Id|2>,EUtranFreqRelation=Cell2-Cell1,eutrancellrelation=Cell2-Cell1
        neighborCellRef ENodeBFunction=1,EUtranCellFDD=<cell1Id|1>
        end
        """,
}


LTE_INTER_DU_NEIGHBOR_CELL_TEMPLATES = {
    "config_2DU_X2_neighbor_cell": 
        # function: configure X2 interface and EUtranCellRelation between two DUs | 两个DU之间/站间/eNB之间配置X2接口和邻区
        # peerEnbName: ExternalENodeBFunction name, peerEnbId: neighbor eNB ID
        # localCellId: local cell ID, peerCellId: neighbor cell ID
        # localEarfcn/peerEarfcn: local and peer earfcn values
        """
        # DU1 configuration:
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>
        eNodeBPlmnId mcc=<mcc|460>,mnc=<mnc|99>,mncLength=<mncLength|2>
        eNBId <peerEnbId>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,TermPointToENB=<termPointId>
        ipAddress <peerIpAddress|10.166.190.65>
        end
        deb ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,TermPointToENB=<termPointId>
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<localEarfcn>
        arfcnValueEUtranDl <localEarfcn>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        arfcnValueEUtranDl <peerEarfcn>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,ExternalEUtranCellFDD=<peerCellName>
        localCellId <peerCellId>
        physicalLayerCellIdGroup <peerPhysicalLayerCellIdGroup>
        physicalLayerSubCellId <peerPhysicalLayerSubCellId>
        tac <peerTac>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<localFreqRelName>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<localEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<peerFreqRelName>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<peerFreqRelName>,EUtranCellRelation=<cellRelationName>
        neighborCellRef ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,ExternalEUtranCellFDD=<peerCellName>
        end
        
        # DU2 configuration:
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>
        eNodeBPlmnId mcc=<mcc|460>,mnc=<mnc|99>,mncLength=<mncLength|2>
        eNBId <peerEnbId>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,TermPointToENB=<termPointId>
        ipAddress <peerIpAddress|10.166.162.61>
        end
        deb ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,TermPointToENB=<termPointId>
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<localEarfcn>
        arfcnValueEUtranDl <localEarfcn>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        arfcnValueEUtranDl <peerEarfcn>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,ExternalEUtranCellFDD=<peerCellName>
        localCellId <peerCellId>
        physicalLayerCellIdGroup <peerPhysicalLayerCellIdGroup>
        physicalLayerSubCellId <peerPhysicalLayerSubCellId>
        tac <peerTac>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<localFreqRelName>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<localEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<peerFreqRelName>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<peerFreqRelName>,EUtranCellRelation=<cellRelationName>
        neighborCellRef ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,ExternalEUtranCellFDD=<peerCellName>
        end
        """,
    "check_2DU_X2_neighbor_cell": 
        """
        st TermPointToENB
        get . remoteCellState
        get . interEnbSwCompatibilityState
        """
}

LTE_CA_TEMPLATES = {
    "config_LTE_CA": 
        # function: configure LTE CA carrier aggregation 载波聚合, requires config_LTE_neighbor_cell first
        # sCellCandidate: 0=NOT_ALLOWED, 1=ALLOWED(DL+UL), 2=AUTO, 3=ONLY_ALLOWED_FOR_DL
        # coverageIndicator: 0=NONE, 1=COVERS, 2=OVERLAP, 3=CONTAINED_IN
        """
        set . sCellCandidate 1
        set . sCellSelectionMode 2
        set . coverageIndicator 1
        """,
    "check_LTE_CA_config": 
        """
        get . sCellCandidate|coverageIndicator|sCellSelectionMode
        """,
    "check_LTE_CA_status": 
        # function: check LTE CA status
        """
        get . sCellCaConfigurationAvail
        ue print -ue -allcell -ca
        """,
}

LTE_INTER_DU_ERAN_TEMPLATES = {
    "config_2DU_Elastic_RAN_port":
        # function: 为两个DU配置弹性RAN,DU之间/gNB之间配置eRAN(elastic RAN) | configure Elastic RAN for two DUs
        # tnPortName: TnPort名称, ethernetPortName: 以太网端口名称
        # vlanPortName: VLAN端口名称, vlanId: VLAN ID
        # admOperatingMode: 9=10G_FULL_DUPLEX, autoNegEnable: false为手动模式
        """
        # DU1 configuration:
        cr ManagedElement=1,Equipment=1,FieldReplaceableUnit=<fruId|BPU-1>,TnPort=<tnPortName>
        
        crn ManagedElement=1,Transport=1,EthernetPort=<ethernetPortName>
        autoNegEnable false
        admOperatingMode <admOperatingMode|9>
        encapsulation ManagedElement=1,Equipment=1,FieldReplaceableUnit=<fruId|BPU-1>,TnPort=<tnPortName>
        userLabel <ethernetPortLabel>
        end
        deb ManagedElement=1,Transport=1,EthernetPort=<ethernetPortName>
        
        crn ManagedElement=1,Transport=1,VlanPort=<vlanPortName>
        vlanId <vlanId|101>
        userLabel <vlanPortLabel>
        encapsulation ManagedElement=1,Transport=1,EthernetPort=<ethernetPortName>
        end
        
        set ENodeBFunction=1 eranVlanPortRef ManagedElement=1,Transport=1,VlanPort=<vlanPortName>
        set ENodeBFunction=1 timeAndPhaseSynchCritical true 
        
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>
        eNodeBPlmnId mcc=<mcc|460>,mnc=<mnc|99>,mncLength=<mncLength|2>
        eNBId <peerEnbId>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,TermPointToENB=<termPointId>
        ipAddress <peerIpAddress|10.166.190.65>
        end
        deb ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,TermPointToENB=<termPointId>
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<localEarfcn>
        arfcnValueEUtranDl <localEarfcn>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        arfcnValueEUtranDl <peerEarfcn>
        end
        crn ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,ExternalEUtranCellFDD=<peerCellName>
        localCellId <peerCellId>
        physicalLayerCellIdGroup <peerPhysicalLayerCellIdGroup>
        physicalLayerSubCellId <peerPhysicalLayerSubCellId>
        tac <peerTac>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<localFreqRelName>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<localEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<peerFreqRelName>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<peerEarfcn>
        end
        crn ENodeBFunction=1,EUtranCellFDD=<localCellId>,EUtranFreqRelation=<peerFreqRelName>,EUtranCellRelation=<cellRelationName>
        neighborCellRef ENodeBFunction=1,EUtraNetwork=1,ExternalENodeBFunction=<peerEnbName>,ExternalEUtranCellFDD=<peerCellName>
        end
        
        set . sCellCandidate 1
        set . sCellSelectionMode 2
        set . coverageIndicator 1
        
        # DU2 configuration:
        same as DU1
        """,
    "check_2DU_X2_neighbor_cell":
        # function: 检查两个DU的X2邻区状态 | check X2 neighbor cell status between two DUs
        # 查询远端小区状态和跨eNB软件兼容性状态
        """
        st TermPointToENB
        get . remoteCellState
        get . interEnbSwCompatibilityState
        """,
    "check_2DU_Elastic_RAN":
        # function: 检查两个DU的弹性RAN状态 | check Elastic RAN status between two DUs
        # 查询小区聚合配置、外部上行链路压缩组和跨eNB软件兼容性
        """
        lpr EranInterMeLink|TermPointToENB
        get . sCellCaConfigurationAvail
        get . eranExternalUlCompGroupAvail
        get . interEnbSwCompatibilityState
        elasticran printallbblinks
        elasticran printAllRttHWM
        erancmd listlinks
        """,
}

NR_Xn_NEIGHBOR_CELL_TEMPLATES = {
    "config_2DU_Xn_neighbor_cell":
        # function: 配置两个DU间的NR小区关系 | configure NRCellRelation between two DUs
        # peerGnbName: 对端GNB名称, peerGnbId: 邻区gNB ID
        # localNci: 本地小区NCI, peerExternalNci: 邻区ExternalNRCellCU (使用 'lpr ExternalNRCellCU' 查询)
        # localNrFrequency/peerNrFrequency: 格式 arfcnValueNRDl-smtcScs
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
        cr NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>,TermPointToGNodeB=<termPointId>
        set NRNetwork=1,ExternalGNBCUCPFunction=<peerGnbName>,TermPointToGNodeB=<termPointId> ipv4Address <peerIpAddress>
        deb TermPointToGNodeB=<termPointId>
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
}

NR_Inter_gNB_Carrier_Aggregation_TDD_PCell = {
    "NR_Inter_gNB_Carrier_Aggregation_TDD_PCell":
        # function: configure NR Inter-gNB CA with TDD as PCell and FDD as SCell between two DUs
        # Test: connect IDL between 2 DUs, configure CA relations, attach UE to TDD cell, start traffic, check CA works
        """
        ############################################################################################################################
        # GNB1 configuration:
        ############################################################################################################################
        ##NR DL Carrier Aggregation for Coverage Extension
        set CXC4012478 featureState 1
        ##NR DL Carrier Aggregation
        set CXC4012477 featureState 1
        ##NR 3CC DL Carrier Aggregation
        set CXC4012600 featureState 0
        ##TDD PCell Support for DL Carrier Aggregation Low/Mid-Band
        set CXC4012570 featureState 1
        ##LTE-NR FDD Spectrum Sharing with NR Standalone
        set CXC4012507 featureState 1
        ##NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        ##Basic AAS for FDD
        set CXC4012254 featureState 1
        ##Digital Sectorization with AAS FDD
        set CXC4012369 featureState 1
        ##Interference Rejection Combining
        set CXC4010319 featureState 1
        ##256-QAM Downlink
        set CXC4011969 featureState 1
        ##256-QAM Uplink
        set CXC4012344 featureState 1
        ##64-QAM Uplink
        set CXC4011946 featureState 1
        set . dl256QamEnabled true
        set . ul256QamEnabled true
        
        cr Equipment=1,FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        crn Transport=1,EthernetPort=TN_IDL_C_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        autoNegEnable false
        admOperatingMode 9
        end
        crn ManagedElement=1,Transport=1,VlanPort=TN_IDL_C_1
        encapsulation ManagedElement=1,Transport=1,EthernetPort=TN_IDL_C_1
        vlanId 12
        end
        crn GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502332
        gNBDUId 1
        gNBId 502332
        gNBIdLength 22
        end
        deb Transport=1,EthernetPort=TN_IDL_C_1
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502332 caVlanPortRef Transport=1,VlanPort=TN_IDL_C_1
        set GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1 interfaceList 4 5 7 6 3
        
        crn Transport=1,SctpEndpoint=XN
        localIpAddress Transport=1,Router=Traffic,InterfaceIPv4=Traffic,AddressIPv4=Traffic
        portNumber 38422
        sctpProfile SctpProfile=1
        end
        crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4
        interfaceUsed 6
        sctpEndpointRef Transport=1,SctpEndpoint=XN
        end
        #neighbor gNB's gNBId
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332
        gNBId 502332
        pLMNId mcc=460,mnc=99
        gNBIdLength 22
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,TermPointToGNodeB=1 ipv4Address 10.164.219.4
        deb TermPointToGNodeB=1
        
        #local arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=518670-30
        arfcnValueNRDl 518670
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 30
        end
        #peer arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=423130-15
        arfcnValueNRDl 423130
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #local arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223874,NRFreqRelation=local_518670-30
        nRFrequencyRef NRNetwork=1,NRFrequency=518670-30
        end
        #peer arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223874,NRFreqRelation=peer_423130-15
        nRFrequencyRef NRNetwork=1,NRFrequency=423130-15
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,ExternalNRCellCU=peer_gnbid_502332_1
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=423130-15
        nRPCI 1
        plmnIdList mcc=460,mnc=99
        cellLocalId 1
        end
        crn NRCellCU=8230223874,NRCellRelation=peer_8230207489
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,ExternalNRCellCU=peer_gnbid_502332_1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8230223874,NRFreqRelation=peer_423130-15
        end
        
        cr GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        lt all
        set GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1,CaCellProfileUeCfg=Base servingCellSelectionPolicy 0
        set NRCellCU caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        set NRCellDU caPerCcFairnessWeightUlEnabled true
        set NRCellDU pMaxCa 1000
        set NRCellRelation coverageIndicator 2
        set NRCellRelation sCellCandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        
        ############################################################################################################################
        # GNB2 configuration:
        ############################################################################################################################
        ##NR DL Carrier Aggregation for Coverage Extension
        set CXC4012478 featureState 1
        ##NR DL Carrier Aggregation
        set CXC4012477 featureState 1
        ##NR 3CC DL Carrier Aggregation
        set CXC4012600 featureState 0
        ##TDD PCell Support for DL Carrier Aggregation Low/Mid-Band
        set CXC4012570 featureState 1
        ##LTE-NR FDD Spectrum Sharing with NR Standalone
        set CXC4012507 featureState 1
        ##NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        
        cr Equipment=1,FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        crn Transport=1,EthernetPort=TN_IDL_C_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        autoNegEnable false
        admOperatingMode 9
        end
        crn ManagedElement=1,Transport=1,VlanPort=TN_IDL_C_1
        encapsulation ManagedElement=1,Transport=1,EthernetPort=TN_IDL_C_1
        vlanId 12
        end
        crn GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502333
        gNBDUId 1
        gNBId 502333
        gNBIdLength 22
        end
        deb Transport=1,EthernetPort=TN_IDL_C_1
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502333 caVlanPortRef Transport=1,VlanPort=TN_IDL_C_1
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
        #neighbor gNB's gNBId
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333
        gNBId 502333
        pLMNId mcc=460,mnc=99
        gNBIdLength 22
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,TermPointToGNodeB=1 ipv4Address 10.164.219.26
        deb TermPointToGNodeB=1
        
        #local arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=423130-15
        arfcnValueNRDl 423130
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #peer arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=518670-30
        arfcnValueNRDl 518670
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 30
        end
        #local arfcnValueNRDl and smtcScs
        crn NRCellCU=8230207489,NRFreqRelation=local_423130-15
        nRFrequencyRef NRNetwork=1,NRFrequency=423130-15
        end
        #peer arfcnValueNRDl and smtcScs
        crn NRCellCU=8230207489,NRFreqRelation=peer_518670-30
        nRFrequencyRef NRNetwork=1,NRFrequency=518670-30
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,ExternalNRCellCU=peer_gnbid_502333_1
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=518670-30
        nRPCI 2
        plmnIdList mcc=460,mnc=99
        cellLocalId 2
        end
        crn NRCellCU=8230207489,NRCellRelation=peer_8230223874
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,ExternalNRCellCU=peer_gnbid_502333_1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8230207489,NRFreqRelation=peer_518670-30
        end
        
        cr GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        lt all
        set GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1,CaCellProfileUeCfg=Base servingCellSelectionPolicy 0
        set NRCellCU caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        set NRCellDU caPerCcFairnessWeightUlEnabled true
        set NRCellDU pMaxCa 1000
        set NRCellRelation coverageIndicator 2
        set NRCellRelation sCellCandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        """,
    "check_NR_Inter_gNB_CA_PM_counters":
        # function: check NR Inter-gNB CA PM counters
        """
        pmCaActDlIeNbSum
        pmCaActivatedDlSum
        pmRadioThpVolTxDlSCellExt
        pmRadioThpVolDlSCellExt
        """,
    "enable_NR_Inter_gNB_CA_traces":
        # function: enable traces for NR Inter-gNB CA troubleshooting
        """
        #Generic traces
        te e all Ft_RRC_ASN
        te e all Ft_S1AP_ASN
        te e all Ft_X2_COMMON_SIGNALING
        te e all Ft_RRC_CONN_SETUP
        te e all uehUeBl_CtxtSwU
        #For tracing Carrier Aggregation using escell
        te e all Ft_MBMS
        te e all Ft_CELL_LEVEL_AGGREGATOR
        te e all Ft_CELL_CONFIG
        te e all Ft_CONFIG
        te e all uehUeBl_SCellEvalSwU
        te e all Ft_CARRIER_AGGREGATION
        #For tracing bblink setup (most important)
        te e all Ft_INTER_ENB_CTRL
        te e all rnhNwIfInterEnbCtrlC
        te e all Ft_X2AP_ASN
        te e all rnhNwIfInterEnbCtrlClientCaC
        """,
}

NR_FR1_2CC_Inter_gNB_UL_CA = {
    "NR_FR1_2CC_Inter_gNB_UL_CA":
        # function: SP7986-2 NR FR1 2CC Inter-gNB UL Carrier Aggregation F+T and T+F configuration
        # Test: configure UL CA between TDD and FDD cells on two DUs
        """
        ############################################################################################################################
        # GNB1 configuration:
        ############################################################################################################################
        ##NR DL Carrier Aggregation for Coverage Extension
        set CXC4012478 featureState 1
        ##NR DL Carrier Aggregation
        set CXC4012477 featureState 1
        ##NR 3CC DL Carrier Aggregation
        set CXC4012600 featureState 0
        ##TDD PCell Support for DL Carrier Aggregation Low/Mid-Band
        set CXC4012570 featureState 1
        ##LTE-NR FDD Spectrum Sharing with NR Standalone
        set CXC4012507 featureState 1
        ##NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        ##Basic AAS for FDD
        set CXC4012254 featureState 1
        ##Digital Sectorization with AAS FDD
        set CXC4012369 featureState 1
        ##Interference Rejection Combining
        set CXC4010319 featureState 1
        ##256-QAM Downlink
        set CXC4011969 featureState 1
        ##256-QAM Uplink
        set CXC4012344 featureState 1
        ##64-QAM Uplink
        set CXC4011946 featureState 1
        set . dl256QamEnabled true
        set . ul256QamEnabled true
        
        cr Equipment=1,FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        crn Transport=1,EthernetPort=TN_IDL_C_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        autoNegEnable false
        admOperatingMode 9
        end
        crn ManagedElement=1,Transport=1,VlanPort=TN_IDL_C_1
        encapsulation ManagedElement=1,Transport=1,EthernetPort=TN_IDL_C_1
        vlanId 12
        end
        crn GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502332
        gNBDUId 1
        gNBId 502332
        gNBIdLength 22
        end
        deb Transport=1,EthernetPort=TN_IDL_C_1
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502332 caVlanPortRef Transport=1,VlanPort=TN_IDL_C_1
        set GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1 interfaceList 4 5 7 6 3
        
        crn Transport=1,SctpEndpoint=XN
        localIpAddress Transport=1,Router=Traffic,InterfaceIPv4=Traffic,AddressIPv4=Traffic
        portNumber 38422
        sctpProfile SctpProfile=1
        end
        crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=4
        interfaceUsed 6
        sctpEndpointRef Transport=1,SctpEndpoint=XN
        end
        #neighbor gNB's gNBId
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332
        gNBId 502332
        pLMNId mcc=460,mnc=99
        gNBIdLength 22
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,TermPointToGNodeB=1 ipv4Address 10.164.219.4
        deb TermPointToGNodeB=1
        
        set NRCellDU ssbFrequency 518670
        #local arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=518670-30
        arfcnValueNRDl 518670
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 30
        end
        #peer arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=423130-15
        arfcnValueNRDl 423130
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #local arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223874,NRFreqRelation=local_518670-30
        nRFrequencyRef NRNetwork=1,NRFrequency=518670-30
        end
        #peer arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223874,NRFreqRelation=peer_423130-15
        nRFrequencyRef NRNetwork=1,NRFrequency=423130-15
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,ExternalNRCellCU=peer_gnbid_502332_1
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=423130-15
        nRPCI 1
        plmnIdList mcc=460,mnc=99
        cellLocalId 1
        end
        crn NRCellCU=8230223874,NRCellRelation=peer_8230207489
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502332,ExternalNRCellCU=peer_gnbid_502332_1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8230223874,NRFreqRelation=peer_423130-15
        end
        
        cr GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        lt all
        set GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1,CaCellProfileUeCfg=Base servingCellSelectionPolicy 1
        set NRCellCU caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        set NRCellDU caPerCcFairnessWeightUlEnabled true
        set NRCellDU pMaxCa 1000
        set NRCellRelation coverageIndicator 2
        set NRCellRelation sCellCandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        
        ############################################################################################################################
        # GNB2 configuration:
        ############################################################################################################################
        ##NR DL Carrier Aggregation for Coverage Extension
        set CXC4012478 featureState 1
        ##NR DL Carrier Aggregation
        set CXC4012477 featureState 1
        ##NR 3CC DL Carrier Aggregation
        set CXC4012600 featureState 0
        ##TDD PCell Support for DL Carrier Aggregation Low/Mid-Band
        set CXC4012570 featureState 1
        ##LTE-NR FDD Spectrum Sharing with NR Standalone
        set CXC4012507 featureState 1
        ##NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        ##Basic AAS for FDD
        set CXC4012254 featureState 1
        ##Digital Sectorization with AAS FDD
        set CXC4012369 featureState 1
        ##Interference Rejection Combining
        set CXC4010319 featureState 1
        ##256-QAM Downlink
        set CXC4011969 featureState 1
        ##256-QAM Uplink
        set CXC4012344 featureState 1
        ##64-QAM Uplink
        set CXC4011946 featureState 1
        set . dl256QamEnabled true
        set . ul256QamEnabled true
        
        cr Equipment=1,FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        crn Transport=1,EthernetPort=TN_IDL_C_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        autoNegEnable false
        admOperatingMode 9
        end
        crn ManagedElement=1,Transport=1,VlanPort=TN_IDL_C_1
        encapsulation ManagedElement=1,Transport=1,EthernetPort=TN_IDL_C_1
        vlanId 12
        end
        crn GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502333
        gNBDUId 1
        gNBId 502333
        gNBIdLength 22
        end
        deb Transport=1,EthernetPort=TN_IDL_C_1
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_502333 caVlanPortRef Transport=1,VlanPort=TN_IDL_C_1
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
        #neighbor gNB's gNBId
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333
        gNBId 502333
        pLMNId mcc=460,mnc=99
        gNBIdLength 22
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,TermPointToGNodeB=1 ipv4Address 10.164.219.26
        deb TermPointToGNodeB=1
        
        #local arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=423130-15
        arfcnValueNRDl 423130
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #peer arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=518670-30
        arfcnValueNRDl 518670
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 30
        end
        #local arfcnValueNRDl and smtcScs
        crn NRCellCU=8230207489,NRFreqRelation=local_423130-15
        nRFrequencyRef NRNetwork=1,NRFrequency=423130-15
        end
        #peer arfcnValueNRDl and smtcScs
        crn NRCellCU=8230207489,NRFreqRelation=peer_518670-30
        nRFrequencyRef NRNetwork=1,NRFrequency=518670-30
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,ExternalNRCellCU=peer_gnbid_502333_1
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=518670-30
        nRPCI 2
        plmnIdList mcc=460,mnc=99
        cellLocalId 2
        end
        crn NRCellCU=8230207489,NRCellRelation=peer_8230223874
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnbid_502333,ExternalNRCellCU=peer_gnbid_502333_1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8230207489,NRFreqRelation=peer_518670-30
        end
        
        cr GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        lt all
        set GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1,CaCellProfileUeCfg=Base servingCellSelectionPolicy 1
        set NRCellCU caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        set NRCellDU caPerCcFairnessWeightUlEnabled true
        set NRCellDU pMaxCa 1000
        set NRCellRelation coverageIndicator 2
        set NRCellRelation sCellCandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        """,
    "check_NR_UL_CA_PM_counters":
        # function: check NR UL CA PM counters
        """
        pmCaActDlIeNbSum
        pmCaActivatedDlSum
        pmRadioThpVolTxDlSCellExt
        pmRadioThpVolDlSCellExt
        """,
}

NR_FDD_FDD_Inter_baseband_CA_3CC = {
    "NR_FDD_FDD_Inter_baseband_CA_3CC":
        # function: NR FDD-FDD Inter-baseband CA (3CC) configuration
        # Test: configure 3CC CA with 1 PCell on GNB1 and 2 SCells on GNB2
        """
        ############################################################################################################################
        # GNB1 configuration:
        ############################################################################################################################
        ##NR DL Carrier Aggregation for Coverage Extension
        set CXC4012478 featureState 1
        ##NR DL Carrier Aggregation
        set CXC4012477 featureState 1
        ##NR 3CC DL Carrier Aggregation
        set CXC4012600 featureState 0
        ##TDD PCell Support for DL Carrier Aggregation Low/Mid-Band
        set CXC4012570 featureState 1
        ##LTE-NR FDD Spectrum Sharing with NR Standalone
        set CXC4012507 featureState 1
        ##NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        ##Basic AAS for FDD
        set CXC4012254 featureState 1
        ##Digital Sectorization with AAS FDD
        set CXC4012369 featureState 1
        ##Interference Rejection Combining
        set CXC4010319 featureState 1
        ##256-QAM Downlink
        set CXC4011969 featureState 1
        ##256-QAM Uplink
        set CXC4012344 featureState 1
        ##64-QAM Uplink
        set CXC4011946 featureState 1
        set CXC4012519 featureState 1
        set . dl256QamEnabled true
        set . ul256QamEnabled true
        
        cr Equipment=1,FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_D_1
        crn Transport=1,EthernetPort=TN_IDL_D_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_D_1
        autoNegEnable false
        admOperatingMode 9
        end
        crn ManagedElement=1,Transport=1,VlanPort=TN_IDL_D_1
        encapsulation ManagedElement=1,Transport=1,EthernetPort=TN_IDL_D_1
        vlanId 12
        end
        crn GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_gnb2_502333
        gNBDUId 1
        gNBId 502333
        gNBIdLength 22
        end
        deb Transport=1,EthernetPort=TN_IDL_D_1
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_gnb2_502333 caVlanPortRef Transport=1,VlanPort=TN_IDL_D_1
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
        #neighbor gNB's gNBId
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333
        gNBId 502333
        pLMNId mcc=460,mnc=99
        gNBIdLength 22
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333,TermPointToGNodeB=1 ipv4Address 10.166.162.61
        deb TermPointToGNodeB=1
        
        #local arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=391250-15
        arfcnValueNRDl 391250
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #peer Cell1 arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=395070-15
        arfcnValueNRDl 395070
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #peer Cell2 arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=425070-15
        arfcnValueNRDl 425070
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #local arfcnValueNRDl and smtcScs
        crn NRCellCU=8231059457,NRFreqRelation=local_Cell1_391250-15
        nRFrequencyRef NRNetwork=1,NRFrequency=391250-15
        end
        #peer Cell1 arfcnValueNRDl and smtcScs
        crn NRCellCU=8231059457,NRFreqRelation=peer_Cell1_395070-15
        nRFrequencyRef NRNetwork=1,NRFrequency=395070-15
        end
        #peer Cell2 arfcnValueNRDl and smtcScs
        crn NRCellCU=8231059457,NRFreqRelation=peer_Cell2_425070-15
        nRFrequencyRef NRNetwork=1,NRFrequency=425070-15
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333,ExternalNRCellCU=gnb1_Cell1_to_gnb2_Cell1
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=395070-15
        nRPCI 1
        plmnIdList mcc=460,mnc=99
        cellLocalId 1
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333,ExternalNRCellCU=gnb1_Cell1_to_gnb2_Cell2
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=425070-15
        nRPCI 2
        plmnIdList mcc=460,mnc=99
        cellLocalId 2
        end
        crn NRCellCU=8231059457,NRCellRelation=peer_8230223873_Cell1
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333,ExternalNRCellCU=gnb1_Cell1_to_gnb2_Cell1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8231059457,NRFreqRelation=peer_Cell1_395070-15
        end
        crn NRCellCU=8231059457,NRCellRelation=peer_8230223874_Cell2
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb2_502333,ExternalNRCellCU=gnb1_Cell1_to_gnb2_Cell2
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8231059457,NRFreqRelation=peer_Cell2_425070-15
        end
        
        cr GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        lt all
        set GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1,CaCellProfileUeCfg=Base servingCellSelectionPolicy 0
        set NRCellCU caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        set NRCellDU caPerCcFairnessWeightUlEnabled true
        set NRCellDU pMaxCa 1000
        set NRCellRelation coverageIndicator 2
        set NRCellRelation sCellCandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        
        ############################################################################################################################
        # GNB2 configuration:
        ############################################################################################################################
        ##NR DL Carrier Aggregation for Coverage Extension
        set CXC4012478 featureState 1
        ##NR DL Carrier Aggregation
        set CXC4012477 featureState 1
        ##NR 3CC DL Carrier Aggregation
        set CXC4012600 featureState 1
        ##TDD PCell Support for DL Carrier Aggregation Low/Mid-Band
        set CXC4012570 featureState 1
        ##LTE-NR FDD Spectrum Sharing with NR Standalone
        set CXC4012507 featureState 1
        ##NR Uplink Carrier Aggregation
        set CXC4012690 featureState 1
        ##Basic AAS for FDD
        set CXC4012254 featureState 1
        ##Digital Sectorization with AAS FDD
        set CXC4012369 featureState 1
        ##Interference Rejection Combining
        set CXC4010319 featureState 1
        ##256-QAM Downlink
        set CXC4011969 featureState 1
        ##256-QAM Uplink
        set CXC4012344 featureState 1
        ##64-QAM Uplink
        set CXC4011946 featureState 1
        set CXC4012519 featureState 1
        set . dl256QamEnabled true
        set . ul256QamEnabled true
        
        cr Equipment=1,FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_D_1
        crn Transport=1,EthernetPort=TN_IDL_D_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_D_1
        autoNegEnable false
        admOperatingMode 9
        end
        crn ManagedElement=1,Transport=1,VlanPort=TN_IDL_D_1
        encapsulation ManagedElement=1,Transport=1,EthernetPort=TN_IDL_D_1
        vlanId 12
        end
        crn GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_gnb1_502384
        gNBDUId 1
        gNBId 502384
        gNBIdLength 22
        end
        deb Transport=1,EthernetPort=TN_IDL_D_1
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=peer_gnb1_502384 caVlanPortRef Transport=1,VlanPort=TN_IDL_D_1
        set GNBCUUPFunction=1,EndpointResource=1,LocalIpEndpoint=1 interfaceList 4 5 7 6 3
        
        crn Transport=1,SctpEndpoint=XN
        localIpAddress Transport=1,Router=Traffic,InterfaceIPv4=Traffic,AddressIPv4=Traffic
        portNumber 38422
        sctpProfile SctpProfile=1
        end
        crn GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=XN
        interfaceUsed 6
        sctpEndpointRef Transport=1,SctpEndpoint=XN
        end
        #neighbor gNB's gNBId
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb1_502384
        gNBId 502384
        pLMNId mcc=460,mnc=99
        gNBIdLength 22
        end
        cr NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb1_502384,TermPointToGNodeB=1
        set NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb1_502384,TermPointToGNodeB=1 ipv4Address 10.164.222.6
        deb TermPointToGNodeB=1
        
        #local Cell1 arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=395070-15
        arfcnValueNRDl 395070
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #local Cell2 arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=425070-15
        arfcnValueNRDl 425070
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #peer arfcnValueNRDl and smtcScs
        crn GNBCUCPFunction=1,NRNetwork=1,NRFrequency=391250-15
        arfcnValueNRDl 391250
        smtcDuration 1
        smtcOffset 0
        smtcPeriodicity 20
        smtcScs 15
        end
        #local Cell1 arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223873,NRFreqRelation=local_Cell1_395070-15
        nRFrequencyRef NRNetwork=1,NRFrequency=395070-15
        end
        #local Cell2 arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223874,NRFreqRelation=local_Cell2_425070-15
        nRFrequencyRef NRNetwork=1,NRFrequency=425070-15
        end
        #peer arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223873,NRFreqRelation=peer_Cell1_391250-15
        nRFrequencyRef NRNetwork=1,NRFrequency=391250-15
        end
        #peer arfcnValueNRDl and smtcScs
        crn NRCellCU=8230223874,NRFreqRelation=peer_Cell1_391250-15
        nRFrequencyRef NRNetwork=1,NRFrequency=391250-15
        end
        #neighbor gNB's <gNBId>_<cellLocalId>, or <NCI>_<cellLocalId>
        crn GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb1_502384,ExternalNRCellCU=gnb2_to_gnb1_Cell1
        #peer Cell's FreqRelation
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=391250-15
        nRPCI 1
        plmnIdList mcc=460,mnc=99
        cellLocalId 1
        end
        crn NRCellCU=8230223873,NRCellRelation=peer_8231059457_Cell1
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb1_502384,ExternalNRCellCU=gnb2_to_gnb1_Cell1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8230223873,NRFreqRelation=peer_Cell1_391250-15
        end
        crn NRCellCU=8230223874,NRCellRelation=peer_8231059457_Cell1
        #peer Cell
        nRCellRef GNBCUCPFunction=1,NRNetwork=1,ExternalGNBCUCPFunction=peer_gnb1_502384,ExternalNRCellCU=gnb2_to_gnb1_Cell1
        #peer Cell's FreqRelation
        nRFreqRelationRef NRCellCU=8230223874,NRFreqRelation=peer_Cell1_391250-15
        end
        
        cr GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        lt all
        set GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1,CaCellProfileUeCfg=Base servingCellSelectionPolicy 0
        set NRCellCU caCellProfileRef GNBCUCPFunction=1,CarrierAggregation=1,CaCellProfile=1
        set NRCellDU caPerCcFairnessWeightUlEnabled true
        set NRCellDU pMaxCa 1000
        set NRCellRelation coverageIndicator 2
        set NRCellRelation sCellCandidate 1
        set NRCellDU additionalPucchForCaEnabled true
        """,
}
