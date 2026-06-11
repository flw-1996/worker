# ==================== 转换后的独立字典 ====================

ru_power_monitoring = {
    "ru_power_monitoring":
        # 功能：通过PM计数器检查/获取RU功耗信息
        # Function: Check/Get RU power consumption from PM counter
                """
        pget Equipment=1,FieldReplaceableUnit=RU,EnergyMeter=1 power
        """,
}

lte_prb_utilization_monitoring = {
    "lte_prb_utilization_monitoring":
        # 功能：通过PM计数器检查/获取LTE小区PRB利用率
        # Function: Check/Get LTE PRB utilization from PM counter
                """
        pget EUtranCell pmPrbUtilDl$|pmPrbUtilDlDistr|pmPrbUtilUl$|pmPrbUtilUlDistr
        """,
}

lte_downlink_prb_utilization_monitoring = {
    "lte_downlink_prb_utilization_monitoring":
        # 功能：通过PM计数器检查/获取LTE小区下行PRB利用率
        # Function: Check/Get LTE downlink PRB utilization from PM counter
                """
        pget EUtranCell pmPrbUtilDl$|pmPrbUtilDlDistr
        """,
}

lte_uplink_prb_utilization_monitoring = {
    "lte_uplink_prb_utilization_monitoring":
        # 功能：通过PM计数器检查/获取LTE小区上行PRB利用率
        # Function: Check/Get LTE uplink PRB utilization from PM counter
                """
        pget EUtranCell pmPrbUtilUl$|pmPrbUtilUlDistr
        """,
}

nr_prb_utilization_monitoring = {
    "nr_prb_utilization_monitoring":
        # 功能：通过PM计数器检查/获取NR小区PRB利用率
        # Function: Check/Get NR PRB utilization from PM counter
                """
        pget NRCellDU pmMacRBSymUtilDlDistr|pmMacRBSymUtilUlDistr
        """,
}

nr_downlink_prb_utilization_monitoring = {
    "nr_downlink_prb_utilization_monitoring":
        # 功能：通过PM计数器检查/获取NR小区下行PRB利用率
        # Function: Check/Get NR downlink PRB utilization from PM counter
                """
        pget NRCellDU pmMacRBSymUtilDlDistr
        """,
}

nr_uplink_prb_utilization_monitoring = {
    "nr_uplink_prb_utilization_monitoring":
        # 功能：通过PM计数器检查/获取NR小区上行PRB利用率
        # Function: Check/Get NR uplink PRB utilization from PM counter
                """
        pget NRCellDU pmMacRBSymUtilUlDistr
        """,
}

lte_throughput_monitoring = {
    "lte_throughput_monitoring":
        # 功能：通过PM计数器或KPI检查/获取LTE吞吐量/性能/速率
        # Function: Check/Get LTE throughput from PM counter or KPI
                """
        pcr LTE_tput EUtranCell pmRadioThpVolDl|pmSchedActivityCellDl|pmRadioThpVolUl|pmSchedActivityCellUl
        pmxet EUtranCell Int_DlMacThroughput_kbps|Int_UlMacThroughput_kbps
        """,
}

lte_downlink_throughput_monitoring = {
    "lte_downlink_throughput_monitoring":
        # 功能：通过PM计数器或KPI检查/获取DU/站上LTE下行吞吐量/性能/速率
        # Function: Check/Get LTE downlink throughput from PM counter or KPI
                """
        pcr LTE_tput EUtranCell pmRadioThpVolDl|pmSchedActivityCellDl
        pmxet EUtranCell Int_DlMacThroughput_kbps
        """,
}

lte_uplink_throughput_monitoring = {
    "lte_uplink_throughput_monitoring":
        # 功能：通过PM计数器或KPI检查/获取LTE上行吞吐量/性能/速率
        # Function: Check/Get LTE uplink throughput from PM counter or KPI
                """
        pcr LTE_tput EUtranCell pmRadioThpVolUl|pmSchedActivityCellUl
        pmxet EUtranCell Int_UlMacThroughput_kbps
        """,
}

