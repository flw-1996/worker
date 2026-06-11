enable_ANR = {
    "enable_ANR":
        # function: enable Automatic Neighbor Relations
                """
        set CXC4010620 featureState 1
        """,
}

disable_ANR = {
    "disable_ANR":
        # function: disable Automatic Neighbor Relations
                """
        set CXC4010620 featureState 0
        """,
}

enable_Basic_AAS_FDD = {
    "enable_Basic_AAS_FDD":
        # function: enable Basic AAS for FDD
                """
        set CXC4012254 featureState 1
        """,
}

NR_check_AMF_configuration = {
    "check_NR_AMF_configuration":
        # function: If AMF cannot enable, check following configurations
        """
        mcc router=Traffic ping 10.163.41.103 -c 5
        get . gNBId
        get . plmn
        get . tac
        get . sNSSAIList 
        get GNBCUCPFunction=1,TermPointToAmf ipv4Address1
        """,
}