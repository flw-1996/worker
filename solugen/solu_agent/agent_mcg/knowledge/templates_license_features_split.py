LICENSE_CONFIG_TEMPLATES = {
    "config_license_features":
        # function: configure license features, featureState: 1=enable, 0=disable
        """
        set CXC4012034 featureState 1                          #ERAN License
        set CXC4011823 featureState 1                          #Virtual Routers
        set CXC4011915 featureState 1                          #Multiple Ethernet Ports
        set CXC4011838 featureState 1                          #10GE Port Capability
        set CXC4011476 featureState 1                          #Carrier Aggregation
        set CXC4011983 featureState 1                          #Inter-eNodeB Carrier Aggregation
        set CXC4011922 featureState 1                          #Carrier Aggregation FDD-TDD
        set CXC4011714 featureState 1                          #ThreeDlCarrierAggregation
        set CXC4011980 featureState 1                          #4CC DL Carrier Aggregation Extension
        set CXC4011559 featureState 1                          #Dynamic SCell Selection For Carrier Aggregation
        set CXC4012254 featureState 1                          #Basic AAS for FDD
        set CXC4012369 featureState 1                          #Digital Sectorization with AAS FDD
        set CXC4012791 featureState 1                          #Digital Sectorization Extension with AAS FDD
        set CXC4010319 featureState 1                          #Interference Rejection Combining
        set CXC4011264 featureState 1                          #Single Layer Beamforming Performance Package
        set CXC4011262 featureState 1                          #Dual Layer Beamforming Performance Package
        set CXC4011667 featureState 1                          #4x4 Quad Antenna Downlink
        set CXC4011427 featureState 0                          #4x2 Quad Antenna Downlink
        set CXC4010609 featureState 1                          #Dual-Antenna Downlink Performance Package
        set CXC4011056 featureState 1                          #Quad Antenna Uplink Performance Package
        set CXC4011254 featureState 1                          #Octal Antenna Uplink Performance Package
        set CXC4011840 featureState 1                          #TM9 8x2 Octal Antenna Downlink Performance Package
        set CXC4012198 featureState 1                          #TM9 8x4 Octal Antenna Downlink Performance Package
        set CXC4012212 featureState 1                          #TM9 Mode Switching
        set CXC4012493 featureState 1                          #Uplink Single-User MIMO
        set CXC4011946 featureState 1                          #64-QAM Uplink
        set CXC4012344 featureState 1                          #256-QAM uplink
        set CXC4011969 featureState 1                          #256-QAM Downlink
        set CXC4011913 featureState 1                          #Downlink Coordinated Multi-Point
        set CXC4011930 featureState 1                          #Activate FDD and TDD on Same eNodeB
        set CXC4011317 featureState 1                          #6 Cell Support
        set CXC4011356 featureState 1                          #7-12 Cell Support
        set CXC4011917 featureState 1                          #Support for 13-18 cells in single eNodeB
        set CXC4011242 featureState 0                          #Transmit Data Cloning
        """,
        "check_all_License_Status_info":
        # function: check all license status info in DU
        """
            invl
        """,  
        "check_Specific_License_Status_info":
        # function: check specific license info in DU, but need to input License number in CXC
        """
            get <CXCnumber|CXC4012344> featureState$|licenseState$
        """,  
}

LICENSE_FEATURE_TEMPLATES_1 = {
    "feature_licenses_1": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
EthernetSwitchingAdm:LinkAgg    CXC4040002    FAJ1211395      Ethernet Link Aggregation (TN)
EthernetSwitchingAdm:L2gp       CXC4040003    FAJ1211466      Layer 2 Gateway Port (CPP) (TN)
IpSec                           CXC4040004    FAJ1210804      IPSec (TN)
TrafficManagement               CXC4040005    FAJ1211823      Egress Traffic Shaping (TN)
Ipv6                            CXC4040006    FAJ1210858      IPv6 (TN)
Synchronization:ptpFreq         CXC4040007    FAJ1212021      PTP Slave for Frequency Synchronization (TN)
Synchronization:ptpTime         CXC4040008    FAJ1212022      PTP Slave for Time and Phase Synchronization (TN)
Ippm                            CXC4040009    FAJ1211791      Two-Way Active Measurement Protocol Responder (TN)
RealTimeSecLog                  CXC4040010    FAJ1213027      Real Time Security Event Logging (TN)
Synchronization:SyncEth         CXC4040011    FAJ1213024      Synchronous Ethernet (TN)
        """,
}

LICENSE_FEATURE_TEMPLATES_2 = {
    "feature_licenses_2": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
IpLicensing:IpFlowMonitoring    CXC4040013    FAJ1214161      IP Flow Monitoring (TN)
IpLicensing:EthernetOamService  CXC4040014    FAJ1214253      Ethernet OAM Service (TN)
Synchronization:AssistingTime   CXC4012104    FAJ1214728      AssistedTimeHoldover (TN)
Synchronization:MultipleGnss    CXC4040019    FAJ1214780      Multiple GNSS Support (TN)
16Qam                           CXC4020002    FAJ121903       HSDPA16qam (WCDMA)
256QamUl                        CXC4012344    FAJ1215031      256-QAM Uplink (LTEFDD/TDD)
256QamUlLowMidBand              CXC4012492    FAJ1215233      256-QAM Uplink Low/Mid-Band (NR Low/Mid)
4wayRxDiversity                 CXC4020018    FAJ1211351      4Way Receiver Diversity (WCDMA)
4x4FullInterferenceRejComb      CXC4012271    FAJ1214901      4x4 Full Interference Rejection Combining (LTEFDD/TDD)
64Qam                           CXC4020014    FAJ1211331      Support for 64 QAM (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_3 = {
    "feature_licenses_3": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
64QamMimo                       CXC4020034    FAJ1211483      64QAM and MIMO combination (WCDMA)
8x4OctAntDlPerfPkg              CXC4012568    FAJ1215360      8x4 Octal Antenna Downlink Performance Package (LTETDD)
AGPSControlPlaneLocationSupp    CXC4011067    FAJ1211792      A-GPS Control Plane Location Support (LTEFDD/TDD)
AGPSUserPlaneLocationSupp       CXC4010963    FAJ1210863      A-GPS User Plane Location Support (LTEFDD/TDD)
AIPoweredAdvancedCellSupervisi  CXC4012522    FAJ1215282      AI Powered Advanced Cell Supervision (LTEFDD/TDD)
AIPoweredDLLinkAdaptation       CXC4012505    FAJ1215247      AI Powered DL Link Adaptation (LTEFDD)
AIPoweredSrsAllocDlMUMIMO       CXC4012720    FAJ1215485      LTE AI Powered SRS Allocation for Downlink Multi-User MIMO (LTETDD)
ASGHBasedA/BTestingFramework    CXC4012356    FAJ1215049      ASGH-Based A/B Testing Framework (LTEFDD/TDD)
ASGHBasedPrescheduling          CXC4012200    FAJ1214797      ASGH-Based Prescheduling (LTEFDD/TDD)
ASGHBasedSpectralEfficiencyPkg  CXC4012546    FAJ1215315      ASGH-Based Spectral Efficiency Package (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_4 = {
    "feature_licenses_4": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
ASGHPerfPkg                     CXC4012199    FAJ1214796      ASGH Performance Package (LTEFDD/TDD)
ASGHSupportedIUA                CXC4012313    FAJ1214960      ASGH-Supported InstantUplinkAccess (LTEFDD)
AcceleratedIFLB                 CXC4012349    FAJ1215036      Accelerated Inter-Frequency Load Balancing (LTEFDD/TDD)
AdaptivePowerAdjustEirpLimit    CXC4012491    FAJ1215231      Adaptive Power Adjustment for EIRP Limit (NR Low/Mid)
AdaptiveRLCPollRetransmission   CXC4012018    FAJ1214570      Adaptive RLC Poll-Retransmission (LTEFDD/TDD)
AdaptiveSRBPriority             CXC4012780    FAJ1215800      Adaptive SRB Priority (NR Low/Mid)
AdditionalCeExtForEul           CXC4020103    FAJ1214613      Additional CE Extension for EUL (WCDMA)
AdmissionTriggeredOffload       CXC4011814    FAJ1213100      Admission Triggered Offload (LTEFDD/TDD)
AdvCellSup                      CXC4010320    FAJ1210781      AdvCellSup (LTEFDD/TDD)
AdvDlMultiUserMIMOMidBand       CXC4012590    FAJ1215398      Advanced Downlink Multi-User MIMO Mid-Band (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_5 = {
    "feature_licenses_5": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
AdvDlSingleUserMIMOMidBand      CXC4012510    FAJ1215262      Advanced Downlink Single-User MIMO Mid-Band (NR Low/Mid)
AdvRdsLocationSupportDeRan      CXC4012633    FAJ1215504      Advanced RDS Location Support for Dedicated RAN (NR Low/Mid/High)
AdvancedDiffForResourceFairSch  CXC4011967    FAJ1214415      Advanced Differentiation For Resource Fair Scheduling (LTEFDD/TDD)
AdvancedMLC                     CXC4012694    FAJ1215584      Advanced MLC (NR Low/Mid)
AdvancedSrAllocPaUsers          CXC4012281    FAJ1214881      Advanced SR Allocation for Privileged Access Users (LTEFDD/TDD)
AirIfLoadGenerator              CXC4010955    FAJ1210855      Air Interface Load Generator (LTEFDD/TDD)
AltErabEstablishmentSuccesRate  CXC4012678    FAJ1215627      Alternative E-RAB Establishment Success Rate (LTEFDD/TDD)
Anr                             CXC4010620    FAJ1210497      Anr (LTEFDD/TDD)
AntSystemMonitoring             CXC4011422    FAJ1213040      Antenna System Monitoring (LTEFDD/TDD)
ArpAwareScheduling              CXC4012053    FAJ1214637      ARP-Aware Scheduling (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_6 = {
    "feature_licenses_6": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
AtmoDuctInterferenceReduction   CXC4012256    FAJ1215065      Atmospheric Duct Interference Reduction (LTETDD)
AutoCellCapEstFunction          CXC4011373    FAJ1213031      Automated Cell Capacity Estimation (LTEFDD/TDD)
AutoRachRsAlloc                 CXC4011246    FAJ1212026      Automated RACH Root Sequence Allocation (LTEFDD/TDD)
AutoconfLteBroadcastSFs         CXC4012012    FAJ1214556      Autoconfiguration of LTE Broadcast Subframes (LTEFDD/TDD)
AutomRadioResPartitioning       CXC4012729    FAJ1215626      Automated Radio Resource Partitioning (NR Low/Mid)
AutomatedCarrierAggregation     CXC4012767    FAJ1215679      Automated Carrier Aggregation (NR Low/Mid/High)
AutomatedEnergySaver            CXC4012755    FAJ1215721      Automated Energy Saver (NR Low/Mid)
AutomatedMobilityOptimization   CXC4011376    FAJ1213035      Automated Mobility Optimization (LTEFDD/TDD)
AutomaticSCellManagement        CXC4012123    FAJ1214749      Automatic SCell Management (LTEFDD/TDD)
BalTddPatFutRailwayMobComSyst   CXC4012847    FAJ1215875      Balanced TDD Pattern For Future Railway Mobile Communication System (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_7 = {
    "feature_licenses_7": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
BalancedTddPatternForPr5G       CXC4012613    FAJ1215483      Balanced TDD Pattern for Private 5G (NR High)
BalancedTddPatternForPuRan      CXC4012612    FAJ1215484      Balanced TDD Pattern for Public RAN (NR High)
BasebandResourceCellPrio        CXC4012275    FAJ1214915      Baseband Resource Cell Prioritization (LTEFDD/TDD)
BasicAASForFDD                  CXC4012254    FAJ1214875      Basic AAS for FDD (LTEFDD)
BasicAASForTDD                  CXC4012257    FAJ1214882      Basic AAS for TDD (LTETDD)
BasicIntelligentConnectivity    CXC4012218    FAJ1214843      Basic Intelligent Connectivity (LTEFDD/TDD)
BnrIntraLteLM                   CXC4011370    FAJ1213028      Best Neighbor Relations for Intra-LTE Load Management (LTEFDD/TDD)
BnrIratOffload                  CXC4010512    FAJ1213065      Best Neighbor Relations for WCDMA IRAT Offload (LTEFDD/TDD)
CRSInterfReductUsingMBSFNSubfr  CXC4012246    FAJ1214864      CRS Interference Reduction using MBSFN Subframes (LTEFDD)
CapabilityAwareIdleModeControl  CXC4012371    FAJ1215073      Capability-Aware Idle Mode Control (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_8 = {
    "feature_licenses_8": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
CarrierAggrDlTrafficSteering    CXC4012496    FAJ1215237      Carrier Aggregation Downlink Traffic Steering (LTEFDD/TDD)
CarrierAggregation              CXC4011476    FAJ1213046      CarrierAggregation (LTEFDD/TDD)
CarrierAggregationAwareIFLB     CXC4011666    FAJ1213075      Carrier Aggregation-Aware IFLB (LTEFDD/TDD)
CarrierAggregationFddTdd        CXC4011922    FAJ1214252      Carrier Aggregation FDD-TDD (LTEFDD/TDD)
CatMAttachWithoutPdnConnection  CXC4012361    FAJ1215055      Category M Attach Without PDN Connection (LTEIoT)
CatMConnectionSuspendResume     CXC4012455    FAJ1215185      Category M Connection Suspend and Resume (LTEIoT)
CatMDynamicHarqAckDelay         CXC4012323    FAJ1214982      Category M Dynamic HARQ-ACK Delay (LTEIoT)
CatMDynamicResourceSharingLte   CXC4012359    FAJ1215052      Category M Dynamic Resource Sharing with LTE (LTEIoT)
CatMEnhRandomAccInPoorCoverage  CXC4012545    FAJ1215313      Category M Enhanced Random Access in Poor Coverage (LTEIoT)
CatMEnhancedMpdcchCapacity      CXC4012539    FAJ1215305      Category M Enhanced Mpdcch Capacity (LTEIoT)
        """,
}