nr_throughput_monitoring = {
    "nr_throughput_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR吞吐量/性能/速率
        # Function: Check/Get NR throughput from PM counter or KPI
                """
        pcr NR_tput NRCellDU pmMacVolDlDrb|pmMacVolDlDrbOverlapLastSlot|pmMacTimeDlDrb|pmMacOverlapTimeDlDrbExtSCell|pmMacVolUlResUe|pmMacTimeUlResUe
        pmxet NRCellDU Int_MacDRBThroughputDl_kbps|Int_MacUeThroughputUl_kbps
        """,
}

nr_downlink_throughput_monitoring = {
    "nr_downlink_throughput_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR下行吞吐量/性能/速率
        # Function: Check/Get NR downlink throughput from PM counter or KPI
                """
        pcr NR_tput NRCellDU pmMacVolDlDrb|pmMacVolDlDrbOverlapLastSlot|pmMacTimeDlDrb|pmMacOverlapTimeDlDrbExtSCell
        pmxet NRCellDU Int_MacDRBThroughputDl_kbps
        """,
}

nr_uplink_throughput_monitoring = {
    "nr_uplink_throughput_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR上行吞吐量/性能/速率
        # Function: Check/Get NR uplink throughput from PM counter or KPI
                """
        pcr NR_tput NRCellDU pmMacVolUlResUe|pmMacTimeUlResUe
        pmxet NRCellDU Int_MacUeThroughputUl_kbps
        """,
}

lte_bler_monitoring = {
    "lte_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取LTE误块率
        # Function: Check/Get LTE block error rate from PM counter or KPI
                """
        pcr LTE_bler EUtranCell pmMacHarqDlAck|pmMacHarqDlNack|pmMacHarqUlFail|pmMacHarqUlSucc
        pmxet EUtranCell Int_MacHarqDlBler|Int_MacHarqUlBler
        """,
}

lte_downlink_bler_monitoring = {
    "lte_downlink_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取LTE下行误块率
        # Function: Check/Get LTE downlink block error rate from PM counter or KPI
                """
        pcr LTE_bler EUtranCell pmMacHarqDlAck|pmMacHarqDlNack
        pmxet EUtranCell Int_MacHarqDlBler
        """,
}

lte_uplink_bler_monitoring = {
    "lte_uplink_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取LTE上行误块率
        # Function: Check/Get LTE uplink block error rate from PM counter or KPI
                """
        pcr LTE_bler EUtranCell pmMacHarqUlFail|pmMacHarqUlSucc
        pmxet EUtranCell Int_MacHarqUlBler
        """,
}

nr_downlink_256qam_bler_monitoring = {
    "nr_downlink_256qam_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR下行256QAM误块率
        # Function: Check/Get NR downlink 256QAM block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqDlNack256Qam|pmMacHarqDlAck256Qam
        pmxet NRCellDU Int_DLHarqBler256
        """,
}

nr_downlink_64qam_bler_monitoring = {
    "nr_downlink_64qam_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR下行64QAM误块率
        # Function: Check/Get NR downlink 64QAM block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqDlNack64Qam|pmMacHarqDlAck64Qam
        pmxet NRCellDU Int_DLHarqBler64
        """,
}

nr_downlink_16qam_bler_monitoring = {
    "nr_downlink_16qam_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR下行16QAM误块率
        # Function: Check/Get NR downlink 16QAM block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqDlNack16Qam|pmMacHarqDlAck16Qam
        pmxet NRCellDU Int_DLHarqBler16
        """,
}

nr_downlink_qpsk_bler_monitoring = {
    "nr_downlink_qpsk_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR下行QPSK误块率
        # Function: Check/Get NR downlink QPSK block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqDlNackQpsk|pmMacHarqDlAckQpsk
        pmxet NRCellDU Int_DLHarqBler
        """,
}

