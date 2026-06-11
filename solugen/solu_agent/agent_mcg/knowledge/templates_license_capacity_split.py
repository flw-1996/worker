LICENSE_CAPACITY_TEMPLATES_1 = {
    "capacity_licenses_1": 
        # function: capacity licenses information
        # Format: CapacityName, CapacityKey, FAJ, currLimit, Description
        """
### 5G NR Licenses
        NR5Plus5MHzSectorCarrier, CXC4012290, FAJ1214930, 65535, NR 5+5 MHz Sector Carrier (NR Low/Mid) (Number)
        NR25Plus25MHzSectorCarrier, CXC4012291, FAJ1214931, 100, NR 25+25 MHz Sector Carrier (NR High) (Number)
        NRFDDChannelBandwidth5MHz, CXC4012321, FAK1010153, 1000, NR FDD Channel Bandwidth 5 MHz (Radio HWAC) (Number)
        NRTDDChannelBandwidth5MHz, CXC4012322, FAK1010154, 1000, NR TDD Channel Bandwidth 5 MHz (Radio HWAC) (Number)
        NRAASFDDChannelBandwidth10MHz, CXC4012284, FAK1010151, 65535, NR AAS FDD Channel Bandwidth 10 MHz (Radio HWAC) (Number)
        NRAASTDDChannelBandwidth10MHz, CXC4012283, FAK1010149, 65535, NR AAS TDD Channel Bandwidth 10 MHz (Radio HWAC) (Number)
        NRChannelBandwidth50MHz, CXC4012304, FAK1010147, 200, NR mmWave Channel Bandwidth 50 MHz (Radio HWAC) (Number)
        EricssonRedCapBasCellCapacity, CXC4012801, FAJ1215726, 65535, Ericsson Reduced Capability Basic Cell Capacity (NR Low/Mid) (Cell)
        EricssonRedCapAdvCellCapacity, CXC4012802, FAJ1215727, 65535, Ericsson Reduced Capability Advanced Cell Capacity (NR Low/Mid) (Cell)
        EricssonRedCapMaxCellCapacity, CXC4012803, FAJ1215728, 65535, Ericsson Reduced Capability Maximum Cell Capacity (NR Low/Mid) (Cell)
        LteNrFddSpectrumSharingEnabler, CXC4012411, FAJ1215147, 65535, LTE-NR FDD Spectrum Sharing Enabler (NR Low/Mid) (Number)
        """,
}

LICENSE_CAPACITY_TEMPLATES_2 = {
    "capacity_licenses_2": 
        # function: capacity licenses information
        # Format: CapacityName, CapacityKey, FAJ, currLimit, Description
        """
### LTE Licenses
        5MHzSectorCarriers, CXC4011622, FAJ1213071, 576, Capacity 5MHz Sector Carriers (LTEFDD/TDD) (Nr of 5MHz Sector Carriers)
        ConnectedUsers, CXC4010608, FAJ1210485, 8000, Capacity Connected Users (LTEFDD/TDD) (Nr of Connected Users)
        DlBasebandCapacity, CXC4010623, FAJ1210544, 65535, Dl Baseband Capacity (LTEFDD/TDD) (Mbit/s)
        UlBasebandCapacity, CXC4010624, FAJ1210545, 65535, Ul Baseband Capacity (LTEFDD/TDD) (Mbit/s)
        DlPrbCapacity, CXC4011039, FAJ1210927, 3600, Dl Prb Capacity (LTEFDD/TDD) (Nr of PRBs)
        UlPrbCapacity, CXC4011040, FAJ1210928, 3600, Ul Prb Capacity (LTEFDD/TDD) (Nr of PRBs)
        ChannelBandwidth5MHz, CXC4010627, FAJ1210548, 18, Capacity ChannelBandwidth 5MHz (Radio HWAC) (Nr of 5000kHz licenses)
        ChannelBandwidth10MHz, CXC4010718, FAJ1210668, 18, Capacity ChannelBandwidth 10MHz (Radio HWAC) (Nr of 10000kHz licenses)
        ChannelBandwidth15MHz, CXC4010719, FAJ1210669, 18, Capacity ChannelBandwidth 15MHz (Radio HWAC) (Nr of 15000kHz licenses)
        ChannelBandwidth20MHz, CXC4010720, FAJ1210670, 42, Capacity ChannelBandwidth 20MHz (Radio HWAC) (Nr of 20000kHz licenses)
        LTEChannelBW5MHz, CXC4012367, FAK1010157, 96, LTE Channel Bandwidth 5 MHz (Radio HWAC) (Nr of 5MHz NON AAS HWACs)
        LTEAASFDDChannelBW10MHz, CXC4012217, FAK1010125, 36, LTE AAS FDD Channel Bandwidth 10 MHz (Radio HWAC) (Nr of 10MHz AAS FDD HWACs)
        LTEAASTDDChannelBW10MHz, CXC4012203, FAK1010118, 24, LTE AAS TDD Channel Bandwidth 10 MHz (Radio HWAC) (Nr of 10MHz AAS TDD HWACs)
        MultiUserMIMODownlink, CXC4012183, FAJ1214877, 100, Multiuser MIMO Downlink (LTETDD) (MU-MIMO layers)
        MultiUserMIMOUplink, CXC4012185, FAJ1214878, 100, Multiuser MIMO Uplink (LTETDD) (MU-MIMO layers)
        PIMCancellation, CXC4012387, FAK1010161, 24, PIMCcancellation (LTEFDD) (PimcCapacityLicense blocks)
        IoTCarrier, CXC4013000, FAJ1214719, 36, IoT Carrier (LTEIoT) (Nr of IoT allowable cells)
        """,
}

