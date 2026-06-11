# ==================== 转换后的独立字典 ====================

airan_external_accelerator_creation = {
    "airan_external_accelerator_creation":
        # 功能：创建AIRan实例并配置外部AI加速器连接
        # Function: Create AIRan instance with external AI accelerator configuration
                """
        cr GNBCUUPFunction=1,AIRan=<aiRanId|1>
        cr GNBCUUPFunction=1,AIRan=<aiRanId|1>,ExternalAIAccelerator=<accId|1>
        <gnbid|501435>
        mcc=<mcc|460>,mnc=<mnc|08>
        set GNBCUUPFunction=1,AIRan=<aiRanId|1>,ExternalAIAccelerator=<accId|1> ipv4Address <aiAccIpv4|192.168.100.100>
        set AIRan=<aiRanId|1>,ExternalAIAccelerator=<accId|1> profile5qiList <profile5qiList|4 6 7 8 9 70>
        """,
}

airan_local_ip_endpoint_setup = {
    "airan_local_ip_endpoint_setup":
        # 功能：为AIRan配置本地IP端点和网络接口
        # Function: Configure local IP endpoint and network interface for AIRan
                """
        cr GNBCUUPFunction=1,AIRan=<aiRanId|1>,LocalIpEndpoint=<localIpEpId|1>
        Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifName|LoopBack>,AddressIPv4=<addrName|LoopBack>
        """,
}

airan_gtpu_supervision_configuration = {
    "airan_gtpu_supervision_configuration":
        # 功能：配置AIRan的GTPU隧道监控和链路状态检测
        # Function: Configure GTPU tunnel supervision and link monitoring for AIRan
                """
        cr GNBCUUPFunction=1,AIRan=<aiRanId|1>,GtpuSupervisionProfile=<gtpuSupProfId|1>
        GNBCUUPFunction=1,AIRan=<aiRanId|1>,LocalIpEndpoint=<localIpEpId|1>
        """,
}

transport_network_infrastructure_setup = {
    "transport_network_infrastructure_setup":
        # 功能：配置RAN-AI传输网络基础设施（端口、VLAN、路由器）
        # Function: Setup RAN-AI transport network infrastructure (ports, VLAN, router)
                """
        cr FieldReplaceableUnit=<fruName|BPU-1>,TnPort=<tnPortName|TN_IDL_D>

        cr Transport=<transportId|1>,EthernetPort=<ethPortName|TN_IDL_D>
        Equipment=<equipmentId|1>,FieldReplaceableUnit=<fruName|BPU-1>,TnPort=<tnPortName|TN_IDL_D>
        set1 EthernetPort=<ethPortName|TN_IDL_D> autoNegEnable <autoNegEnable|false>
        set1 EthernetPort=<ethPortName|TN_IDL_D> admOperatingMode <admOperatingMode|9>

        cr Transport=<transportId|1>,VlanPort=<vlanPortName|RAN_AI>
        EthernetPort=<ethPortName|TN_IDL_D>
        <vlanId|31>

        deb Transport=<transportId|1>,EthernetPort=<ethPortName|TN_IDL_D>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>
        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifId|1>
        Transport=<transportId|1>,VlanPort=<vlanPortName|RAN_AI>
        <proxyArpOrFlag|false>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifId|1>,AddressIPv4=<addrId|1>
        <ifIpv4Cidr|192.168.2.1/30>
        <addrFlag|0>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifName|LoopBack>
        
        <loopbackFlag|true>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifName|LoopBack>,AddressIPv4=<addrName|LoopBack>
        <loopbackIpv4Cidr|192.168.100.102/32>
        <loopbackAddrFlag|0>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>
        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>,Dst=<dstId|1>
        <dstIpv4Cidr|192.168.100.100/32>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>,Dst=<dstId|1>,NextHop=<nhId|1>
        <nextHopIpv4|192.168.2.2>
        <nhFlag1|false>
        <isnull|>
        <nhMetricOrId|1>
        <nhFlag2|true>
        """,
}

airan_data_forwarding_activation = {
    "airan_data_forwarding_activation":
        # 功能：激活AIRan数据转发功能并启用GTPU回声检测
        # Function: Activate AIRan data forwarding and enable GTPU echo detection
                """
        set AIRan=<aiRanId|1> dataForwardingEnabled <dataForwardingEnabled|true>
        set GNBCUUPFunction=1,AIRan=<aiRanId|1>,GtpuSupervisionProfile=<gtpuSupProfId|1> gtpuEchoEnabled <gtpuEchoEnabled|1>
        set . rsrCellList <rsrCellList|1 2>
        """,
}