LICENSE_FEATURE_TEMPLATES_9 = {
    "feature_licenses_9": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
CatMEnhancedPagingCapacity      CXC4012303    FAJ1214943      Category M Enhanced Paging Capacity (LTEIoT)
CatMEnhancedUplinkPeakRate      CXC4012302    FAJ1214942      Category M Enhanced Uplink Peak Rate (LTEIoT)
CatMExtendedAccessBarring       CXC4012340    FAJ1215019      Category M Extended Access Barring (LTEIoT)
CatMFlexibleNarrowband          CXC4012666    FAJ1215590      Category M Flexible Narrowband Support (LTEIoT)
CatMFlexiblePreambleSelection   CXC4012544    FAJ1215312      Category M Flexible Preamble Selection (LTEIoT)
CatMHarqAckBundling             CXC4012320    FAJ1214981      Category M HARQ-ACK Bundling (LTEIoT)
CatMLinkAdaptationAperiodicCqi  CXC4012319    FAJ1214980      Category M Link Adaptation with Aperiodic CQI (LTEIoT)
CatMLoadDistribution            CXC4012267    FAJ1214898      Category M Load Distribution (LTEIoT)
CatMMultipleNarrowbandSupport   CXC4012458    FAJ1215188      Category M Multiple Narrowband Support (LTEIoT)
CatMRelaxedMonitorForCellRes    CXC4012572    FAJ1215371      Category M Relaxed Monitoring for Cell Reselection (LTEIoT)
        """,
}

LICENSE_FEATURE_TEMPLATES_10 = {
    "feature_licenses_10": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
CatMReleaseAssistanceInd        CXC4012425    FAJ1215164      Category M Release Assistance Indicator (LTEIoT)
CategoryMAccess                 CXC4012082    FAJ1214658      Category M Access (LTEIoT)
CategoryMBasicVolte             CXC4012163    FAJ1214766      Category M Basic VoLTE (LTEFDD)
CategoryMConnectedModeMobility  CXC4012187    1/FAL1260323    Category M Connected Mode Mobility (LTEIoT)
CategoryMECIDLocationSupport    CXC4012289    FAJ1214932      Category M Enhanced Cell ID Location Support (LTEIoT)
CategoryMRandomAccessBackoff    CXC4012608    FAJ1215447      Category M Random Access Backoff (LTEIoT)
CatmFlexibleUplinkChannelAlloc  CXC4012318    FAJ1214979      Category M Flexible Uplink Channel Allocation (LTEIoT)
Cdma2000SessionContinuity       CXC4010614    FAJ1210491      CDMA2000 Session Continuity Coverage-Triggered (LTEFDD/TDD)
CeCapEul                        CXC4021014    FAJ1211883      Channel Element capacity for EUL Smartphones (WCDMA)
CeEfficiencyEul                 CXC4020075    FAJ1213214      Channel Element Efficiency for EUL (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_11 = {
    "feature_licenses_11": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
CeExtForEul                     CXC4020069    FAJ1212598      CE Extension for EUL (WCDMA)
CellLevelScheduler              CXC4012374    FAJ1215090      Cell-Level Scheduler (LTEFDD/TDD)
CellSleepMode                   CXC4011958    FAJ1214390      Cell Sleep Mode (LTEFDD/TDD)
CellSoftLock                    CXC4011378    FAJ1211817      Service Cell Soft Lock (LTEFDD/TDD)
CombinedCell                    CXC4011368    FAJ1213025      Combined Cell (LTEFDD/TDD)
CombinedCell                    CXC4020076    FAJ1213249      Combinded Cell (WCDMA)
ConfigurableCarrierBandwidth    CXC4020022    FAJ1211357      Configurable Carrier Bandwith (WCDMA)
ConfigurableDistrCounters       CXC4012258    FAJ1214883      Configurable Distribution Counters (LTEFDD/TDD)
ConfigurableScellPrio           CXC4012097    FAJ1214701      Configurable SCell Priority (LTEFDD/TDD)
ConnectedUsersOptimizationCA    CXC4012588    FAJ1215396      Connected Users Optimization for Carrier Aggregation (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_12 = {
    "feature_licenses_12": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
CoverageAdaptedLm               CXC4011698    FAJ1213077      Coverage-Adapted Load Management (LTEFDD/TDD)
CoverageCapacityOptimPDCCHBF    CXC4012589    FAJ1215397      Coverage- and Capacity-Optimized PDCCH Beamforming (NR Low/Mid)
CoverageForLowComplexityUE      CXC4012043    FAJ1214626      Coverage for Low Complexity UE (LTEFDD)
CoverageForReducedCapUE         CXC4012013    FAJ1214559      Coverage for Reduced Capability UE (LTEFDD)
CoverageOptUplinkschedulingHB   CXC4012586    FAJ1215387      Coverage-Optimized Uplink Scheduling High-Band (NR High)
CoverageOptimizedUlTxHighBand   CXC4012408    FAJ1215145      Coverage-Optimized Uplink Transmission High-Band (NR High)
CoverageTrigMobAtSetup          CXC4012407    FAJ1215144      Coverage-Triggered Mobility at Setup (LTEFDD/TDD)
Cpc                             CXC4020026    FAJ1211389      Enhanced uplink transmission, CPC (WCDMA)
CpriCompression                 CXC4012051    FAJ1214632      CPRI Compression (LTEFDD/TDD)
CpriCompressionWithBasebandR    CXC4012052    FAJ1214633      CPRI Compression with Baseband R (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_13 = {
    "feature_licenses_13": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
CqiPuschSinrPowerInTrace        CXC4011910    FAJ1214207      CQI and PUSCH SINR and Received Power in Traces (LTEFDD/TDD)
CrossDUCarrierAggregation       CXC4011700    FAJ1213080      Cross DU Carrier Aggregation (LTEFDD/TDD)
CsVoiceBatterySavings           CXC4020105    FAJ1214656      3G CS Voice Battery Savings. Restricted. GA: N/A (WCDMA)
Csasr                           CXC4020068    FAJ1212576      Cross-Sector Antenna Sharing Redundancy (CSASR) (WCDMA)
CsfbForLimitedDualRadioUe       CXC4010949    FAJ1210845      CS Fallback for Dual-Radio UEs (LTEFDD/TDD)
CsfbTo1xRtt                     CXC4011377    FAJ1213036      CS Fallback to CDMA 1X (LTEFDD/TDD)
CsfbToGeranUtran                CXC4010956    FAJ1210856      CS Fallback to GERAN and UTRAN (LTEFDD/TDD)
DMRSBasedDownlinkMultiUserMIMO  CXC4012602    FAJ1215428      DMRS-Based Downlink Multi-User MIMO (LTETDD)
DataAwareCAConfiguration        CXC4012383    FAJ1215116      Data-Aware Carrier Aggregation Configuration (LTEFDD/TDD)
DataAwareUplinkScheduling       CXC4012129    FAJ1214757      Data-Aware Uplink Scheduling (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_14 = {
    "feature_licenses_14": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
DbsAndSabe                      CXC4011064    FAJ1211789      Delay-Based Scheduling and Grant Estimation (LTEFDD/TDD)
DchEulBalancing                 CXC4020054    FAJ1211584      EUL DCH Load Balancing (WCDMA)
DelayTolerantReceiver           CXC4012238    FAJ1214853      Delay Tolerant Receiver (LTEFDD/TDD)
DeviceBasedFrequencyFiltering   CXC4012417    FAJ1215154      Device-Based Frequency Filtering (LTEFDD/TDD)
DftsOfdmWaveformUplink          CXC4012373    FAJ1215089      DFTS-OFDM Waveform in Uplink (NR Low/Mid)
DiagnSupForNonEricssonSFPMod    CXC4012423    FAJ1215161      DiagnSupForNonEricssonSFPMod (CAT)
DifferUlPowerControl            CXC4012089    FAJ1214680      Differential Uplink Power Control (LTEFDD/TDD)
DifferentiatedAdmissionControl  CXC4011062    FAJ1211787      Differentiated Admission Control (LTEFDD/TDD)
DifferentiatedUeHandling        CXC4011951    FAJ1214368      Differentiated UE Handling (LTEFDD/TDD)
DigitalSectorExtAASFDD          CXC4012791    FAJ1215804      Digital Sectorization Extension with AAS FDD (LTEFDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_15 = {
    "feature_licenses_15": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
DigitalSectorizationWithAASFDD  CXC4012369    FAJ1215066      Digital Sectorization with AAS FDD (LTEFDD)
DirInterferenceMitigation       CXC4012536    FAJ1215300      Directional Interference Mitigation (NR Low/Mid)
Dl256Qam                        CXC4011969    FAJ1214422      256-QAM Downlink (LTEFDD/TDD)
DlComp                          CXC4011913    FAJ1214223      Downlink Coordinated Multi-Point (LTEFDD/TDD)
DlDataAndDmrsMux                CXC4012558    FAJ1215336      Downlink Data and DMRS Multiplexing (NR Low/Mid)
DlFss                           CXC4011255    FAJ1212053      Downlink Frequency-Selective Scheduling (LTEFDD/TDD)
DlPowerBoostForInitialAccessHB  CXC4012598    FAJ1215424      Downlink Power Boost for Initial Access High-Band (NR High)
DlPowerControlEul               CXC4020020    FAJ1211345      Downlink Power Control for EUL (WCDMA)
DlRanAssistRateAdaptL4SDeRan    CXC4012711    FAJ1215665      Downlink RAN-Assisted Rate Adaptation with L4S for Dedicated RAN (NR Low/Mid/High)
DlRanAssistRateAdaptL4SPuRan    CXC4012710    FAJ1215664      Downlink RAN-Assisted Rate Adaptation with L4S for Public RAN (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_16 = {
    "feature_licenses_16": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
DlUserPlaneLatencyReduction     CXC4012326    FAJ1214994      Downlink User Plane Latency Reduction (LTEFDD/TDD)
DownlinkMultiUserMimoMidBand    CXC4012406    FAJ1215130      Downlink Multi-User MIMO Mid-Band (NR Low/Mid)
DownlinkThroughputTestIngNodeB  CXC4012489    FAJ1215227      Downlink Throughput Test in gNodeB (NR Low/Mid/High)
DownlinkTriggeredVolteMobility  CXC4012712    FAJ1215686      Downlink-Triggered VoLTE Mobility (LTEFDD/TDD)
Drx                             CXC4010912    FAJ1210801      Efficient DRX/DTX for Connected UE (LTEFDD/TDD)
DscpMappingOnArpQci             CXC4012382    FAJ1215098      DSCP Mapping Based on ARP and QCI (LTEFDD/TDD)
DualAntDlPerfPkg                CXC4010609    FAJ1210486      Dual-Antenna Downlink Performance Package (LTEFDD/TDD)
DualLayBeamfPerfPkg             CXC4011262    FAJ1213000      Dual Layer Beamforming Performance Package (LTEFDD/TDD)
DualLayerDownlinkMultiUserMIMO  CXC4012571    FAJ1215370      Dual-Layer Downlink Multi-User MIMO (LTETDD)
DualStackIub                    CXC4030037    FAJ1211311      ATM & IP dual stack support in RBS (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_17 = {
    "feature_licenses_17": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
DualTmaSupport                  CXC4020035    FAJ1211488      Dual TMA Support (WCDMA)
DynamicComponentCarrierMngmt    CXC4012353    FAJ1215045      Dynamic Component Carrier Management (NR High)
DynamicGbrAdmCtrl               CXC4011060    FAJ1211748      Dynamic GBR Admission Control (LTEFDD/TDD)
DynamicLoadControl              CXC4011713    FAJ1213083      Dynamic Load Control (LTEFDD/TDD)
DynamicPucch                    CXC4011955    FAJ1214377      Dynamic Pucch (LTEFDD/TDD)
DynamicQoSModification          CXC4011061    FAJ1211749      Dynamic QoS Modification (LTEFDD/TDD)
DynamicRABackoff                CXC4011937    FAJ1214299      Dynamic Random Access Backoff (LTEFDD/TDD)
DynamicScellSelection           CXC4011559    FAJ1213063      Dynamic SCell Selection For Carrier Aggregation (LTEFDD/TDD)
DynamicUeAdmCtrl                CXC4011940    FAJ1214301      Dynamic UE Admission Control (LTEFDD/TDD)
EcsCsfb                         CXC4011034    FAJ1210921      Emergency Call Handling for CS Fallback (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_18 = {
    "feature_licenses_18": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
ElasticRAN                      CXC4012034    FAJ1214608      Elastic RAN (LTEFDD/TDD)
ElasticRANUplinkComp            CXC4012241    FAJ1214856      Elastic RAN Uplink Coordinated Multi-Point Reception (LTEFDD/TDD)
EndcRanSlicing                  CXC4012599    FAJ1215425      EN-DC RAN Slicing (NR Low/Mid)
EndcTrigHoDuringConnModeMob     CXC4012504    FAJ1215243      EN-DC Triggered Handover during Connected Mode Mobility (LTEFDD/TDD)
EndcTriggeredHoDuringSetup      CXC4012381    FAJ1215097      EN-DC-Triggered Handover during Setup (LTEFDD/TDD)
EnergyOptimSymbolAllocation     CXC4012850    FAJ1215862      Energy-Optimized Symbol Allocation (NR Low/Mid)
EnergyOptimizedPowerAllocation  CXC4012811    FAJ1215805      Energy-Optimized Power Allocation (NR Low/Mid)
EnergyOptimizedSlotAllocation   CXC4012795    FAJ1215806      Energy-Optimized Slot Allocation (NR Low/Mid)
EnhCellIDControlPlaneLocSupp    CXC4011069    FAJ1211794      Enhanced Cell ID Control Plane Location Support (LTEFDD/TDD)
EnhCellIDUserPlaneLocSupp       CXC4010964    FAJ1210864      Enhanced Cell ID User Plane Location Support (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_19 = {
    "feature_licenses_19": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
EnhCellIdInTraces               CXC4011245    FAJ1212025      Enhanced Cell Id in Traces (LTEFDD/TDD)
EnhCsfbTo1xRtt                  CXC4011513    FAJ1213056      Enhanced CS Fallback to CDMA 1X (LTEFDD/TDD)
EnhUeDrx                        CXC4020055    FAJ1211592      Battery efficiency for high-speed FACH (WCDMA)
EnhanceDUACForPrivilegedAccess  CXC4012490    FAJ1215229      Enhanced Dynamic UE Admission Control for Privileged Access (LTEFDD/TDD)
EnhancedBFforTM9withAasFdd      CXC4012317    FAJ1214968      Enhanced Beamforming for TM9 with AAS FDD (LTEFDD)
EnhancedLayer2                  CXC4020013    FAJ1211328      Enhanced Layer2 (WCDMA)
EnhancedNrRestriction           CXC4012480    FAJ1215212      Enhanced NR Restriction (LTEFDD/TDD)
EnhancedPdcchLa                 CXC4011482    FAJ1213051      Enhanced PDCCH Link Adaptation (LTEFDD/TDD)
EnhancedPttAdmissionControl     CXC4012336    FAJ1215018      Enhanced PTT Admission Control (LTEFDD/TDD)
EnhancedUEPreemptionForPA       CXC4012630    FAJ1215490      Enhanced UE Preemption for Privileged Access (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_20 = {
    "feature_licenses_20": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
EnhancedUeQoSControlInUplink    CXC4012797    FAJ1215720      Enhanced UE QoS Control in Uplink (NR Low/Mid/High)
EnhancedUplinkIntroduction      CXC4020005    FAJ1211023      Enhanced Uplink Introduction Package (WCDMA)
EricssonInterferenceSensing     CXC4012692    FAJ1215611      Ericsson Interference Sensing. Restricted. GA: N/A (NR Low/Mid)
EricssonLeanCarrier             CXC4011984    FAJ1214471      Ericsson Lean Carrier (LTEFDD/TDD)
EricssonRedCapEDRXSectCarrier   CXC4012804    FAJ1215795      Ericsson Reduced Capability eDRX Sector Carrier (NR Low/Mid)
EricssonRedCapSectorCarrier     CXC4012800    FAJ1215681      Ericsson Reduced Capability Sector Carrier (NR Low/Mid)
Eul2msTti                       CXC4020011    FAJ1211317      Enhanced Uplink, 2ms TTI (WCDMA)
EulAdaptiveBler                 CXC4020104    FAJ1214630      EUL Adaptive BLER (WCDMA)
EulDynRot                       CXC4020057    FAJ1211615      EUL Dynamic RoT Control (WCDMA)
EulFach                         CXC4020064    FAJ1211652      Enhanced Uplink for FACH (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_21 = {
    "feature_licenses_21": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
EulForLargeRbsConfig            CXC4020042    FAJ1211518      EUL for large RBS configurations (WCDMA)
EulLowLatencyPresched           CXC4020086    FAJ1213941      Low Latency Pre-Scheduling for EUL (WCDMA)
EulMc                           CXC4020037    FAJ1211491      EUL Multi-Carrier (WCDMA)
EulTdScheduling                 CXC4020039    FAJ1211503      EUL TD Scheduling (WCDMA)
EvolvedLoadBasedDistrAtRelease  CXC4012397    FAJ1215128      Evolved Load-Based Distribution at Release (LTEFDD/TDD)
EvolvedUplinkFreqSelScheduling  CXC4012316    FAJ1214966      Evolved Uplink Frequency-Selective Scheduling (LTEFDD/TDD)
ExtendedPropagDelaySupHighBand  CXC4012509    FAJ1215259      Extended Propagation Delay Support High-Band (NR High)
ExtendedTransportBlockSize      CXC4012262    FAJ1214892      NB-IoT Extended Transport Block Size (LTEIoT)
FAL1260420                      CXC4012270    FAL1260420      L1bpInterfaceTestLicense (NR)
FDpchSrbOnHsdpa                 CXC4020025    FAJ1211481      Fractional DPCH and SRB on HS (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_22 = {
    "feature_licenses_22": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
FddTddSameENodeB                CXC4011930    FAJ1214274      FDD and TDD on Same eNodeB (LTEFDD/TDD)
FeicicX2Assistance              CXC4011712    FAJ1213082      Feicic With X2 Assistance (LTEFDD/TDD)
FiveDlCarrierAggregation        CXC4011981    FAJ1214467      5CC DL Carrier Aggregation Extension (LTEFDD/TDD)
FlexiblePDCCHMonitoring         CXC4012775    FAJ1215782      Flexible PDCCH Monitoring (NR Low/Mid)
FlexibleQos                     CXC4012050    FAJ1214628      Flexible QoS (LTEFDD/TDD)
FourDlCarrierAggregation        CXC4011980    FAJ1214466      4CC DL Carrier Aggregation Extension (LTEFDD/TDD)
FronthaulSharing                CXC4012482    FAJ1215213      Fronthaul Sharing (NR High)
GlobalSCellEvaluation           CXC4012111    FAJ1214734      Global SCell Evaluation for Carrier Aggregation (LTEFDD/TDD)
Grake                           CXC4020016    FAJ1211333      Advanced Receivers, Generalised RAKE. Restricted. GA: N/A (WCDMA)
GsmSessionContinuity            CXC4010618    FAJ1210495      GERAN Session Continuity Coverage-Triggered (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_23 = {
    "feature_licenses_23": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
HiddenParameterAccess           CXC4012188    FAJ1214785      Hidden Parameter Access (LTEFDD/TDD)
HighCapacityMultiUserMIMO       CXC4012390    FAJ1215122      High Capacity Multi-User MIMO (LTETDD)
HighPowerUE                     CXC4012157    FAJ1214762      High Power UE (LTEFDD/TDD)
HighPrioPreschedulingForDedRan  CXC4012734    FAJ1215692      High-Priority Uplink Prescheduling High-Band for Dedicated RAN (NR High)
HighPrioPreschedulingForPuRan   CXC4012733    FAJ1215691      High-Priority Uplink Prescheduling High-Band for Public RAN (NR High)
HighResTimAdvMacroPositioning   CXC4012769    FAJ1215768      High Resolution Timing Advance for Macro Positioning (NR Low/Mid)
HighSpeedUE                     CXC4011256    FAJ1212054      High speed UE (LTEFDD/TDD)
HoOscCtrlUE                     CXC4011157    FAJ1211885      HoOscCtrlUE (LTEFDD/TDD)
HsAdaptiveBler                  CXC4020098    FAJ1214397      HSDPA Adaptive BLER (WCDMA)
HsAqmCongCtrl                   CXC4020058    FAJ1211664      AQMbasedCongestionControlforHSDPA (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_24 = {
    "feature_licenses_24": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
HsFach                          CXC4020043    FAJ1211537      High-speed downlink for FACH (WCDMA)
HsOlpc                          CXC4020074    FAJ1212883      Smartphone Retainability for Heterogeneous Networks. Restricted. GA: N/A (WCDMA)
Hsdpa3Mc                        CXC4020082    FAJ1213909      HSDPA Multi-Carrier 3 Carriers (WCDMA)
HsdpaDb3Mc                      CXC4020083    FAJ1213920      Dual-Band HSDPA Multi-Carrier 3 Carriers. Restricted. GA: N/A (WCDMA)
HsdpaDbMc                       CXC4020036    FAJ1211490      Dual-Band HSDPA Multi-Carrier (WCDMA)
HsdpaDynamicCodeAllocation      CXC4020001    FAJ121967       DynHSPDSCHCodeAllocation (WCDMA)
HsdpaFlexibleScheduler          CXC4020003    FAJ121968       FlexibleScheduler (WCDMA)
HsdpaImprovedLinkAdaptation     CXC4020023    FAJ1211358      Improved HSDPA Link Adaptation (WCDMA)
HsdpaIncrementalRedundancy      CXC4020008    FAJ1211058      HSDPA INCREMENT REDUNDANCY (WCDMA)
HsdpaMc                         CXC4020029    FAJ1211441      Multi Carrier (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_25 = {
    "feature_licenses_25": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
HsdpaMcInactCtrl                CXC4020032    FAJ1211445      Multi Carrier Inactivity Control (WCDMA)
HsdpaMcInterDuSched             CXC4020072    FAJ1212709      HSDPA MC Inter DU Joint Scheduling (WCDMA)
HsdpaMcMimo                     CXC4020038    FAJ1211492      HSDPA Multi-Carrier with MIMO (WCDMA)
HsdpaMinBitRate                 CXC4020028    FAJ1211439      Minimum Bit Rate HSDPA scheduling (WCDMA)
HsdpaMixedModePowerSharing      CXC4020102    FAJ1214609      Mixed Mode Dynamic Power Sharing (WCDMA)
HsdpaPowerSharing               CXC4020079    FAJ1213698      HSDPA Dynamic Power Sharing (WCDMA)
HsdpaRbrQosProfiling            CXC4020053    FAJ1211515      HSDPA RBR QoS Profiling (WCDMA)
ICB7.5                          CXC4012526    FAJ1215290      Internal Channel Bandwidth 7.5MHz (LTEFDD)
IEEE1588BoundaryClock           CXC4040018    FAJ1214755      IEEE 1588 Boundary Clock (TN)
IFLBActivationThreshold         CXC4011554    FAJ1213058      IFLB Activation Threshold (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_26 = {
    "feature_licenses_26": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
IdcForUplinkCarrierAggregation  CXC4012264    FAJ1214894      IDC for Uplink Carrier Aggregation (LTEFDD/TDD)
IdleModeExtendedDrx             CXC4012079    FAJ1214655      Idle Mode Extended DRX (LTEFDD/TDD)
ImprovedLayer2                  CXC4020041    FAJ1211516      Improved layer 2 (WCDMA)
InactTrigPUCCHRelAtHighLoad     CXC4011941    FAJ1214302      Inactivity-Triggered PUCCH Release at High Load (LTEFDD/TDD)
IncomingNrIratHandover          CXC4012385    FAJ1215118      Incoming NR IRAT Handover (LTEFDD/TDD)
IncrNumHsCodes                  CXC4020040    FAJ1211513      Increased HSDPA code capacity on HS-TX (WCDMA)
IncreasedCellCarrierSupport     CXC4020084    FAJ1213928      Inceased Cell Carrier Support for DUW. Restricted. GA: N/A (WCDMA)
IncreasedHsCodeCap              CXC4020073    FAJ1212870      Traffic-aware dynamic HSDPA code allocation (WCDMA)
InstantDl256QamActivation       CXC4012454    FAJ1215183      Instant Downlink 256-QAM Activation (LTEFDD/TDD)
InstantUplinkAccess             CXC4012209    FAJ1214831      Instant uplink access with skip tx uplink padding (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_27 = {
    "feature_licenses_27": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
IntSuppAllBearers               CXC4020065    FAJ1212370      Interference Suppression for all Bearers (WCDMA)
IntSuppEul10ms                  CXC4020070    FAJ1212671      Interference Suppression for EUL 10 ms (WCDMA)
IntelligentPowerEmissionCntrl   CXC4012486    FAJ1215224      Intelligent Power Emission Control (LTEFDD/TDD)
InterENBCarrierAggregation      CXC4011983    FAJ1214469      Inter-eNodeB Carrier Aggregation (LTEFDD/TDD)
InterENBUplinkComp              CXC4012102    FAJ1214714      Inter eNodeB Uplink Coordinated Multi-Point Reception (LTEFDD/TDD)
InterFreqSessionContinuity      CXC4010770    FAJ1210797      Inter-Frequency Session Continuity Coverage-Triggered (LTEFDD/TDD)
InterFrequencyLoadBalancing     CXC4011319    FAJ1213009      Inter-Frequency Load Balancing (LTEFDD/TDD)
InterFrequencyLteHandover       CXC4010974    FAJ1210877      Coverage-Triggered Inter-Frequency Handover (LTEFDD/TDD)
InterFrequencyOTDOA             CXC4011804    FAJ1213090      Inter-Frequency OTDOA (LTEFDD/TDD)
InterFrequencyOffload           CXC4011557    FAJ1213061      Inter-Frequency Offload (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_28 = {
    "feature_licenses_28": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
InterRatOffloadToUtran          CXC4011478    FAJ1213048      InterRatOffloadToUtran (LTEFDD/TDD)
InterVendorCapAwareImc          CXC4012422    FAJ1215160      Inter-Vendor Capability-Aware Idle Mode Control (LTEFDD/TDD)
InterVendorEndcTrigHoDurSetup   CXC4012495    FAJ1215236      Inter-Vendor EN-DC-Triggered Handover during Setup (LTEFDD/TDD)
InterVendorLoadBalancing        CXC4012308    FAJ1214946      Inter Vendor Load Balancing (LTEFDD/TDD)
InterferenceRejCombForAASFDD    CXC4012286    FAJ1214919      Interference Rejection Combining for AAS FDD (LTEFDD)
InterferenceSuppression         CXC4020061    FAJ1211714      Interference Suppression (WCDMA)
Internal1                       CXC4011613    FAJ1213069      Internal 1 (LTEFDD/TDD)
Internal3                       CXC4012096    FAJ1214700      Internal 3 (LTETDD)
Internal5                       CXC4012201    FAJ1214798      Internal 5 (LTEFDD/TDD)
InternalMce                     CXC4011555    FAJ1213059      Internal MCE (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_29 = {
    "feature_licenses_29": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
IntraLTEInterModeHandover       CXC4011443    FAJ1213042      Intra-LTE Inter-Mode Handover (LTEFDD/TDD)
IntraLteHoDataFwd               CXC4010613    FAJ1210490      Data Forwarding at Intra-LTE Handover (LTEFDD/TDD)
Irc                             CXC4010319    FAJ1210780      Interference  Rejection Combining (LTEFDD/TDD)
LMTPortDisabling                CXC4012363    FAJ1215058      LMT Port Disabling (Common)
LTE-NRDLAggregation             CXC4012273    FAJ1214912      LTE - NR DownLink Aggregation (NR Low/Mid/High)
LTE-NRUplinkAggregation         CXC4012375    FAJ1215091      LTE-NR Uplink Aggregation (NR Low/Mid/High)
LTEBroadcast                    CXC4011365    FAJ1213021      LTE Broadcast (LTEFDD/TDD)
LTESecInitiatedUEMeasurements   CXC4012594    FAJ1215403      LTE Security-Initiated UE Measurements (LTEFDD/TDD)
LTEServTrigOutgoingNrIratMobil  CXC4012747    FAJ1215744      LTE Service-Triggered Outgoing NR IRAT Mobility (LTEFDD/TDD)
LTEdelayedMobRobustCallSetup    CXC4012835    FAJ1215850      LTE Delayed Mobility for Robust Call Setup (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_30 = {
    "feature_licenses_30": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
LatencyPrioritizedScheduling    CXC4012787    FAJ1215786      Latency-Prioritized Scheduling. Restricted. GA: Restricted (NR Low/Mid)
LatencyPrioritizedSchedulingTc  CXC4012788    FAJ1215798      Latency-Prioritized Scheduling for Time-Critical Communication for Public RAN. Restricted. GA: Restricted (NR Low/Mid)
LatencyPrioritizedSchedulingTc  CXC4012789    FAJ1215799      Latency-Prioritized Scheduling for Time-Critical Communication for Dedicated RAN. Restricted. GA: Restricted (NR Low/Mid)
LimitedUplinkAwareIFLB          CXC4011966    FAJ1214406      Limited Uplink Aware IFLB (LTEFDD/TDD)
LinkAdapForLowTargetBlerDeRan   CXC4012699    FAJ1215667      Link Adaptation for Low Target Bler for Dedicated RAN (NR Low/Mid/High)
LinkAdapForLowTargetBlerPuRan   CXC4012698    FAJ1215666      Link Adaptation for Low Target Bler for Public RAN (NR Low/Mid/High)
LinkAdapWithLowSeCqiTableDeRan  CXC4012685    FAJ1215644      Link Adaptation with Low Spectral Efficiency CQI Table for Dedicated RAN (NR Low/Mid/High)
LinkAdapWithLowSeMcsTableDeRan  CXC4012684    FAJ1215643      Link Adaptation with Low Spectral Efficiency MCS Table for Dedicated RAN (NR Low/Mid/High)
LinkAdapWithLowSeMcsTablePuRan  CXC4012683    FAJ1215642      Link Adaptation with Low Spectral Efficiency MCS Table for Public RAN (NR Low/Mid/High)
LinkAdaptationForUrllcPriv5G    CXC4012557    FAJ1215335      Link Adaptation for URLLC Private 5G (NR High)
        """,
}