nr_uplink_256qam_bler_monitoring = {
    "nr_uplink_256qam_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR上行256QAM误块率
        # Function: Check/Get NR uplink 256QAM block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqUlNack256Qam|pmMacHarqUlAck256Qam
        pmxet NRCellDU Int_ULHarqBler256
        """,
}

nr_uplink_64qam_bler_monitoring = {
    "nr_uplink_64qam_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR上行64QAM误块率
        # Function: Check/Get NR uplink 64QAM block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqUlNack64Qam|pmMacHarqUlAck64Qam
        pmxet NRCellDU Int_ULHarqBler64
        """,
}

nr_uplink_16qam_bler_monitoring = {
    "nr_uplink_16qam_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR上行16QAM误块率
        # Function: Check/Get NR uplink 16QAM block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqUlNack16Qam|pmMacHarqUlAck16Qam
        pmxet NRCellDU Int_ULHarqBler16
        """,
}

nr_uplink_qpsk_bler_monitoring = {
    "nr_uplink_qpsk_bler_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR上行QPSK误块率
        # Function: Check/Get NR uplink QPSK block error rate from PM counter or KPI
                """
        pcr NR_bler NRCellDU pmMacHarqUlNackQpsk|pmMacHarqUlAckQpsk
        pmxet NRCellDU Int_ULHarqBler
        """,
}

lte_interference_monitoring = {
    "lte_interference_monitoring":
        # 功能：通过PM计数器或KPI检查/获取LTE干扰底噪
        # Function: Check/Get LTE interference from PM counter or KPI
                """
        pcr LTE_interference EUtranCell pmRadioRecInterferencePwr$
        pmxet EUtranCell Int_RadioRecInterferencePwr$
        """,
}

nr_interference_monitoring = {
    "nr_interference_monitoring":
        # 功能：通过PM计数器或KPI检查/获取NR干扰底噪
        # Function: Check/Get NR interference from PM counter or KPI
                """
        pcr NR_interference NRCellDU pmRadioRecInterferencePowerDistr
        pmxet NRCellDU Int_AvgRadioRecInterferencePower$
        """,
}

general_interference_monitoring = {
    "general_interference_monitoring":
        # 功能：通过PM计数器或KPI检查/获取通用干扰底噪
        # Function: Check/Get general interference from PM counter or KPI
                """
        pcr interference . pmRadioRecInterferencePwr$|pmRadioRecInterferencePowerDistr
        pmxet fdd|tdd|nr Int_RadioRecInterferencePwr$|RadioRecInterferencePower$
        """,
}

nr_ue_information_query = {
    "nr_ue_information_query":
        # 功能：查询和显示NR/gNB中的UE连接信息
        # Function: Query and display UE connection information in NR/gNB
                """
        ue list --bearers --state --time --c
        """,
}

lte_ue_information_query = {
    "lte_ue_information_query":
        # 功能：查询和显示LTE/eNB中的UE连接信息
        # Function: Query and display UE connection information in LTE/eNB
                """
        ue print -admitted
        ue print -bearer
        ue print -ue -allcell -v
        """,
}

carrier_information_display = {
    "carrier_information_display":
        # 功能：显示和查询DU/gNB/eNB节点上的载波信息
        # Function: Display and query carrier information on DU/gNB/eNB nodes
                """
        lh ru carrierListHandler print table
        """,
}

cpri_rate_monitoring = {
    "cpri_rate_monitoring":
        # 功能：检查和显示CPRI接口速率信息
        # Function: Check and display CPRI interface rate information
                """
        cpridump all
        cpridump
        """,
}

remote_radio_rat_support_query = {
    "remote_radio_rat_support_query":
        # 功能：查询和显示远端射频单元支持的RAT类型
        # Function: Query and display RAT types supported by remote radio unit
                """
        lh ru db list */supportedRat used
        """,
}

remote_radio_carrier_type_query = {
    "remote_radio_carrier_type_query":
        # 功能：查询和显示远端射频单元支持的载波类型
        # Function: Query and display carrier types supported by remote radio unit
                """
        lh ru db list */carrierTypeList used
        """,
}

remote_radio_dpd_power_monitoring = {
    "remote_radio_dpd_power_monitoring":
        # 功能：监控和显示远端射频单元的DPD功率状态
        # Function: Monitor and display DPD power status of remote radio unit
                """
        lh ru trx status
        lh ru trx power
        """,
}

sbps_activate_LTE = {
    "sbps_activate_LTE":
        # function: How to activate LTE SBPS. 打开/激活LTE cell的SBPS功能
        # Precondition: Lock cell and sector first
                """
        set SectorCarrier microSleepTxEnabled true
        """,
}

sbps_activate_NR = {
    "sbps_activate_NR":
        # function: How to activate NR SBPS. 打开/激活NR cell的SBPS功能
        # Precondition: Lock cell and sector first
                """
        set NRSectorCarrier nRMicroSleepTxEnabled true
        """,
}

sbps_check_LTE = {
    "sbps_check_LTE":
        # function: Check/Get/Print LTE SBPS status. 打印/查看/观察/检查LTE cell的SBPS功能
                """
        get SectorCarrier microSleepTxEnabled
        """,
}

sbps_check_NR = {
    "sbps_check_NR":
        # function: Check/Get/Print NR SBPS status. 打印/查看/观察/检查NR cell的SBPS功能
                """
        get NRSectorCarrier nRMicroSleepTxEnabled
        """,
}

sbps_on_check_RU_power_consumption_coli = {
    "sbps_on_check_RU_power_consumption_coli":
        # function: Check/Get/Print RU power consumption when SBPS ON via coli. 通过coli command打印/查看/观察/检查打开SBPS时候的Radio的功耗
                """
        lhsh BXP_2 eqpm pwrc s
        """,
}

sbps_on_check_RU_power_consumption_counter = {
    "sbps_on_check_RU_power_consumption_counter":
        # function: Check/Get/Print RU power consumption when SBPS ON via pm counter. 通过pm counter打印/查看/观察/检查打开SBPS时候的Radio的功耗
                """
        pget FieldReplaceableUnit=RU,EnergyMeter=1 pmPowerConsumption
        """,
}

sbps_deactivate_LTE = {
    "sbps_deactivate_LTE":
        # function: How to deactivate LTE SBPS. 关闭/去激活LTE cell的SBPS功能
        # Precondition: Lock cell and sector first
                """
        set SectorCarrier microSleepTxEnabled false
        """,
}

sbps_deactivate_NR = {
    "sbps_deactivate_NR":
        # function: How to deactivate NR SBPS. 关闭/去激活NR cell的SBPS功能
        # Precondition: Lock cell and sector first
                """
        set NRSectorCarrier nRMicroSleepTxEnabled false
        """,
}

sbps_off_check_RU_power_consumption_coli = {
    "sbps_off_check_RU_power_consumption_coli":
        # function: Check/Get/Print RU power consumption when SBPS OFF via coli. 通过coli command打印/查看/观察/检查关闭SBPS时候的Radio的功耗
                """
        lhsh BXP_2 eqpm pwrc s
        """,
}

sbps_off_check_RU_power_consumption_counter = {
    "sbps_off_check_RU_power_consumption_counter":
        # function: Check/Get/Print RU power consumption when SBPS OFF via pm counter. 通过pm counter打印/查看/观察/检查关闭SBPS时候的Radio的功耗
                """
        pget FieldReplaceableUnit=RU,EnergyMeter=1 pmPowerConsumption
        """,
}

sbpr_capability_check = {
    "sbpr_capability_check":
        # function: Check/Get/Print SBPR capability. 打印/查看/观察/检查SBPR的能力
                """
        ncdbi | grep symbolBasedPowerReportSupported
        ncdbi | grep slotInfoUpdateCapability
        """,
}

deepsleep_status_check = {
    "deepsleep_status_check":
        # function: Check/Get/Print RU deep sleep status. 打印/查看/观察/检查RU deep sleep的状态
                """
        get FieldReplaceableUnit=RU deepSleepStatus
        """,
}

deepsleep_activate = {
    "deepsleep_activate":
        # function: Activate RU deep sleep. 关闭/去激活RU deep sleep
        # Precondition: Lock cell and sector first
                """
        acc FieldReplaceableUnit=RU activateDeepSleep
        """,
}

deepsleep_deactivate = {
    "deepsleep_deactivate":
        # function: Deactivate RU deep sleep. 关闭/去激活RU deep sleep
        # Precondition: Lock cell and sector first
                """
        acc FieldReplaceableUnit=RU deactivateDeepSleep
        """,
}

create_W_router = {
    "create_W_router":
        # function: create router for WCDMA,创建WCDMA路由,添加WCDMA路由
                """
        crn Transport=1,VlanPort=Iub
        encapsulation EthernetPort=<TN>
        vlanId <vlan id>
        end
        crn ManagedElement=1,Transport=1,Router=Iub
        end
        crn ManagedElement=1,Transport=1,Router=Iub,InterfaceIPv4=Iub
        encapsulation Transport=1,VlanPort=Iub
        loopback false
        end
        crn ManagedElement=1,Transport=1,Router=Iub,InterfaceIPv4=Iub,AddressIPv4=1
        address <x.x.x.x>/24
        configurationMode 0
        end
        crn ManagedElement=1,Transport=1,Router=Iub,RouteTableIPv4Static=1
        end
        crn ManagedElement=1,Transport=1,Router=Iub,RouteTableIPv4Static=1,Dst=1
        dst 0.0.0.0/0
        end
        crn ManagedElement=1,Transport=1,Router=Iub,RouteTableIPv4Static=1,Dst=1,NextHop=1
        address <x.x.x.x>
        adminDistance 1
        discard false
        reference 
        end
        """,
}

create_W_sctp = {
    "create_W_sctp":
        # function: create sctp for WCDMA,创建WCDMA sctp,添加WCDMA sctp
                """
        crn Transport=1,SctpProfile=NBAP
        end
        crn Transport=1,SctpEndpoint=NBAP-C
        localIpAddress Transport=1,Router=Iub,InterfaceIPv4=Iub,AddressIPv4=1 
        portNumber 5113
        sctpProfile SctpProfile=NBAP
        end
        crn Transport=1,SctpEndpoint=NBAP-D
        localIpAddress Transport=1,Router=Iub,InterfaceIPv4=Iub,AddressIPv4=1
        portNumber 5114
        sctpProfile SctpProfile=NBAP
        end
        """,
}

create_W_NodeBFunction = {
    "create_W_NodeBFunction":
        # function: create WCDMA NodeBFunction. 创建/添加WCDMA NodeBFunction
                """
        crn NodeBFunction=1
        end
        crn NodeBFunction=1,Iub=1
        ipv4Address Transport=1,Router=Iub,InterfaceIPv4=Iub,AddressIPv4=1 
        rbsId <node id>
        end
        crn NodeBFunction=1,Iub=1,NbapCommon=1
        sctpEndpointRef SctpEndpoint=NBAP-C
        end
        crn NodeBFunction=1,Iub=1,NbapDedicated=1
        sctpEndpointRef SctpEndpoint=NBAP-D
        end
        crn NodeBFunction=1,Iub=1,IubDataStreams=1
        end
        """,
}

create_W_cell = {
    "create_W_cell":
        # function: create WCDMA cell and sector. 创建/添加WCDMA cell and sector
                """
        crn NodeBFunction=1,NodeBLocalCellGroup=1
        end
        crn NodeBFunction=1,NodeBLocalCellGroup=1,NodeBLocalCell=1
        localCellId <cell id>
        operatingBand 1
        uarfcnDl <arfcn>
        end
        crn NodeBFunction=1,NodeBLocalCellGroup=1,NodeBLocalCell=1,NodeBSectorCarrier=1
        numOfRxAntennas <rx>
        numOfTxAntennas <tx>
        sectorEquipmentFunctionRef NodeSupport=1,SectorEquipmentFunction=1
        end
        """,
}

activate_W_features = {
    "activate_W_features":
        # function: activate licenses if needed. 激活/打开license
        # CRITICAL: activate licenses if needed
        # Conversion: CXC4020051 for Mixed Mode Radio WCDMA (WCDMA), CXC4012016 for Mixed Mode Baseband WCDMA (WCDMA), CXC4020018 for 4Way Receiver Diversity (WCDMA)
                """
        set CXC4020051 featureState 1
        set CXC4012016 featureState 1
        set CXC4020018 featureState 1
        """,
}

create_G_router = {
    "create_G_router":
        # function: create router for GSM,创建GSM路由,添加GSM路由
                """
        crn Transport=1,VlanPort=gsm
        encapsulation EthernetPort=<TN>
        vlanId <vlan id>
        end
        crn ManagedElement=1,Transport=1,Router=gsm
        end
        crn ManagedElement=1,Transport=1,Router=gsm,InterfaceIPv4=gsm
        encapsulation Transport=1,VlanPort=gsm
        loopback false
        end
        crn ManagedElement=1,Transport=1,Router=gsm,InterfaceIPv4=gsm,AddressIPv4=1
        address <x.x.x.x>/24
        configurationMode 0
        end
        crn ManagedElement=1,Transport=1,Router=Iub,RouteTableIPv4Static=1
        end
        crn ManagedElement=1,Transport=1,Router=Iub,RouteTableIPv4Static=1,Dst=1
        dst 0.0.0.0/0
        end
        crn ManagedElement=1,Transport=1,Router=Iub,RouteTableIPv4Static=1,Dst=1,NextHop=1
        address <x.x.x.x>
        adminDistance 1
        discard false
        reference 
        end
        """,
}

create_G_sctp = {
    "create_G_sctp":
        # function: create sctp for GSM,创建GSM sctp,添加GSM sctp
                """
        crn Transport=1,SctpProfile=gsm
        end
        crn Transport=1,SctpEndpoint=gsm
        localIpAddress Transport=1,Router=gsm,InterfaceIPv4=gsm,AddressIPv4=1
        portNumber <number>
        sctpProfile SctpProfile=gsm
        end
        """,
}

create_G_BtsFunction = {
    "create_G_BtsFunction":
        # function: create GSM BtsFunction. 创建/添加GSM BtsFunction
                """
        crn BtsFunction=1
        end
        """,
}

create_G_cell = {
    "create_G_cell":
        # function: create GSM cell and sector. 创建/添加GSM cell and sector
                """
        crn BtsFunction=1,GsmSector=1
        end
        crn BtsFunction=1,GsmSector=1,AbisIp=1
        administrativeState 1
        bscBrokerIpAddress <Abis ip>
        ipv4Address Router=gsm,InterfaceIPv4=gsm,AddressIPv4=1
        end
        crn BtsFunction=1,GsmSector=1,Trx=0
        administrativeState 1
        arfcnMax <arfcn max>
        arfcnMin <arfcn min>
        configuredMaxTxPower <power>
        frequencyBand <band id>
        noOfRxAntennas <rx>
        noOfTxAntennas <tx>
        reservedMaxTxPower <power> 
        sectorEquipmentFunctionRef NodeSupport=1,SectorEquipmentFunction=1
        end
        """,
}