ai_accelerator_transport_network_setup = {
    "ai_accelerator_transport_network_setup":
        # 功能：配置AI加速器侧传输网络（端口、VLAN、路由器、静态路由）
        # Function: Setup AI accelerator transport network (ports, VLAN, router, static routes)
                """
        cr FieldReplaceableUnit=<fruName|DU>,TnPort=<tnPortName|TN_IDL_E>

        cr Transport=<transportId|1>,EthernetPort=<ethPortName|TN_IDL_E>
        Equipment=<equipmentId|1>,FieldReplaceableUnit=<fruName|DU>,TnPort=<tnPortName|TN_IDL_E>
        set1 EthernetPort=<ethPortName|TN_IDL_E> autoNegEnable <autoNegEnable|false>
        set1 EthernetPort=<ethPortName|TN_IDL_E> admOperatingMode <admOperatingMode|9>

        cr Transport=<transportId|1>,VlanPort=<vlanPortName1|RAN_AI_G3_1>
        Transport=<transportId|1>,EthernetPort=<ethPortName|TN_IDL_E>
        <vlanId1|30>

        cr Transport=<transportId|1>,VlanPort=<vlanPortName2|RAN_AI_G3_2>
        Transport=<transportId|1>,EthernetPort=<ethPortName|TN_IDL_E>
        <vlanId2|31>

        deb Transport=<transportId|1>,EthernetPort=<ethPortName|TN_IDL_E>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifId1|1>
        Transport=<transportId|1>,VlanPort=<vlanPortName1|RAN_AI_G3_1>
        <ifFlag1|false>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifId1|1>,AddressIPv4=<addrId1|1>
        <ifIpv4Cidr1|192.168.1.2/30>
        <addrFlag1|0>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifId2|2>
        Transport=<transportId|1>,VlanPort=<vlanPortName2|RAN_AI_G3_2>
        <ifFlag2|false>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifId2|2>,AddressIPv4=<addrId2|1>
        <ifIpv4Cidr2|192.168.2.2/30>
        <addrFlag2|0>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifName|LoopBack>
        <loopbackFlag|true>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifName|LoopBack>,AddressIPv4=<addrName|LoopBack>
        <loopbackIpv4Cidr|192.168.100.100/32>
        <loopbackAddrFlag|0>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>,Dst=<dstId1|1>
        <dstIpv4Cidr1|192.168.100.101/32>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>,Dst=<dstId1|1>,NextHop=<nhId1|1>
        <nextHopIpv4_1|192.168.1.1>
        <nhFlag1|false>
        <isnull|>
        <nhMetric1|1>
        <nhFlag1_2|true>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>,Dst=<dstId2|2>
        <dstIpv4Cidr2|192.168.100.102/32>

        cr Transport=<transportId|1>,Router=<routerName|RAN_AI>,RouteTableIPv4Static=<rtId|1>,Dst=<dstId2|2>,NextHop=<nhId2|1>
        <nextHopIpv4_2|192.168.2.1>
        <nhFlag2|false>
        <isnull|>
        <nhMetric2|1>
        <nhFlag2_2|true>
        """,
}

ai_accelerator_unit_ip_endpoint_creation = {
    "ai_accelerator_unit_ip_endpoint_creation":
        # 功能：创建AI加速器单元并配置本地IP端点连接
        # Function: Create AI accelerator unit with local IP endpoint configuration
                """
        cr GNBCUUPFunction=<gnbCuupFuncId|1>
        <gnbid|501435>
        mcc=<mcc|460>,mnc=<mnc|08>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>
        <gnbid|501435>
        mcc=<mcc|460>,mnc=<mnc|08>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,LocalIpEndpoint=<localIpEpId|1>
        Transport=<transportId|1>,Router=<routerName|RAN_AI>,InterfaceIPv4=<ifName|LoopBack>,AddressIPv4=<addrName|LoopBack>
        """,
}

ai_accelerator_nr_network_external_gnb_setup = {
    "ai_accelerator_nr_network_external_gnb_setup":
        # 功能：配置AI加速器NR网络并建立外部gNB节点连接
        # Function: Configure AI accelerator NR network and establish external gNB connections
                """
        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=<extGnbId1|1>
        <GnbId1|502230>
        mcc=<mcc|460>,mnc=<mnc|08>
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=<extGnbId1|1> ipv4Address <extGnbIpv4_1|192.168.100.101>
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=<extGnbId1|1> trafficTypePriDefinationRef AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=<extGnbId2|2>
        <GnbId2|501293>
        mcc=<mcc|460>,mnc=<mnc|08>
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=<extGnbId2|2> ipv4Address <extGnbIpv4_2|192.168.100.102>
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=<extGnbId2|2> trafficTypePriDefinationRef AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>
        """,
}

ai_accelerator_traffic_priority_definition = {
    "ai_accelerator_traffic_priority_definition":
        # 功能：配置AI加速器业务类型优先级定义和流量分类
        # Function: Configure AI accelerator traffic type priority definition and classification
                """
        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=1
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=1 profileTrafficType <profileTrafficType_1|1>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=2
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=2 profileTrafficType <profileTrafficType_2|2>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=3
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=3 profileTrafficType <profileTrafficType_3|3>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=4
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=4 profileTrafficType <profileTrafficType_4|4>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=5
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=5 profileTrafficType <profileTrafficType_5|5>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=6
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=6 profileTrafficType <profileTrafficType_6|6>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=7
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=7 profileTrafficType <profileTrafficType_7|7>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=8
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=8 profileTrafficType <profileTrafficType_8|8>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=9
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=9 profileTrafficType <profileTrafficType_9|9>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=10
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=10 profileTrafficType <profileTrafficType_10|10>

        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=11
        set GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,TrafficTypePriorityDefination=<ttPriDefId|1>,TITrafficType=11 profileTrafficType <profileTrafficType_11|11>
        """,
}