LICENSE_FEATURE_TEMPLATES_31 = {
    "feature_licenses_31": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
LinkAdaptationForUrllcPuRan     CXC4012524    FAJ1215287      Link Adaptation for URLLC Public RAN (NR High)
LoadAutomRadioResPartitioning   CXC4012798    FAJ1215809      Load-Based Automated Radio Resource Partitioning (NR Low/Mid)
LoadBasedAccessBarring          CXC4011807    FAJ1213093      Load-Based Access Barring (LTEFDD/TDD)
LoadBasedCASCellHandling        CXC4012296    FAJ1214939      Load-Based CA SCell Handling (LTEFDD/TDD)
LoadBasedDistributionAtRelease  CXC4011944    FAJ1214338      Load-Based Distribution at Release (LTEFDD/TDD)
LowEnergySchedulerSolution      CXC4012101    FAJ1214708      Low Energy Scheduler Solution (LTEFDD/TDD)
LowLatencyMobilityDedicatedRan  CXC4012785    FAJ1215785      Low Latency Mobility Dedicated Ran (NR Low/Mid)
LowLatencyMobilityPublicRan     CXC4012784    FAJ1215784      Low Latency Mobility Public Ran (NR Low/Mid)
LppaBasedOtdoaSupport           CXC4011481    FAJ1213050      Lppa-based OTDOA Support (LTEFDD/TDD)
LppaEcid                        CXC4011372    FAJ1213030      LPPa-based E-CID Support (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_32 = {
    "feature_licenses_32": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
LshSupportLicense               CXC4012527    FAJ1215292      Lsh Support License (CAT)
LsmEcs                          CXC4011055    FAJ1211743      Limited Service Mode Emergency Call Support (LTEFDD/TDD)
LteAiPoweredMimoSleepMode       CXC4012533    FAJ1215296      LTE AI Powered MIMO Sleep Mode (LTEFDD/TDD)
LteAiPoweredSCellSelection      CXC4012525    FAJ1215288      LTE AI Powered SCell Selection (LTEFDD/TDD)
LteAlignedBalTddPaternMBDeRan   CXC4012758    FAJ1215650      LTE-Aligned Balanced TDD Pattern Mid-Band for Dedicated RAN (NR Low/Mid)
LteAlignedBalTddPaternMBPuRan   CXC4012757    FAJ1215649      LTE-Aligned Balanced TDD Pattern Mid-Band for Public RAN (NR Low/Mid)
LteConnectionSuspendResume      CXC4012456    FAJ1215186      LTE Connection Suspend and Resume (LTEFDD/TDD)
LteDecoupledDlAndUlPdcchLA      CXC4012732    FAJ1215716      LTE Decoupled Downlink and Uplink PDCCH Link Adaptation (LTEFDD/TDD)
LteEmCallHandlWithNrStandalone  CXC4012578    FAJ1215375      LTE Emergency Call Handling with NR Standalone (LTEFDD/TDD)
LteEnhIntFreqLoadManagForHpa    CXC4012748    FAJ1215746      LTE Enhanced Inter-Frequency Load Management for High-Priority Users (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_33 = {
    "feature_licenses_33": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
LteFlexPowerBoostForInitAccess  CXC4012752    FAJ1215747      LTE Flexible Power Boost for Initial Access (LTEFDD/TDD)
LteInterFHoHighPrio             CXC4012704    FAJ1215682      LTE Inter-Frequency Handover to Higher Priority (LTEFDD/TDD)
LteLoadBaseUplRetrThr           CXC4012687    FAJ1215641      LTE Load-Based Uplink RLC Retransmission Threshold (LTEFDD/TDD)
LteNrFddEssPolicyBasedBiasing   CXC4012543    FAJ1215309      LTE-NR FDD Spectrum Sharing with Policy-based Biasing (NR Low/Mid)
LteNrFddSSQosAwareRelResAlloc   CXC4012617    FAJ1215473      LTE-NR FDD Spectrum Sharing with QoS-Aware Relative Resource Allocation (NR Low/Mid)
LteNrFddSSTunableNrSubframes    CXC4012595    FAJ1215406      LTE-NR FDD Spectrum Sharing with Tunable NR Subframes (NR Low/Mid)
LteNrFddSSWithDlDataAndDmrsMux  CXC4012554    FAJ1215333      LTE-NR FDD Spectrum Sharing with Downlink Data and DMRS Multiplexing (NR Low/Mid)
LteNrFddSSWithDualOuterLoopLa   CXC4012583    FAJ1215382      LTE-NR FDD Spectrum Sharing with Dual Outer Loop Link Adaptation (NR Low/Mid)
LteNrFddSSWithRMLteSyncSigPbch  CXC4012581    FAJ1215378      LTE-NR FDD Spectrum Sharing with Rate Matching around LTE Synchronization Signal and PBCH (NR Low/Mid)
LteNrFddSpectSharDynaSlotAggr   CXC4012693    FAJ1215660      LTE-NR FDD Spectrum Sharing with Dynamic Slot Aggregation (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_34 = {
    "feature_licenses_34": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
LteNrFddSpectrSharingWithCatM   CXC4012537    FAJ1215301      LTE-NR FDD Spectrum Sharing with Category M (NR Low/Mid)
LteNrFddSpectrSharingWithNBIoT  CXC4012540    FAJ1215306      LTE-NR FDD Spectrum Sharing with NB-IoT (NR Low/Mid)
LteNrFddSpectrumSharingNrSA     CXC4012507    FAJ1215257      LTE-NR FDD Spectrum Sharing with NR Standalone (NR Low/Mid)
LteNrFddSpectrumSharingWithFCB  CXC4012528    FAJ1215228      LTE-NR FDD Spectrum Sharing with Flexible Channel Bandwidth (NR Low/Mid)
MIEnabledMobility               CXC4012297    FAJ1214940      Machine Intelligence Enabled Mobility (LTEFDD/TDD)
MIMOSleepMode                   CXC4011808    FAJ1213094      MIMO Sleep Mode (LTEFDD/TDD)
MacroPositioningInfoInTraces    CXC4012771    FAJ1215770      Macro Positioning Information in Traces (NR Low/Mid)
MassiveMIMOLowBand              CXC4012502    FAJ1215241      Massive MIMO Low-Band (NR Low/Mid)
MassiveMIMOMidBand              CXC4012272    FAJ1214911      Massive MIMO Mid-Band (NR Low/Mid)
MassiveMIMOSleepMode            CXC4012378    FAJ1215094      NR Massive MIMO Sleep Mode (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_35 = {
    "feature_licenses_35": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
MaximumCellRange                CXC4010967    FAJ1210869      Maximum Cell Range (LTEFDD/TDD)
MaximumCellRangeBeyond100Km     CXC4012393    FAJ1215124      Maximum Cell Range Beyond 100km (LTEFDD)
MbmsIubEfficiency               CXC4020015    FAJ1211029      MBMS Iub Efficiency (WCDMA)
MbmsMultiCarrier                CXC4011558    FAJ1213062      MBMS Multi-Carrier Support (LTEFDD/TDD)
MeasBasedCsfbTargetSelection    CXC4011664    FAJ1213073      Measurement-Based CSFB Target Selection (LTEFDD/TDD)
MeasBasedSCellSelection         CXC4011812    FAJ1213098      MeasBasedSCellSelection (LTEFDD/TDD)
MicroSleepTx                    CXC4011803    FAJ1213089      Micro Sleep Tx (LTEFDD/TDD)
Mimo                            CXC4020012    FAJ1211318      2*2 MIMO (WCDMA)
MinimizationOfDriveTests        CXC4011999    FAJ1214518      MinimizationOfDriveTests (LTEFDD/TDD)
MissionCriticalPushToTalk       CXC4012287    FAJ1214929      Mission-Critical Push-to-Talk (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_36 = {
    "feature_licenses_36": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
MixedMode                       CXC4020051    FAJ1211553      Mixed Mode Radio WCDMA (WCDMA)
MixedModeBasebandLte            CXC4012015    FAJ1214565      Mixed Mode Baseband LTE (LTEFDD/TDD)
MixedModeRadioLte               CXC4011018    FAJ1210906      Mixed Mode Radio LTE (LTEFDD/TDD)
MixedTddPattSupDlCarrierAggre   CXC4012796    FAJ1215808      Mixed TDD Pattern Support for DL Carrier Aggregation (NR Low/Mid)
MmeOverloadControl              CXC4011811    FAJ1213097      MME Overload Control (LTEFDD/TDD)
MobCtrlAtPoorCov                CXC4011345    FAJ1213013      Mobility Control at Poor Coverage (LTEFDD/TDD)
MobilityToCSGCell               CXC4012014    FAJ1214560      Mobility To CSG Cell (LTEFDD/TDD)
MultiClusteredPusch             CXC4011982    FAJ1214468      Multi Clustered PUSCH (LTEFDD/TDD)
MultiErabsPerUser               CXC4010723    FAJ1210549      Multiple Radio Bearers per User (LTEFDD/TDD)
MultiFreqBand                   CXC4011485    FAJ1213054      Multiple Frequency Band Indicators (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_37 = {
    "feature_licenses_37": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
MultiLayerServTriMobility       CXC4011815    FAJ1214124      Multi-Layer Service-Triggered Mobility (LTEFDD/TDD)
MultiSectorPerRadio             CXC4011802    FAJ1213088      Multi Sector Per Radio (LTEFDD/TDD)
MultiSectorPerRadio             CXC4020090    FAJ1214160      Multi-Sector Per Radio (WCDMA)
MultiTargetRrcConnReest         CXC4011366    FAJ1213023      Multi-Target RRC Connection Re-Establishment (LTEFDD/TDD)
MultipleNonAnchorCarriers       CXC4012263    FAJ1214893      NB-IoT Non-Anchor Carrier Support (LTEIoT)
NBIoTOptimizedCarrierConfigura  CXC4012719    FAJ1215630      NB-IoT Optimized Carrier Configuration (LTEIoT)
NBIotDownlinkInterferenceRando  CXC4012508    FAJ1215258      NB-IoT Downlink Interference Randomization (LTEIoT)
NGeCallSuppForEmergencyCalls    CXC4012569    FAJ1215362      NG eCall Support for Emergency Calls (LTEFDD/TDD)
NR8CCDLCarrierAggregationHB     CXC4012315    FAJ1214964      NR 8CC Downlink Carrier Aggregation High-Band (NR High)
NRAdaptiveUplinkGrantSize       CXC4012745    FAJ1215729      NR Adaptive Uplink Grant Size (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_38 = {
    "feature_licenses_38": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NRFlexibleCellShapingHighband   CXC4012605    FAJ1215441      Flexible Cell Shaping of SectorCarrier (NR High)
NRLargeBandwidthSupportLowBand  CXC4012671    FAJ1215588      NR Large Bandwidth Support Low-Band (NR Low/Mid)
NRULCarrierAggregationHB        CXC4012376    FAJ1215092      NR Uplink Carrier Aggregation High-Band (NR High)
NS05AdditionalMaxPwrReductSup   CXC4012119    FAJ1214745      NS 05 Additional Maximum Power Reduction Support (LTEFDD)
NarrowbandIoTAccess             CXC4012081    FAJ1214657      NB-IoT Access (LTEIoT)
NbIotAccessBarring              CXC4012488    FAJ1215226      NB-IoT Access Barring (LTEIoT)
NbIotAdmissionControl           CXC4012452    FAJ1215180      NB-IoT Admission Control (LTEIoT)
NbIotDynamicRaBackoff           CXC4012451    FAJ1215169      Nb-Iot Dynamic Random Access Backoff (LTEIoT)
NbIotECIDLocationSupport        CXC4012366    FAJ1215061      NB-IoT Enhanced Cell ID Location Support (LTEIoT)
NbIotExtendedCellRange          CXC4012405    FAJ1215129      NB-IoT Extended Cell Range (LTEIoT)
        """,
}

LICENSE_FEATURE_TEMPLATES_39 = {
    "feature_licenses_39": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NbIotLoadDistribution           CXC4012266    FAJ1214897      NB-IoT Load Distribution (LTEIoT)
NbIotOptimizedUePowerControl    CXC4012566    FAJ1215350      NB-IoT Optimized UE Power Control (LTEIoT)
NbIotRaResponseMultiplexing     CXC4012641    FAJ1215517      NB-IoT Random Access Response Multiplexing (LTEIoT)
NbIotRelaxedMonitorForCellRes   CXC4012576    FAJ1215373      NB-IoT Relaxed Monitoring for Cell Reselection (LTEIoT)
NbIotReleaseAssistanceInd       CXC4012418    FAJ1215156      NB-IoT Release Assistance Indicator (LTEIoT)
NbIotTwoHarqProcesses           CXC4012516    FAJ1215266      NB-IoT Two HARQ Processes (LTEIoT)
NbIotWithIrc                    CXC4012384    FAJ1215117      NB-IoT with IRC (LTEIoT)
Nbiot100kmCoverage              CXC4012253    1/FAL1260377    NB-IoT 100km Coverage (LTEIoT)
NbiotMultipleNonAnchorCarriers  CXC4012413    FAJ1215150      NB-IoT Multiple Non-Anchor Carriers (LTEIoT)
Nbir                            CXC4020081    FAJ1213908      Narrowband Interference Rejection (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_40 = {
    "feature_licenses_40": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NetworkAssistedCrsIc            CXC4012002    FAJ1214519      Network-Assisted CRS Interference Cancellation (LTEFDD)
NonPlannedPCIRange              CXC4011810    FAJ1213096      Non-planned PCI Range (LTEFDD/TDD)
Nr256QamDlHighBand              CXC4012618    FAJ1215476      NR 256-QAM Downlink High-Band (NR High)
Nr3CcDlCarrierAggregation       CXC4012600    FAJ1215426      NR 3CC DL Carrier Aggregation (NR Low/Mid)
Nr4CcDlCarrierAggregation       CXC4012650    FAJ1215518      NR 4CC DL Carrier Aggregation (NR Low/Mid)
Nr5CcDlCarrierAggregation       CXC4012682    FAJ1215639      NR 5CC DL Carrier Aggregation (NR Low/Mid)
Nr6CcDlCarrierAggregation       CXC4012761    FAJ1215753      NR 6CC DL Carrier Aggregation (NR Low/Mid)
Nr9CcDlCarrierAggregationHB     CXC4012664    FAJ1215581      NR 9CC DL Carrier Aggregation High-Band (NR High)
NrAcsiTriggerHandling           CXC4012762    FAJ1215758      NR Aperiodic CSI Trigger Handling (NR Low/Mid)
NrAdvancedUeLocationSupport     CXC4012681    FAJ1215628      NR Advanced UE Location Support (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_41 = {
    "feature_licenses_41": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrAutoCellLockAtOamConnOutage   CXC4012742    FAJ1215695      NR Automatic Cell Lock at OAM Connection Outage (NR Low/Mid)
NrCaDataSteering                CXC4012703    FAJ1215683      NR Carrier Aggregation Data Steering (NR Low/Mid)
NrCaSchedOptimForExtScells      CXC4012737    FAJ1215722      NR Carrier Aggregation Scheduling Optimization for External SCells (NR Low/Mid)
NrClosedLoopPowerControlLMB     CXC4012673    FAJ1215587      NR Closed-Loop Power Control Low/Mid-Band (NR Low/Mid)
NrCombinedCell                  CXC4012652    FAJ1215554      NR Combined Cell (NR Low/Mid)
NrConfigurableMaxUeThroughput   CXC4012611    FAJ1215477      NR Configurable Maximum UE Throughput (NR Low/Mid)
NrCovTrigNrSessionContinuity    CXC4012324    FAJ1214983      NR Coverage-Triggered NR Session Continuity (LTEFDD/TDD)
NrCustomDlChannelBandwidthMB    CXC4012812    FAJ1215829      NR Custom Downlink Channel Bandwidth Mid-Band (NR Mid)
NrDataAwareMobility             CXC4012736    FAJ1215696      NR Data Aware Mobility (NR Low/Mid)
NrDelayControlledScheduling     CXC4012713    FAJ1215582      NR Delay-Controlled Scheduling (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_42 = {
    "feature_licenses_42": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrDlCarrierAggrForCoverageExt   CXC4012478    FAJ1215202      NR DL Carrier Aggregation for Coverage Extension (NR Low/Mid/High)
NrDlCarrierAggregation          CXC4012477    FAJ1215201      NR DL Carrier Aggregation (NR Low/Mid)
NrDlDataAndHandoverSameTti      CXC4012813    FAJ1215830      NR Downlink Data and Handover in the Same TTI (NR Low/Mid)
NrDlDataAndPdcchMux             CXC4012668    FAJ1215594      NR Downlink Data and PDCCH Multiplexing (NR Low/Mid)
NrDlOnlyCellSupportForCa        CXC4012777    FAJ1215783      NR Downlink-Only Cell Support for Carrier Aggregation (NR Low/Mid)
NrDynamicPowerOptimizer         CXC4012607    FAJ1215443      NR Dynamic Power Optimizer (NR Low/Mid)
NrDynamicSlotAggregationVoNR    CXC4012621    FAJ1215471      NR Dynamic Slot Aggregation for VoNR (NR Low/Mid)
NrEmergencyProcedures           CXC4012534    FAJ1215298      NR Emergency Procedures (NR Low/Mid)
NrEnhancedSlicingObservability  CXC4012731    FAJ1215717      Nr Enhanced Slicing Observability (NR Low/Mid/High)
NrFlexibleCellShapingLMB        CXC4012756    FAJ1215725      NR Flexible Cell Shaping Low/Mid-Band (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_43 = {
    "feature_licenses_43": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrFlexibleDlRsrcAllctnTypeLMB   CXC4012772    FAJ1215743      NR Flexible Downlink Resource Allocation Type Low/Mid-Band (NR Low/Mid)
NrIncIratHoUeIncompleteNrCap    CXC4012858                    NR Incoming IRAT Handover for UEs with Incomplete NR Capability
NrIntMitigationDlSched          CXC4012810    FAJ1215825      NR Interference Mitigation for Downlink Scheduling (NR Low/Mid)
NrLimSerModeEmergCallSupport    CXC4012538    FAJ1215302      NR Limited Service Mode Emergency Call Support (NR Low/Mid)
NrMassiveMimoEcoMode            CXC4012740    FAJ1215724      NR Massive MIMO Eco Mode (NR Low/Mid)
NrMinimizationOfDriveTests      CXC4012564    FAJ1215348      NR Minimization of Drive Tests (NR Low/Mid/High)
NrNrDualConnectivity            CXC4012582    FAJ1215380      NR-NR Dual Connectivity (NR Low/Mid)
NrPmEventDecodingSchemas        CXC4012722    FAJ1215698      Nr Pm Event Decoding Schemas (NR Low/Mid/High)
NrPmInitiatedUeMeasurements     CXC4012517    FAJ1215269      NR PM Initiated UE Measurements (NR Low/Mid)
NrPredictiveGrantSrAdaptation   CXC4012723    FAJ1215697      NR Predictive Grant with SR Adaptation (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_44 = {
    "feature_licenses_44": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrPrototypingFramework          CXC4012679    FAJ1215613      NR Prototyping Framework (NR Low/Mid)
NrQosAwareDownlinkCa            CXC4012658    FAJ1215571      NrQosAwareDownlinkCa (NR Low/Mid)
NrQosAwareUlThroughputObs       CXC4012728    FAJ1215709      NR QoS-Aware Uplink Throughput Observability (NR Low/Mid)
NrQosProfileModification        CXC4012622    FAJ1215503      NR QoS Profile Modification (NR Low/Mid)
NrRadioResourcePartitioning     CXC4012559    FAJ1215337      NR Radio Resource Partitioning (NR Low/Mid)
NrRateControlledScheduling      CXC4012659    FAJ1215481      NR Rate-Controlled Scheduling (NR Low/Mid)
NrReducedUeBandwidthSupport     CXC4012606    FAJ1215442      NR Reduced UE Bandwidth Support (NR Low/Mid)
NrRelativePriorityScheduling    CXC4012531    FAJ1215293      NR Relative Priority Scheduling (NR Low/Mid)
NrRemoteInterferenceManagement  CXC4012635    FAJ1215514      NR Remote Interference Management (NR Low/Mid)
NrRestrictedDriveTest           CXC4012565    FAJ1215349      NR Restricted Drive Test (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_45 = {
    "feature_licenses_45": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrRobustHeaderComprForVoice     CXC4012592    FAJ1215400      NR Robust Header Compression for Voice (NR Low/Mid)
NrSecurityInitiatedUeMeas       CXC4012725    FAJ1215527      NR Security-Initiated UE Measurements (NR Low/Mid/High)
NrServAdaptiveLinkAdaptation    CXC4012637    FAJ1215513      NR Service-Adaptive Link Adaptation (NR Low/Mid)
NrServAdaptiveUserPlaneProf     CXC4012688    FAJ1215640      NR Service-Adaptive User Plane Profile (NR Low/Mid/High)
NrServiceAdaptiveDrx            CXC4012548    FAJ1215325      NR Service-Adaptive DRX (NR Low/Mid)
NrServiceAdaptiveInactivTimer   CXC4012549    FAJ1215326      NR Service-Adaptive Inactivity Timer (NR Low/Mid)
NrServiceAdaptivePrescheduling  CXC4012547    FAJ1215324      NR Service-Adaptive Prescheduling (NR Low/Mid)
NrServiceAdaptiveRlcPollRetx    CXC4012638    FAJ1215528      NR Service-Adaptive RLC Poll Retransmission (NR Low/Mid)
NrServiceAdaptiveSrPeriodicity  CXC4012680    FAJ1215595      NR Service-Adaptive SR Periodicity (NR Low/Mid/High)
NrServiceAdmissionControl       CXC4012764    FAJ1215693      NR Service Admission Control (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_46 = {
    "feature_licenses_46": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrSlotSpecificDlLinkAdaptation  CXC4012619    FAJ1215475      NR Slot-Specific Downlink Link Adaptation (NR Low/Mid)
NrSmallCellTrafficSteering      CXC4012774    FAJ1215778      NR Small Cell Traffic Steering (NR Low/Mid)
NrSrsCapacityBoostMidBand       CXC4012790    FAJ1215803      NR SRS Capacity Boost Mid-Band (NR Low/Mid)
NrSsbSlotChange                 CXC4012674    FAJ1215619      NR SSB Slot Change (NR Low/Mid)
NrSsbTimeShiftMidBand           CXC4012634    FAJ1215510      NR SSB Time Shift Mid-Band (NR Low/Mid)
NrStandaloneHBMultiplePCellSup  CXC4012706    FAJ1215684      NR Standalone High-Band with Multiple PCell Support (NR High)
NrStandaloneHighBandForFWA      CXC4012677    FAJ1215592      NR Standalone High-Band for Fixed Wireless Access (NR High)
NrSwitchedUlThroughputBoost     CXC4012786    FAJ1215772      NR Switched Uplink for Throughput Boost (NR Low/Mid)
NrUeAssistedPrecodingOpt        CXC4012610    FAJ1215465      NR UE-Assisted Precoding Optimization (NR Low/Mid)
NrUeCoverageMeasurements        CXC4012724    FAJ1215565      NR UE Coverage Measurements (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_47 = {
    "feature_licenses_47": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
NrUeGroupCustomClassifier       CXC4012701    FAJ1215677      NR UE Group Custom Classifier (NR Low/Mid/High)
NrUeThroughputBooster           CXC4012503    FAJ1215242      NR UE Throughput Booster (LTEFDD/TDD)
NrUlCarrierAggregation          CXC4012690    FAJ1215583      NR Uplink Carrier Aggregation (NR Low/Mid)
NrUnifiedAccessControl          CXC4012705    FAJ1215609      NR Unified Access Control (NR Low/Mid/High)
NrUnifiedAccessControlMCS       CXC4012707    FAJ1215678      NR Unified Access Control for Mission-Critical Services (NR Low/Mid/High)
NrVirtualPacketProcessing       CXC4012348    FAJ1215035      NR Virtual Packet Processing (NR Low/Mid/High)
ONAPInterface                   CXC4012274    FAJ1214913      ONAP Compliant Interface. Restricted. GA: Restricted (Common)
OSPFv2                          CXC4011649    FAJ1214727      OSPFv2 (TN)
OTDOAControlPlaneLocationSupp   CXC4011068    FAJ1211793      OTDOA Control Plane Location Support (LTEFDD/TDD)
OctAntUlPerfPkg                 CXC4011254    FAJ2212052      Octal Antenna Uplink Performance Package (LTETDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_48 = {
    "feature_licenses_48": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
OpenRadioController             CXC4012389    FAJ1215121      Open Radio Controller (Common)
OperatorDefinedQci              CXC4011163    FAJ1211892      Operator Defined QCI (LTEFDD/TDD)
OptRrcConnectionReleaseCtrl     CXC4012485    FAJ1215223      Optimized RRC Connection Release Control (LTEFDD/TDD)
OptimizedPDCCH                  CXC4012563    FAJ1215344      Optimized PDCCH (LTEFDD/TDD)
OptimizedUEDistributionForEndc  CXC4012691    FAJ1215657      Optimized UE Distribution for EN-DC (LTEFDD/TDD)
OptimizedULPeakThroughputHB     CXC4012535    FAJ1215299      Optimized UL Peak Throughput HB (NR High)
OptimizedVoLTEAccessAtHighLoad  CXC4012368    FAJ1215062      Optimized VoLTE Access at High Load (LTEFDD/TDD)
OtdoaPrsManagement              CXC4011716    FAJ1213086      PRS Management OTDOA (LTEFDD/TDD)
OtdoaSupl                       CXC4010962    FAJ1210862      OTDOA Support in SUPL environment (LTEFDD/TDD)
OutgoingNrIratHandover          CXC4012580    FAJ1215377      Outgoing NR IRAT Handover (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_49 = {
    "feature_licenses_49": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
OverTheAirSync                  CXC4012518    FAJ1215270      OverTheAirAssistedTimeHoldover (NR Low/Mid)
OverlaidCellDetection           CXC4011699    FAJ1213078      Overlaid Cell Detection (LTEFDD/TDD)
PHICHGroupSpreading             CXC4011813    FAJ1213099      PHICH Group Spreading (LTEFDD/TDD)
PLMNSpecificAccessBarring       CXC4012278    FAJ1214916      PLMN-Specific Access Barring (LTEFDD/TDD)
PacketCapture                   CXC4012131    FAJ1214759      Packet Capture (TN)
Pci                             CXC4011183    FAJ1211898      Pci (LTEFDD/TDD)
PdcchCapacityBoost              CXC4012817    FAJ1215822      PDCCH Capacity Boost. Restricted. GA: N/A (NR Low/Mid)
PdcchPowerBoost                 CXC4011515    FAJ1213057      PDCCH Power Boost (LTEFDD/TDD)
PerHarqProcessGrant             CXC4020030    FAJ1211443      EUL Single HARQ process scheduling (WCDMA)
PeriodicMeasMacroPositioning    CXC4012768    FAJ1215767      Periodic Measurements for Macro Positioning (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_50 = {
    "feature_licenses_50": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
PeriodicUeMeasurements          CXC4012763    FAJ1215748      Periodic UE Measurements (NR Low/Mid)
Pfs                             CXC4011033    FAJ1210920      Minimum Rate Proportional Fair Scheduler (LTEFDD/TDD)
PimDetectionInRadio             CXC4012265    FAJ1214896      PIM Detection in Radio (LTEFDD)
PimMitigation                   CXC4012280    FAJ1214918      PIM Mitigation (LTEFDD)
PlmnIdList                      CXC4012815                    Plmn Id List
PmInitiatedUeMeasurements       CXC4010717    FAJ1210667      PmInitiatedUeMeasurements (LTEFDD/TDD)
PortScanningDetAndLog           CXC4012661    FAJ1215579      Port Scanning Detection and Logging (LTEFDD/TDD)
PositioningUeWithoutPduSession  CXC4012806    FAJ1215821      Positioning of UEs without PDU Session. Restricted. GA: Restricted (NR Low/Mid)
PrachEnhancementsLow-Band       CXC4012424    FAJ1215163      PRACH Enhancements Low-Band (NR Low/Mid)
PrachEnhancementsMid-Band       CXC4012347    FAJ1215034      PRACH Enhancements Mid-Band (NR Low/Mid)
        """,
}

LICENSE_FEATURE_TEMPLATES_51 = {
    "feature_licenses_51": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
Prescheduling                   CXC4011715    FAJ1213085      Prescheduling in UL (LTEFDD/TDD)
PrioCallQueueHighLoad           CXC4012457    FAJ1215187      Prioritized Call Queuing at High Load (LTEFDD/TDD)
PrioOfVolteInAccessBarring      CXC4011942    FAJ1214329      Prioritization of VoLTE in Access Barring (LTEFDD/TDD)
PrioritizedMTAccessAtHighLoad   CXC4012561    FAJ1215342      Prioritized Mobile Terminating Access at High Load (LTEFDD/TDD)
PrioritizedSrScheduling         CXC4011938    FAJ1214300      Prioritized SR Scheduling (LTEFDD/TDD)
PriorityBasedAdmissionControl   CXC4012593    FAJ1215402      Priority-Based Admission Control (NR Low/Mid/High)
PriorityControlledScheduling    CXC4012475    FAJ1215192      Priority Controlled Scheduling (NR Low/Mid)
PriorityPaging                  CXC4011711    FAJ1213081      Priority Paging (LTEFDD/TDD)
PrivAccessAdmissionBalancing    CXC4012311    FAJ1214947      Privileged Access Admission Balancing (LTEFDD/TDD)
ProgressiveAccessBarring        CXC4012120    FAJ1214746      Progressive Access Barring (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_52 = {
    "feature_licenses_52": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
ProgressiveBarringForSpecAC     CXC4012279    FAJ1214917      Progressive Barring For Special Access Classes (LTEFDD/TDD)
PsCellChangeToHigherPriority    CXC4012555    FAJ1215334      PSCell Change to Higher Priority (NR Low/Mid/High)
PshoBasedCsfbToUtran            CXC4011663    FAJ1213072      PSHO-Based CS Fallback to UTRAN (LTEFDD/TDD)
PsiCoverage                     CXC4011842    FAJ1214186      PSI coverage (Common)
PsiCoverage                     CXC4020060    FAJ1211679      Psi Coverage (WCDMA)
PucchOverdimensioning           CXC4010980    FAJ1210883      Pucch OverDimensioning (LTEFDD/TDD)
Pws                             CXC4011252    FAJ1212050      Public Warning System (LTEFDD/TDD)
QosAwareScheduler               CXC4010959    FAJ1210859      QoS-Aware Scheduler (LTEFDD/TDD)
QuadAntDlPerfPkg                CXC4011427    FAJ1213041      4x2 Quad Antenna Downlink (LTEFDD/TDD)
QuadAntDlPerfPkg4x4             CXC4011667    FAJ1213076      4x4 Quad Antenna Downlink (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_53 = {
    "feature_licenses_53": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
QuadAntUlPerfPkg                CXC4011056    FAJ1211744      Quad Antenna Uplink Performance Package (LTEFDD/TDD)
RANGrandMaster                  CXC4011710    FAJ1214249      RAN Grand Master (TN)
RDSLocationSupport              CXC4012211    FAJ1214833      RDS Location Support (LTEFDD/TDD)
RIB-TimeMonitoring              CXC4012388    FAJ1215119      Radio Interface-Based Time Monitoring (NR Low/Mid)
RadioDotSystemNr                CXC4012342    FAJ1215022      Radio Dot System NR (NR Low/Mid)
RanSlicingFramework             CXC4012379    FAJ1215095      RAN Slicing Framework (NR Low/Mid/High)
RateShaping                     CXC4011057    FAJ1211745      End-User Bitrate Shaping (LTEFDD/TDD)
RbsEventStreamer                CXC4010856    FAJ1210760      RbsEventStreamer (LTEFDD/TDD)
RbsMpLoadSharing                CXC4020063    FAJ1212119      RBS MP Load sharing (WCDMA)
RedirectWithNacc                CXC4010973    FAJ1210876      Redirect with System Information (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_54 = {
    "feature_licenses_54": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
ReducedConnectionSetupTime      CXC4012412    FAJ1215149      Reduced Connection Setup Time (LTEFDD/TDD)
RelInactiveUeAtHighLoadHo       CXC4011939    FAJ1214296      Release Inactive UE at High Load Handover (LTEFDD/TDD)
ResourceOptimizedUlScheduling   CXC4012261    FAJ1214888      Resource-Optimized Uplink Scheduling (LTEFDD/TDD)
ResourcePartitioning            CXC4012019    FAJ1214571      Resource Partitioning (LTEFDD/TDD)
RestrictedDriveTest             CXC4012162    FAJ1214769      Restricted Drive Test (LTEFDD/TDD)
RetCascading                    CXC4020031    FAJ1211462      Cascading of AISG RET Antenna (WCDMA)
RlcUm                           CXC4010961    FAJ1210861      RLC in Unacknowledged Mode (LTEFDD/TDD)
RobustSRVCCHandoverAtCallSetup  CXC4012240    FAJ1214855      Robust SRVCC Handover at Call Setup (LTEFDD/TDD)
RobustUlLinkAdaptationForVolte  CXC4012721    FAJ1215699      Robust Ul Link Adaptation For Volte (LTEFDD/TDD)
Rohc                            CXC4010990    FAJ1210892      Robust Header Compression (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_55 = {
    "feature_licenses_55": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
Rps                             CXC4011251    FAJ1212037      Relative Priority Scheduling (LTEFDD/TDD)
RrcInactiveState                CXC4012550    FAJ1215328      RRC inactive state (NR Low/Mid)
RrcReleaseOutOfCoverageUeDeRan  CXC4012834    FAJ1215860      RRC Release of Out-Of-Coverage UEs for Dedicated RAN (NR Low/Mid)
RttPositioning                  CXC4020010    FAJ121436       RTT Positioning (WCDMA)
S1HoDataFwd                     CXC4011075    FAJ1211800      Packet Forwarding at S1 Handover (LTEFDD/TDD)
SIB9TimeInfoBroadcastDeRan      CXC4012727    FAJ1215690      NR SIB9 Time Information Broadcast Dedicated RAN (NR Low/Mid)
SIB9TimeInfoBroadcastPuRan      CXC4012726    FAJ1215689      NR SIB9 Time Information Broadcast Public RAN (NR Low/Mid)
SRVCCtoCDMA1X                   CXC4011665    FAJ1213074      SRVCC Handover to CDMA 1X (LTEFDD/TDD)
SRVCCtoGERAN                    CXC4011346    FAJ1213014      SRVCC Handover to GERAN (LTEFDD/TDD)
SUPPLEMENTARYDLONLYCELL         CXC4011567    FAJ1213068      SUPPLEMENTARY DL ONLY CELL (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_56 = {
    "feature_licenses_56": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
SdlCarrierAggregationInLaa      CXC4012020    FAJ1214573      Supplemental Downlink with License-Assisted Access (LTEFDD)
ServAdaptSrPeriodicityHBDeRan   CXC4012718    FAJ1215688      Service-Adaptive SR Periodicity High-Band for Dedicated RAN (NR High)
ServAdaptSrPeriodicityHBPuRan   CXC4012717    FAJ1215687      Service-Adaptive SR Periodicity High-Band for Public RAN (NR High)
ServOrPrioTriggeredIFHo         CXC4011736    FAJ1213087      Service or Priority-Triggered Inter-Frequency Handover (LTEFDD/TDD)
ServiceAdaptiveAdmPreemption    CXC4012765    FAJ1215773      Service Adaptive Admission and Preemption (NR Low/Mid/High)
ServiceAdaptiveUplinkUserPlane  CXC4012776    FAJ1215775      Service-Adaptive Uplink User Plane Profile. Restricted. GA: Restricted (NR Low/Mid/High)
ServiceSpecificDrx              CXC4011327    FAJ1213011      Service Specific DRX (LTEFDD/TDD)
ServiceSpecificHARQ             CXC4012070    FAJ1214645      Service-Specific HARQ (LTEFDD/TDD)
ServiceSpecificInactivityTimer  CXC4011918    FAJ1214246      Service Specific Inactivity Timer (LTEFDD/TDD)
ServiceSpecificLoadMgmt         CXC4011477    FAJ1213047      Service Specific Load Management (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_57 = {
    "feature_licenses_57": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
ServiceTriggeredMobility        CXC4011059    FAJ1211747      Service triggered mobility (LTEFDD/TDD)
SevenDlCarrierAggregation       CXC4012346    FAJ1215033      7CC DL Carrier Aggregation Extension (LTEFDD)
SgwRelocationAtX2Handover       CXC4011479    FAJ1211819      S-GW Relocation at X2 Handover (LTEFDD/TDD)
SharedNetworkSupport            CXC4010960    FAJ1210860      Shared LTE RAN (LTEFDD/TDD)
SharedNrRan                     CXC4012479    FAJ1215211      Shared NR RAN (NR Low/Mid/High)
SingLayBeamfPerfPkg             CXC4011264    FAJ2213002      Single Layer Beamforming Performance Package (LTETDD)
SixDlCarrierAggregation         CXC4012345    FAJ1215032      6CC DL Carrier Aggregation Extension (LTEFDD)
SkipUplinkPaddOnDynamicGrants   CXC4012210    FAJ1214832      Skip uplink padding on dynamic grants (LTEFDD/TDD)
SoftReductionOfCellTxPower      CXC4012260    FAJ1214885      Soft Reduction Of Cell Tx Power (LTEFDD/TDD)
SpatialAasTrafficDistrObserv    CXC4012269    FAJ1214899      Spatial AAS Traffic Distribution Observability (LTETDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_58 = {
    "feature_licenses_58": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
SpecialHwSupport                CXC4020021    FAJ1211346      SW support for the RBS 3900 series (WCDMA)
SpidHoWhiteList                 CXC4011155    FAJ1211788      Subscriber triggered mobility (LTEFDD/TDD)
SpidRatFreqPrio                 CXC4011063    FAJ1211788      Subscriber triggered mobility (LTEFDD/TDD)
SrvccToUtran                    CXC4011247    FAJ1212027      SRVCC Handover to UTRAN (LTEFDD/TDD)
SsbPowerBoost                   CXC4012500    FAJ1215239      SSB Power Boost (NR Low/Mid/High)
StandardizedRet                 CXC4010071    FAJ1211173      Support for AISG RET Antenna (WCDMA)
StandardizedTma                 CXC4010071    FAJ1211242      Support for AISG and CWA TMAs (WCDMA)
StreamingOfPmEvents             CXC4012325    FAJ1214993      Streaming of PM Events (NR Low/Mid/High)
Support12Cells                  CXC4011356    FAJ1213020      7-12 Cell Support (LTEFDD/TDD)
Support18Cells                  CXC4011917    FAJ1214242      Support for 13-18 cells in single eNodeB (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_59 = {
    "feature_licenses_59": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
Support24Cells                  CXC4011974    FAJ1214426      Support for 19-24 cells in single eNodeB (LTEFDD/TDD)
Support33Cells                  CXC4012651    FAJ1215551      Support for 25-33 cells in single eNodeB (LTEFDD/TDD)
Support48Cells                  CXC4012838    FAJ1215863      Support for 34-48 cells in single eNodeB (LTEFDD/TDD)
Support6Cells                   CXC4011317    FAJ1211821      6 Cell Support (LTEFDD/TDD)
TM8DlSingleUserMIMOOnTDDSCell   CXC4012585    FAJ1215385      TM8 Downlink Single-User MIMO on TDD SCell (LTETDD)
TM9CapAwareIdleModeControl      CXC4012416    FAJ1215153      TM9 Capability-Aware Idle Mode Control (LTEFDD/TDD)
TM9OctAntDlPerfPkg              CXC4011840    FAJ1214180      TM9 8x2 Octal Antenna Downlink Performance Package (LTEFDD/TDD)
TM9Rank4OctAntDlPerfPkg         CXC4012198    FAJ1214793      TM9 8x4 Octal Antenna Downlink Performance Package (LTETDD)
TM9WithAASFDD                   CXC4012243    FAJ1214876      TM9 with AAS FDD (LTEFDD)
TM9WithAASTDD                   CXC4012421    FAJ1215159      TM9 with AAS TDD (LTETDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_60 = {
    "feature_licenses_60": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
TWAMPInitiator                  CXC4040016    FAJ1214557      Two-Way Active Measurement Protocol Initiator (TN)
TcpOptimization                 CXC4011050    FAJ1211713      TCP Optimization (LTEFDD/TDD)
TdScdmaSessionContinuity        CXC4011266    FAJ2213004      Coverage Triggered TD-SCDMA Session Continuity (LTETDD)
TddPCellSupForDLCarrierAggrLMB  CXC4012570    FAJ1215363      TDD PCell Support for DL Carrier Aggregation Low/Mid-Band (NR Low/Mid)
TestOfOptionalPmEventParams     CXC4011932    FAJ1214276      Test of framework for optional PM Event parameters (LTEFDD/TDD)
TestOfOptionalPmEvents          CXC4011931    FAJ1214275      Test of framework for optional PM Events (LTEFDD/TDD)
TheftDeterrenceForRadioUnits    CXC4012814    FAJ1215827      Theft Deterrence for Radio Units (Common)
ThreeDlCarrierAggregation       CXC4011714    FAJ1213084      ThreeDlCarrierAggregation (LTEFDD/TDD)
TimeInfoSIB16                   CXC4011618    FAJ1213070      SIB16 Time Information Broadcast (LTEFDD/TDD)
Tm7ModeSwitching                CXC4011326    FAJ2213010      TM7 Mode Switching (LTETDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_61 = {
    "feature_licenses_61": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
Tm8ModeSwitching                CXC4011996    FAJ1214508      TM8 Mode Switching. Restricted. N/A GA: N/A (LTETDD)
Tm9ModeSwitching                CXC4012212    FAJ1214834      TM9 Mode Switching (LTETDD)
TransportPathCharMonitoring     CXC4012022    FAJ1214575      Transport Path Characteristics Monitoring (LTEFDD/TDD)
TtiBundling                     CXC4011253    FAJ1212051      TTI Bundling (LTEFDD/TDD)
TxDataCloning                   CXC4011242    FAJ1211897      Transmit Data Cloning. Restricted.  GA: N/A (LTEFDD/TDD)
UEAssistedAdaptiveDrx           CXC4011975    FAJ1214429      UE-Assisted Adaptive DRX (LTEFDD/TDD)
UEAssistedSignalingReduction    CXC4011991    FAJ1214476      UE-Assisted Signaling Reduction (LTEFDD/TDD)
UeAssistedRrcStatePreference    CXC4012741    FAJ1215714      UE-Assisted RRC State Preference (NR Low/Mid)
UeLocationAtRelease             CXC4011933    FAJ1214290      UE Location at Release (LTEFDD/TDD)
UeLocationInformationInTraces   CXC4012562    FAJ1215343      UE Location Information in Traces (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_62 = {
    "feature_licenses_62": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
UePosCellId                     CXC4010841    FAJ1210735      Cell ID Based Location Support (LTEFDD/TDD)
UeThroughputAwareIflb           CXC4011911    FAJ1214219      UE Throughput-Aware IFLB (LTEFDD/TDD)
UeTpBasedMobilityToWifi         CXC4010511    FAJ1213064      UE Throughput -Based Mobility to WiFi. Restricted. N/A GA: Restricted (LTEFDD/TDD)
Ul64Qam                         CXC4011946    FAJ1214363      64-QAM Uplink (LTEFDD/TDD)
UlAwareAdvMultiLayerCoord       CXC4012833    FAJ1215780      Uplink-Aware Advanced Multi-Layer Coordination (NR Low/Mid)
UlCoMpReception                 CXC4020091    FAJ1214187      Uplink Coordinated Multi-Point Reception (WCDMA)
UlComp                          CXC4011444    FAJ1213043      Uplink Coordinated Multi-Point Reception (LTEFDD/TDD)
UlDataAndDmrsMux                CXC4012587    FAJ1215394      Uplink Data and DMRS Multiplexing (NR Low/Mid/High)
UlDynamicResourceAllocation     CXC4012036    FAJ1214619      Dynamic Uplink Resource Allocation (LTEFDD/TDD)
UlFcc                           CXC4020066    FAJ1212444      Uplink Fast Congestion Control (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_63 = {
    "feature_licenses_63": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
UlFss                           CXC4011074    FAJ1211799      Uplink Frequency-Selective Scheduling (LTEFDD/TDD)
UlInterferenceReporting         CXC4011820    FAJ1214157      Uplink Interference Reporting (LTEFDD/TDD)
UlRanAssistRateAdaptL4SDeRan    CXC4012750    FAJ1215751      Uplink RAN-Assisted Rate Adaptation with L4S for Dedicated RAN (NR Low/Mid)
UlRanAssistRateAdaptL4SPuRan    CXC4012749    FAJ1215750      Uplink RAN-Assisted Rate Adaptation with L4S for Public RAN (NR Low/Mid)
UlSchedContlForOocUes           CXC4012003    FAJ1214524      Uplink Scheduling Control for Out-of-Coverage UEs (LTEFDD/TDD)
UlSpectrumAnalyzer              CXC4011929    FAJ1214271      Uplink Spectrum Analysis (Common)
UlTrigInterFreqMob              CXC4011072    FAJ1211797      Uplink-Triggered Inter-Frequency Mobility (LTEFDD/TDD)
UpPTSInterferenceReporting      CXC4012023    FAJ1214576      UpPTS Interference Reporting. Restricted. N/A GA: N/A (LTETDD)
UplinkAoAMacroPositioning       CXC4012770    FAJ1215769      Uplink Angle-of-Arrival for Macro Positioning (NR Low/Mid)
UplinkCarrierAggregation        CXC4011973    FAJ1214425      Uplink Carrier Aggregation (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_64 = {
    "feature_licenses_64": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
UplinkConfiguredGrantPrivate    CXC4012597    FAJ1215408      Uplink Configured Grant for URLLC Dedicated RAN (NR Low/Mid)
UplinkConfiguredGrantPublic     CXC4012596    FAJ1215407      Uplink Configured Grant for URLLC Public RAN (NR Low/Mid)
UplinkHeavyTddPatternForPr5G    CXC4012614    FAJ1215486      Uplink-Heavy TDD Pattern for Private 5G (NR High)
UplinkMultiUserMIMO             CXC4011943    FAJ1214330      Uplink Multiuser MIMO (LTEFDD/TDD)
UplinkMultiUserMimoMidBand      CXC4012330    FAJ1215011      Uplink Multi-User MIMO Mid-Band (NR Low/Mid)
UplinkRoHCForData               CXC4012370    FAJ1215072      Uplink Robust Header Compression for Data (LTEFDD/TDD)
UplinkSingleUserMIMO            CXC4012493    FAJ1215234      Uplink Single-User MIMO (NR Low/Mid)
UplinkTrafficTriggeredMobility  CXC4012352    FAJ1215044      Uplink-Traffic-Triggered Mobility (LTEFDD/TDD)
UplinkTriggeredVolteMobility    CXC4012603    FAJ1215433      Uplink-Triggered VoLTE Mobility (LTEFDD/TDD)
UserAndServiceSpecificCA        CXC4012663    FAJ1215555      User- and Service-Specific Carrier Aggregation (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_65 = {
    "feature_licenses_65": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
UserAndServiceSpecificMobility  CXC4012591    FAJ1215399      User- and Service-Specific Mobility (NR Low/Mid/High)
VarSrCqiPeriodicity             CXC4011258    FAJ1212056      Variable SR and CQI Periodicity (LTEFDD/TDD)
VirtualCategoryMAccess          CXC4012213    FAJ1214835      Virtual Category M Access (LTEFDD/TDD)
VirtualPacketProcessing         CXC4012182    FAJ1214774      Virtual Packet Processing (LTEFDD/TDD)
VirtualSectors                  CXC4012110    FAJ1214730      Virtual Sectors (LTETDD)
VoLTEOptimizedCA                CXC4012259    FAJ1214884      VoLTE Optimized Carrier Aggregation (LTEFDD/TDD)
VoLTEPrescheduling              CXC4012629    FAJ1215470      VoLTE Prescheduling (LTEFDD/TDD)
VolteFrequencyHopping           CXC4011914    FAJ1214224      VoLTE Frequency Hopping (LTEFDD/TDD)
VolteInactivityTimerExtension   CXC4012453    FAJ1215181      VoLTE Inactivity Timer Extension (LTEFDD/TDD)
VolteRateRecommendation         CXC4012333    FAJ1215014      Volte Rate Recommendation (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_66 = {
    "feature_licenses_66": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
WcdmaHandover                   CXC4011011    FAJ1210897      WCDMA IRAT handover coverage triggered (LTEFDD/TDD)
WcdmaSessionContinuity          CXC4010616    FAJ1210493      WCDMA Session Continuity Coverage-Triggered (LTEFDD/TDD)
ZeroInterferenceVolteOperation  CXC4012494    FAJ1215235      Zero Interference VoLTE Operation (LTEFDD/TDD)
                                CXC4010513    FAJ1213066      Frequency-Based Mobility Offset (LTEFDD/TDD)
                                CXC4010610    FAJ1210487      64-QAM Downlink (LTEFDD/TDD)
                                CXC4010611    FAJ1210488      16-QAM Uplink (LTEFDD/TDD)
                                CXC4010612    FAJ1210489      Intra LTE handover (LTEFDD/TDD)
                                CXC4010615    FAJ1210492      CDMA2000 IRAT handover, coverage triggered (LTEFDD/TDD)
                                CXC4010619    FAJ1210496      Clock Source over NTP (LTEFDD/TDD)
                                CXC4010621    FAJ1210498      Support for 3GPP Compatible TMA (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_67 = {
    "feature_licenses_67": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4010622    FAJ1212175      Support for 3GPP Compatible RET Antennas (LTEFDD/TDD)
                                CXC4010798    FAJ1210705      Support for Cascading of 3GPP Compatible RET Antennas (LTEFDD/TDD)
                                CXC4010799    FAJ1210706      VSWR (LTEFDD/TDD)
                                CXC4010830    FAJ1210736      Configuration Management of 3GPP Iuant and AISGv2.0 Compatible ALDs (LTEFDD/TDD)
                                CXC4010976    FAJ1210879      Simplex and Duplex Radio Ports. Restricted.  GA: Restricted (LTEFDD/TDD)
                                CXC4011036    FAJ1210925      Line Devices (LTEFDD/TDD)
                                CXC4011065    FAJ1211789      Delay-Based Scheduling and Grant Estimation (LTEFDD/TDD)
                                CXC4011070    FAJ1211795      eNodeB Multiple VLAN Support (LTEFDD/TDD)
                                CXC4011071    FAJ1211796      Cell Level Oscillating Handover Minimization (LTEFDD/TDD)
                                CXC4011077    FAJ1211040      Cross-Sector Antenna Sharing Redundancy. Restricted.  GA: Restricted (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_68 = {
    "feature_licenses_68": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4011156    FAJ1211820      Cascadable Radio Units (LTEFDD/TDD)
                                CXC4011244    FAJ1212024      GTP-U Supervision (Common)
                                CXC4011249    FAJ1212029      HCS-Triggered Inter-Frequency Handover (LTEFDD/TDD)
                                CXC4011259    FAJ1212057      Interference-aware power control (LTEFDD/TDD)
                                CXC4011261    FAJ1212059      X2 Assisted ICIC (LTEFDD/TDD)
                                CXC4011371    FAJ1213029      Best Neighbors in Redirect with SI (LTEFDD/TDD)
                                CXC4011374    FAJ1213032      Best WCDMA Neighbors for SI (LTEFDD/TDD)
                                CXC4011375    FAJ1213034      Service-Specific SR Adaptation (LTEFDD/TDD)
                                CXC4011379    FAJ1213037      Cell Border Auto-Adjustment (LTEFDD/TDD)
                                CXC4011480    FAJ1213049      Adjustable CRS Power (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_69 = {
    "feature_licenses_69": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4011512    FAJ1213055      Multi-Operator RAN (LTEFDD/TDD)
                                CXC4011564    FAJ1213067      Uplink PRB Blocking (LTEFDD/TDD)
                                CXC4011707    FAJ1214255      Bidirectional Forwarding Detection (TN)
                                CXC4011737    FAJ1214260      SyncE Quality Supervision (TN)
                                CXC4011809    FAJ1213095      Multicabinet Control (Common)
                                CXC4011817    FAJ1214133/4    U16B BASIC SW package Lic (mandatory) (TN)
                                CXC4011822    FAJ1214162      Radio DOT System in LTE (LTEFDD/TDD)
                                CXC4011823    FAJ1214257      Virtual Routers (TN)
                                CXC4011824    FAJ1214165      eNodeB ID in X2 Traces (LTEFDD/TDD)
                                CXC4011838    FAK1010070      10GE Port Capability (TN)
        """,
}

LICENSE_FEATURE_TEMPLATES_70 = {
    "feature_licenses_70": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4011915    FAK1010158      Streetmacro Multiple Ethernet Ports (TN)
                                CXC4011921    FAJ1214251      Increased Number of E-UTRAN Frequency Relations (LTEFDD/TDD)
                                CXC4011926    FAJ1214266      LTE Radio Access Activation (LTEFDD/TDD)
                                CXC4011927                    
                                CXC4011928                    
                                CXC4011936    FAJ1214295      Flexible GBR Bearer for Video (LTEFDD/TDD)
                                CXC4011959    FAJ1214395      Ericsson Internal Test MOM
                                CXC4011976    FAJ1214448      Handover Priority in Load Control (LTEFDD/TDD)
                                CXC4011977    FAJ1214449      Low Priority for Delay-Tolerant Access in Load Control (LTEFDD/TDD)
                                CXC4012011    FAJ1214554      Internal2 (LTETDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_71 = {
    "feature_licenses_71": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4012016    FAJ1214566      Mixed Mode Baseband WCDMA (WCDMA)
                                CXC4012017    FAJ1214567      Mixed Mode Baseband GSM (GSM)
                                CXC4012024    FAJ1214578      Return Loss Antenna Supervision (Common)
                                CXC4012026    FAJ1214586      Mixed Mode Radio GSM for Baseband (GSM)
                                CXC4012032    FAJ1214601      ESI encryption Test License (TN)
                                CXC4012117    FAJ1214771      5G Cloud Node Test License
                                CXC4012307    FAJ1214945      Mixed Mode Radio NR (NR Low/Mid/High)
                                CXC4012334    FAJ1215015      EMF Power Lock Mid-Band (NR Low/Mid)
                                CXC4012354    FAJ1215046      NR Split Mode Radio for Massive MIMO (NR Low/Mid)
                                CXC4012426    FAJ1215168      Basic TLS Session Handling for CBRS (LTEFDD/TDD)
        """,
}

LICENSE_FEATURE_TEMPLATES_72 = {
    "feature_licenses_72": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4012484    FAJ1215222      Minimum Interference Scheduling (LTEFDD/TDD)
                                CXC4012487    FAJ1215225      Software-Based Fronthaul Gateway
                                CXC4012519    FAJ1215271      Advanced RAN Coordination (NR Low/Mid/High)
                                CXC4012567    FAJ1215351      200 MHz Bandwidth Support High-Band (NR High)
                                CXC4012601    FAJ1215427      Aggregated PM Events (NR Low/Mid)
                                CXC4012604    FAJ1215440      Security Package ITSAR (Common)
                                CXC4012631    FAJ1215500      NR Directional Control for EMF Power Lock Mid-Band (NR Low/Mid)
                                CXC4012640    FAJ1215536      LTE-NR FDD Spectrum Sharing with Additional NR PDSCH Symbols (NR Low/Mid)
                                CXC4012657    FAL1260883      Cryptographic Activation MACsec InternalTest
                                CXC4012709    FAJ1215659      Theft Deterrence (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_73 = {
    "feature_licenses_73": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4012735    FAJ1215719      NEOS Support (Common)
                                CXC4012760    FAJ1215754      Category M Random Access Response Load Control (LTEIoT)
                                CXC4012781    FAJ1215802      Priority-Based Paging Access (NR Low/Mid/High)
                                CXC4012782    FAJ1215801      Priority Indication in RRC Release (NR Low/Mid/High)
                                CXC4012794    FAJ1215807      Nr Security Package Itsar (NR Low/Mid/High)
                                CXC4012807    FAJ1215824      Relaxed Radio Resource Management Measurements (NR Low/Mid)
                                CXC4012808    FAJ1215826      NR Overlapping Dual Band Support (NR Low/Mid)
                                CXC4012816    FAJ1215828      NR Uplink Coordinated Multi-Point Reception (NR Low/Mid)
                                CXC4012818    FAJ1215834      Node Deployment without External Synchronization Source (NR Low/Mid/High)
                                CXC4012819    FAJ1215832      NR Soft Admission (NR Low/Mid/High)
        """,
}

LICENSE_FEATURE_TEMPLATES_74 = {
    "feature_licenses_74": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4012820    FAJ1215836      Flexible UE Grouping for Limited Capability UEs (NR Low/Mid)
                                CXC4012821    FAJ1215749      5GA Advanced Cell Supervision (NR Low/Mid)
                                CXC4012830    FAJ1215848      LTE Service-Specific Uplink Scheduling for Flexible Channel Bandwidth (LTEFDD/TDD)
                                CXC4012831    FAJ1215831      Support For 16 DRBs (NR Low/Mid/High)
                                CXC4012832    FAJ1215847      NR Downlink Beam Optimizer (NR Low/Mid)
                                CXC4012839    FAJ1215810      Advanced Rate-Controlled Scheduling (NR Low/Mid)
                                CXC4012840    FAJ1215833      Flexible UE Aggregate Maximum Bit Rate (NR Low/Mid)
                                CXC4012844    FAJ1215864      PosSib Broadcast for Macro Positioning (NR Low/Mid)
                                CXC4012848    FAJ1215871      NR Automated Neighbor Relations for NR-DC (NR Low/Mid)
                                CXC4012849    FAJ1215872      Obsolete Crypto With Security Risk (Common)
        """,
}

LICENSE_FEATURE_TEMPLATES_75 = {
    "feature_licenses_75": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4012851                    Service-Adaptive Massive MIMO Low/Mid-Band
                                CXC4012852                    NR Mobility with Non-Planned PCI Range
                                CXC4012856                    
                                CXC4012859                    NR PDU Session Misconfiguration Handling
                                CXC4012863                    Flexible Downlink Resource Allocation Booster Low/Mid-Band
                                CXC4012865                    Advanced Unified Access Control
                                CXC4012869                    Service-Adaptive PDCP Parameters
                                CXC4012870                    Premium Downlink Single-User MIMO Low/Mid-Band
                                CXC4012871                    Load-Based Prioritized UE Handling
                                CXC4012872                    Advanced Priority-Based Admission Control
        """,
}

LICENSE_FEATURE_TEMPLATES_76 = {
    "feature_licenses_76": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4012873                    NR Robust PDCCH Link Adaptation
                                CXC4012874                    Switched Uplink with FDD and TDD Uplink MIMO
                                CXC4020006    FAJ1211030      Extended range up to 80 km (WCDMA)
                                CXC4020007    FAJ1211036      Extended range up to 200 km (WCDMA)
                                CXC4020044    FAJ1211539      Channelized STM1 in DUW (WCDMA)
                                CXC4020045    FAJ1211541      UnChannelized STM1 in DUW (WCDMA)
                                CXC4020056    FAJ1211598      Faster Layer 1 Synchronization (WCDMA)
                                CXC4020059    FAJ1211673      Channel Element Capacity for HSDPA Smartphones (WCDMA)
                                CXC4020062    FAJ1211832      Delayed Activation of Capacity Control RBS HWAC (WCDMA)
                                CXC4020071    FAJ1212640      EUL-FACH Dynamic HW Allocation (WCDMA)
        """,
}

LICENSE_FEATURE_TEMPLATES_77 = {
    "feature_licenses_77": 
        """
FeatureName                     FeatureKey    FAJ             Description
================================================================
                                CXC4020089    FAJ1214155      Multi Cabinet Control (WCDMA)
                                CXC4020107    FAJ1214722      WCDMA Advanced Cell Supervision (WCDMA)
                                CXC4020108    FAJ1214764      Optimized Antenna Selection (WCDMA)
                                CXC4020109    FAJ1214792      Combined Cell for Small Cell Deployments (WCDMA)
                                CXC4030200    FAJ1214777      CS RAB Modification (WCDMA)
                                CXC4030215    FAJ1215549      Prolonged Software Compatibility on Legacy Hardware RNC (WCDMA)
                                CXC4030216    FAJ1215550      Prolonged Software Compatibility on Legacy Hardware RBS (WCDMA)
        """,
}

