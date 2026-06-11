# ==================== 转换后的独立字典 ====================

Config_features_MOs = {
    "Config_features_MOs":
        # function: configure features_MOs for one capacity scenario.
                """
        confb+
        lt all
        bl cell
        
        set CXC4012601 featurestate 1
        pbl DU,EventJob=10005 
        pset DU,EventJob=10005 DuPerCellQosTrafficRep|DuPerCellResourceRep|DuPerUeTrafficRepAggr60|DuPerNRCellDUDowntime|DuPerUeRbTrafficRepAggr60|DuPerUeTrafficRep|DuProcUeContextModification|DuProcUeContextRelease|DuProcUeContextSetup|DuTestEventEnm|DuPerRadioUeMeasurementAggr60|DuPerRadioCellMeasurement
        pdeb DU,EventJob=10005 
        pgets DU,EventJob=10005 
        pst
        """,
}

Config_EBS_Streaming_CUCP = {
    "Config_EBS_Streaming_CUCP":
        # function: config EBS streaming for CPCP in one capacity scenario
                """
        pbl CUCP,EventJob=10000
        pset CUCP,EventJob=10000
        set CUCP,EventJob=10000 streamDestinationIpAddress 10.163.174.149                                         
        set CUCP,EventJob=10000 streamDestinationPort 51544
        set CUCP,EventJob=10000 fileOutputEnabled true
        set CUCP,EventJob=10000 streamOutputEnabled true 
        set CUCP,EventJob=10000 requestedJobState 1
        pdeb CUCP,EventJob=10000
        """,
}

Config_EBS_Streaming_CUUP = {
    "Config_EBS_Streaming_CUUP":
        # function: config EBS streaming for CPUP in one capacity scenario
                """
        pbl CUUP,EventJob=10000
        pset CUUP,EventJob=10000
        set CUUP,EventJob=10000 streamDestinationIpAddress 10.163.174.149
        set CUUP,EventJob=10000 streamDestinationPort 51544
        set CUUP,EventJob=10000 fileOutputEnabled true
        set CUUP,EventJob=10000 streamOutputEnabled true 
        set CUUP,EventJob=10000 requestedJobState 1
        pdeb CUUP,EventJob=10000
        """,
}

Config_EBS_Streaming_DU = {
    "Config_EBS_Streaming_DU":
        # function: config EBS streaming for CPUP in one capacity scenario
                """
        pbl DU,EventJob=10000
        pset DU,EventJob=10000
        set DU,EventJob=10000 streamDestinationIpAddress 10.163.174.149
        set DU,EventJob=10000 streamDestinationPort 51544
        set DU,EventJob=10000 streamOutputEnabled true 
        set DU,EventJob=10000 fileOutputEnabled true
        set DU,EventJob=10000 requestedJobState 1
        pdeb DU,EventJob=10000
        deb cell
        confbl-
        """,
}