set_AIA_dfi_aid_dynamic_and_periodic = {
    "set_AIA_dfi_aid_dynamic_and_periodic":
        # function: set DFIaid parameters,配置DFI识别(动态+周期触发)
                """
        cr GNBCUUPFunction=<gnbCuupFuncId|1>,AIAcceleratorUnit=<aiAccUnitId|1>,DFIaid=<dfiAidId|1>
        set DFIaid=<dfiAidId|1> dfiAidStatisticalPeriod <dfiAidStatisticalPeriod|30>
        set DFIaid=<dfiAidId|1> dfiConfidenceThreshold <dfiConfidenceThreshold|90>
        set DFIaid=<dfiAidId|1> dfiHighPriorityServiceType <dfiHighPriorityServiceType|1536>
        set DFIaid=<dfiAidId|1> dfiOffByteThreshold <dfiOffByteThreshold|500>
        set DFIaid=<dfiAidId|1> dfiOffPctThreshold <dfiOffPctThreshold|30>
        set DFIaid=<dfiAidId|1> dfiOnByteThreshold <dfiOnByteThreshold|1000>
        set DFIaid=<dfiAidId|1> dfiOnPctThreshold <dfiOnPctThreshold|50>
        set DFIaid=<dfiAidId|1> dfiSwitchCondition <dfiSwitchCondition|3>
        set DFIaid=<dfiAidId|1> dfiSwitchDisableThreshold <dfiSwitchDisableThreshold|90>
        set DFIaid=<dfiAidId|1> dfiSwitchEnableThreshold <dfiSwitchEnableThreshold|70>
        set DFIaid=<dfiAidId|1> tdfiClose <tdfiClose|60>
        set DFIaid=<dfiAidId|1> tdfiMlResultPeriod <tdfiMlResultPeriod|35000>
        """,
}

verify_du_airan_and_transport = {
    "verify_du_airan_and_transport":
        # function: verify DU side AIRan/Transport,DU侧验证(AIRan/外置AI加速器/本地IP端点/路由与地址)
                """
        get GNBCUUPFunction=<gnbCuupFuncId|1>,AIRan=<aiRanId|1>
        get GNBCUUPFunction=<gnbCuupFuncId|1>,AIRan=<aiRanId|1>,ExternalAIAccelerator
        get GNBCUUPFunction=<gnbCuupFuncId|1>,AIRan=<aiRanId|1>,LocalIpEndpoint=<localIpEpId|1>
        lst router
        hgetm ^GNBCUUPFunction gNBId
        lget Router address
        """,
}

verify_du_to_box_forwarding = {
    "verify_du_to_box_forwarding":
        # function: verify DU forwarding to BOX,查看DU数据包是否转发给BOX
                """
        ppbridge-gtp-stats | egrep -i <keyword|box>
        """,
}

verify_detected_traffic_type = {
    "verify_detected_traffic_type":
        # function: verify detected traffic type logs,查看识别结果(detected_traffic_type)
                """
        ter | grep <keyword|"detected_traffic_type"> --color
        """,
}

verify_bbu_receive_stats_from_aia = {
    "verify_bbu_receive_stats_from_aia":
        # function: verify BBU receives stats (ping path hint),查看BBU是否收到结果统计
                """
        ppbridge-gtp-stats | egrep -i <keyword|box>
        """,
}

verify_ep_ai_accelerator_link = {
    "verify_ep_ai_accelerator_link":
        # function: verify EP_AIAcceleratorLink path,检查通路(EP_AIAcceleratorLink)
                """
        lget EP_AIAcceleratorLink
        """,
}

check_AIA_mom_and_links = {
    "check_AIA_mom_and_links":
        # function: check AIA MOM/ExternalGNB/LocalIpEndpoint,查看AIAccelerator MOM是否创建/外部gNB配置/本地IP端点(验证命令)
        # note: EP_AIAcceleratorLink会在LocalIpEndpoint和AIAcceleratorExternalGNB创建后自动生成
                """
        lpr AIAcceleratorUnit=<aiAccUnitId|1>
        get AIAcceleratorNRNetwork=<nrNetId|1>,AIAcceleratorExternalGNB=
        get AIAcceleratorUnit=<aiAccUnitId|1>,LocalIpEndpoint=<localIpEpId|1>
        """,
}

verify_box_receive_from_du = {
    "verify_box_receive_from_du":
        # function: verify BOX receives packets from DU,查看BOX是否收到DU转发的数据包
                """
        getcntrs -human | grep -i <keyword|"_du_">
        """,
}