LICENSE_CAPACITY_TEMPLATES_3 = {
    "capacity_licenses_3": 
        # function: capacity licenses information
        # Format: CapacityName, CapacityKey, FAJ, currLimit, Description
        """
### Power Amplifier Licenses
        OutputPower20WTo40W, CXC4010625, FAK1010050, 72, Output power 20W to 40W (Radio HWAC)
        OutputPower40WTo60W, CXC4010626, FAK1010051, 72, Output power 40W to 60W (Radio HWAC)
        OutputPower60WTo80W, CXC4011161, FAK1010052, 72, Output Power 60W to 80W (Radio HWAC)
        OutputPower80WTo100W, CXC4011162, FAK1010053, 72, Output Power 80W to 100W (Radio HWAC)
        OutputPower100WTo120W, CXC4011182, FAK1010054, 72, Output Power 100W to 120W (Radio HWAC)
        OutputPower120WTo140W, CXC4011620, FAK1010055, 72, Output Power 120W to 140W (Radio HWAC)
        OutputPower140WTo160W, CXC4011621, FAK1010056, 72, Output Power 140W to 160W (Radio HWAC)
        Num180WPowerAmplifiers, CXC4012134, FAK1010100, 72, Output Power 160W to 180W (Radio HWAC)
        Num200WPowerAmplifiers, CXC4012135, FAK1010101, 72, Output Power 180W to 200W (Radio HWAC)
        Num220WPowerAmplifiers, CXC4012136, FAK1010102, 72, Output Power 200W to 220W (Radio HWAC)
        Num240WPowerAmplifiers, CXC4012137, FAK1010103, 72, Output Power 220W to 240W (Radio HWAC)
        OutputPower240WTo260W, CXC4012158, FAK1010104, 72, Output Power 240W to 260W (Radio HWAC)
        OutputPower260WTo280W, CXC4012159, FAK1010105, 72, Output Power 260W to 280W (Radio HWAC)
        OutputPower280WTo300W, CXC4012160, FAK1010106, 72, Output Power 280W to 300W (Radio HWAC)
        OutputPower300WTo320W, CXC4012161, FAK1010107, 72, Output Power 300W to 320W (Radio HWAC)
        OutputPower20WStep, CXC4012338, FAK1010155, 2160, OutputPower 20W Step (Radio HWAC) (Nr of 20W Licenses)
        """,
}

LICENSE_CAPACITY_TEMPLATES_4 = {
    "capacity_licenses_4": 
        # function: capacity licenses information
        # Format: CapacityName, CapacityKey, FAJ, currLimit, Description
        """
### WCDMA Licenses
        NumCarriers, CXC4021010, FAJ1211344, 9999, WCDMA Number of Cell Carriers HWAC (Radio HWAC)
        NumRbsCarriers, CXC4020106, FAJ1211010, 9999, WCDMA Cell Carriers (needed for HSDPA generation) (WCDMA)
        NumHsPdschCodes, CXC4021001, FAJ1212722, 15, Number of HSDPA Codes per cell. Restricted. GA: N/A (WCDMA)
        NumHsdpaUsers, CXC4021002, FAJ1212721, 128, Number of HSDPA Users per cell. Restricted. GA: N/A (WCDMA)
        NumEulUsers, CXC4021007, FAJ1212723, 128, Number of EUL users. Restricted. GA: N/A (WCDMA)
        ChannelElementDl, CXC4020046, FAK1010002, 1152, Channel Element Down Link HW Activation Code (WCDMA)
        ChannelElementUl, CXC4020009, FAK1010001, 1152, Channel Element Up Link HW Activation Code (WCDMA)
        RbsChannelElementsDownlink, CXC4010071/4003, FAJ121073, 9999, RBS Channel Elements Downlink (WCDMA)
        RbsChannelElementsUplink, CXC4010071/4002, FAJ121072, 9999, RBS Channel Elements Uplink (WCDMA)
        """,
}

LICENSE_CAPACITY_TEMPLATES_5 = {
    "capacity_licenses_5": 
        # function: capacity licenses information
        # Format: CapacityName, CapacityKey, FAJ, currLimit, Description
        """
### Hardware Utilization Licenses
        HwacBbAbwUM, CXC4012472, FAK-HUP, noLimit, HWAC BB ABW UM 60 Mhz (BB HWAC) (Hardware Utilization blocks)
        HwacBbCbwUM, CXC4012473, FAK-HUP, noLimit, HWAC BB CBW UM 60 Mhz (BB HWAC) (Hardware Utilization blocks)
        HwacBbLayerUM, CXC4012474, FAK-HUP, noLimit, HWAC BB Layer UM 6 Layer (BB HWAC) (Hardware Utilization blocks)
        HwacBbThroughputUM, CXC4012471, FAK-HUP, 596, HWAC BB Throughput UM 75 Mbps (BB HWAC) (Hardware Utilization blocks)
        """,
}

LICENSE_CAPACITY_TEMPLATES_6 = {
    "capacity_licenses_6": 
        # function: capacity licenses information
        # Format: CapacityName, CapacityKey, FAJ, currLimit, Description
        """
### Other Licenses
        ConfigurableVerticalBeamWidth, CXC4012285, FAK1010152, 72, VBW License (Radio HWAC)
        HighSpeedCodesHWAC, CXC4020047, FAK1010004, 90, High Speed Codes HW Activation Code (WCDMA)
        GSMCellCarrierTRXERS, CXC4012037, FAK1010076, 84, GSM Cell Carrier (TRX) ERS (Radio HWAC)
        GSMMCPAIntelligentPowerManagement, CXC4012021, FAJ1214577, 84, GSM MCPA Intelligent Power Management Baseband (GSM)
        """,
}

