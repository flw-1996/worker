# ==================== 转换后的独立字典 ====================

configure_CADL_license = {
    "configure_CADL_license":
        # function: basic DL CA license Configuration
                """
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011476 featureState 1  
        set SystemFunctions=1,Lm=1,FeatureState=CXC4011559 featureState 1
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012034 featureState 1
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012477 featurestate 1
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012478 featurestate 1
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012570 featurestate 1
        """,
}

Create_IDL_D_port = {
    "Create_IDL_D_port":
        # function: Create the IDL_D port on node
                """
        cr FieldReplaceableUnit=BB-1,TnPort=TN_IDL_D_1
        """,
}

Create_etherport_of_IDL_D = {
    "Create_etherport_of_IDL_D":
        # function: Create etherport of IDL_D on node
                """
        crn Transport=1,EthernetPort=TN_IDL_D_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_D_1
        autoNegEnable false
        admOperatingMode 9
        End
        """,
}

Create_IDL_C_port = {
    "Create_IDL_C_port":
        # function: Create the IDL_D port on node
                """
        scr FieldReplaceableUnit=BB-1,TnPort=TN_IDL_C_1
        """,
}

Create_etherport_of_IDL_C = {
    "Create_etherport_of_IDL_C":
        # function: Create etherport of IDL_C on node
                """
        crn Transport=1,EthernetPort=TN_IDL_C_1
        encapsulation FieldReplaceableUnit=BPU-1,TnPort=TN_IDL_C_1
        autoNegEnable false
        admOperatingMode 9
        End
        """,
}

enable_etherport = {
    "enable_etherport":
        # function: enable_etherport
                """
        deb Transport=1,EthernetPort=TN_IDL_D_1
        deb Transport=1,EthernetPort=TN_IDL_C_1
        """,
}

Create_sctp_endpoint = {
    "Create_sctp_endpoint":
        # function: Createsctp endpoint XN
                """
        cr Transport=1,SctpEndpoint=Xn  
        cr GNBCUCPFunction=1,EndpointResource=1,LocalSctpEndpoint=XN
        """,
}

Create_the_termpoint_toXgNB = {
    "Create_the_termpoint_toXgNB":
        # function:Create ExtGNBDUPartnerFunction
                """
        cr GNBDUFunction=1,ExtGNBDUPartnerFunction=X 
        cr GNBCUCPFunction=1,NRnetwork=1,ExternalGNBCUCPFunction=X
        cr GNBCUCPFunction=1,NRnetwork=1,ExternalGNBCUCPFunction=X,TermPointToGNodeB=X
        """,
}

Set_vlanport_IDL_D = {
    "Set_vlanport_IDL_D":
        # function: Configuration the vlanport of termpoint
                """
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=X caVlanPortRef VlanPort=TN_IDL_D_1
        """,
}

Set_vlanport_IDL_C = {
    "Set_vlanport_IDL_C":
        # function: Configuration the vlanport of termpoint
                """
        set GNBDUFunction=1,ExtGNBDUPartnerFunction=X caVlanPortRef VlanPort=TN_IDL_C_1
        """,
}

Create_Freqrelation = {
    "Create_Freqrelation":
        # function: configure freqrelation=X
                """
        cr GNBCUCPFunction=1,NRCellCU=<cellId>,NRFreqRelation=X
        """,
}

Create_cellrelation = {
    "Create_cellrelation":
        # function: configure cellrelation=X
                """
        cr GNBCUCPFunction=1,NRCellCU=<cellId>,NRcellRelation=X
        """,
}

set_CA_relation_with_DLUL = {
    "set_CA_relation_with_DLUL":
        # function: Configure cellrelation CA
                """
        set GNBCUCPFunction=1,NRCellCU=<cellId>,NRCellRelation=X coverageIndicator 2
        set GNBCUCPFunction=1,NRCellCU=<cellId>,NRCellRelation=X  sCellCandidate 1
        """,
}

get_intermelink_status = {
    "get_intermelink_status":
        # function: check the inter gNB cellrelation status
                """
        get ExtGNBDUPartnerFunction=1,InterMeLink
        """,
}

get_CA_status = {
    "get_CA_status":
        # function: check the inter gNB cellrelation CA status
                """
        get NRCellCU=<cellId> caStatusActive
        """,
}

get_scell_deactive_inactive_threshold = {
    "get_scell_deactive_inactive_threshold":
        # function:check the threshold of scell deactive_inactive
                """
        get CarrierAggregation=1,CaCellMeasProfile=Default,CaCellMeasProfileUeCfg=Base rsrpSCellCoverage threshold
        """,
}

