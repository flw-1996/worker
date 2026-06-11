# ==================== 转换后的独立字典 ====================

Config_basic_features_MOs = {
    "Config_basic_features_MOs":
        # function:configure basic_features_MOs
                """
        confb+

        lt all
        bl cell
        #uv is used to change moshell configuration settings
        uv exclude_deprecated=0
       
        labsysconwrite 915 14
        labsysconwrite 2102 1
        labsysconwrite 2085 1
        labsysconwrite 286 0
        labsysconwrite 287 0
        labsysconwrite 1129 3
        labsysconwrite 3958 30
        labsysconwrite 3959 30
        labsysconwrite 3960 30
        labsysconwrite 3961 30
        labsysconwrite 1567 0
        labsysconwrite 1244 1
        scg
        
        #uv is used to change moshell configuration settings
        uv exclude_deprecated=0
        parsemom
        
        set EUtranCellTDD pdcchCfiMode CFI_STATIC_BY_BW
        set EUtranCellFDD pdcchCfiMode CFI_AUTO_MAXIMUM_3
        
        set EUtranCellFDD commonSrPeriodicity 10
        set QciProfilePredefined=qci9$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
        set QciProfilePredefined=qci8$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
        set QciProfilePredefined=qci7$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=2
        set QciProfilePredefined=qci6$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=2
        set QciProfilePredefined=qci5$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
        set QciProfilePredefined=qci4$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=2
        set QciProfilePredefined=qci3$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
        set QciProfilePredefined=qci2$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=2
        set QciProfilePredefined=qci1$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=1
        set QciProfilePredefined=default$ logicalChannelGroupRef ManagedElement=1,ENodeBFunction=1,QciTable=default,LogicalChannelGroup=3
        set QciProfilePredefined=qci9$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci8$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci7$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci6$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci5$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci4$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci2$ schedulingAlgorithm RESOURCE_FAIR
        set QciProfilePredefined=qci1$ serviceType VOIP
        set QciProfilePredefined=qci1$ rlcMode UM
        set QciProfilePredefined=qci9$ rlcMode AM
        set QciProfilePredefined=qci8$ rlcMode AM
        set QciProfilePredefined=qci7$ rlcMode AM
        set QciProfilePredefined=qci6$ rlcMode AM
        set QciProfilePredefined=qci5$ rlcMode AM
        set QciProfilePredefined=qci4$ rlcMode AM
        set QciProfilePredefined=qci3$ rlcMode AM
        set QciProfilePredefined=qci2$ rlcMode UM
        set QciProfilePredefined=qci1$ pdcpSNLength 12
        set QciProfilePredefined=qci1$ rlcSNLength 5
        set QciProfilePredefined=qci9$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci8$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci7$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci6$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci5$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci4$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci2$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci1$ resourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci9$ relativePriority 1
        set QciProfilePredefined=qci8$ relativePriority 2
        set QciProfilePredefined=qci7$ relativePriority 5
        set QciProfilePredefined=qci6$ relativePriority 5
        set QciProfilePredefined=qci4$ relativePriority 5
        set QciProfilePredefined=qci2$ relativePriority 5
        set QciProfilePredefined=qci9$ priority 9
        set QciProfilePredefined=qci8$ priority 8
        set QciProfilePredefined=qci7$ priority 7
        set QciProfilePredefined=qci6$ priority 6
        set QciProfilePredefined=qci5$ priority 2
        set QciProfilePredefined=qci4$ priority 5
        set QciProfilePredefined=qci3$ priority 3
        set QciProfilePredefined=qci2$ priority 4
        set QciProfilePredefined=qci1$ priority 1
        set QciProfilePredefined=qci9$ dlResourceAllocationStrategy FREQUENCY_SELECTIVE
        set QciProfilePredefined=qci8$ dlResourceAllocationStrategy FREQUENCY_SELECTIVE
        set QciProfilePredefined=qci7$ dlResourceAllocationStrategy FREQUENCY_SELECTIVE
        set QciProfilePredefined=qci6$ dlResourceAllocationStrategy FREQUENCY_SELECTIVE
        set QciProfilePredefined=qci5$ dlResourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci4$ dlResourceAllocationStrategy FREQUENCY_SELECTIVE
        set QciProfilePredefined=qci2$ dlResourceAllocationStrategy FREQUENCY_SELECTIVE
        set QciProfilePredefined=qci1$ dlResourceAllocationStrategy RESOURCE_FAIR
        set QciProfilePredefined=qci1$ pdbOffset 50
        set QciProfilePredefined=qci1$ pdb 80
        set QciProfilePredefined=qci1$ schedulingAlgorithm DELAY_BASED
        set QciProfilePredefined=qci9$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci8$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci7$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci6$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci5$ absPrioOverride HI_PRIO_OVERRIDE
        set QciProfilePredefined=qci4$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci3$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci2$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci1$ absPrioOverride NO_OVERRIDE
        set QciProfilePredefined=qci9$ aqmMode MODE1
        set QciProfilePredefined=qci8$ aqmMode MODE1
        set QciProfilePredefined=qci7$ aqmMode MODE1
        set QciProfilePredefined=qci6$ aqmMode MODE1
        set QciProfilePredefined=qci5$ aqmMode OFF
        set QciProfilePredefined=qci4$ aqmMode MODE2
        set QciProfilePredefined=qci3$ aqmMode MODE2
        set QciProfilePredefined=qci2$ aqmMode MODE2
        set QciProfilePredefined=qci1$ aqmMode MODE2
        set QciProfilePredefined=qci1$ rohcEnabled TRUE
        set QciProfilePredefined=qci9$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=qci8$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=qci6$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=qci5$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=qci4$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=qci2$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=qci1$ dataFwdPerQciEnabled TRUE
        set QciProfilePredefined=default$ drxProfileRef ManagedElement=1,ENodeBFunction=1,DrxProfile=0
        set QciProfilePredefined=qci6$ drxPriority 99
        set QciProfilePredefined=qci2$ drxPriority 100
        set QciProfilePredefined=qci1$ drxPriority 98
        set QciProfilePredefined=qci2$ drxProfileRef ManagedElement=1,ENodeBFunction=1,DrxProfile=2
        set QciProfilePredefined=qci6$ drxProfileRef ManagedElement=1,ENodeBFunction=1,DrxProfile=6
        set QciProfilePredefined=qci1$ drxProfileRef ManagedElement=1,ENodeBFunction=1,DrxProfile=1
        set DrxProfile=6$ longDrxCycleOnly SF40
        set DrxProfile=6$ drxRetransmissionTimer PSF2
        set DrxProfile=6$ shortDrxCycleTimer 0
        set DrxProfile=6$ shortDrxCycle SF40
        set DrxProfile=6$ longDrxCycle SF40
        set DrxProfile=6$ onDurationTimer PSF5
        set DrxProfile=6$ drxInactivityTimer PSF5
        set DrxProfile=2$ longDrxCycleOnly SF40
        set DrxProfile=2$ drxRetransmissionTimer PSF2
        set DrxProfile=2$ shortDrxCycleTimer 0
        set DrxProfile=2$ shortDrxCycle SF40
        set DrxProfile=2$ longDrxCycle SF40
        set DrxProfile=2$ onDurationTimer PSF5
        set DrxProfile=2$ drxInactivityTimer PSF5
        set DrxProfile=1$ longDrxCycleOnly SF40
        set DrxProfile=1$ drxRetransmissionTimer PSF2
        set DrxProfile=1$ shortDrxCycleTimer 0
        set DrxProfile=1$ shortDrxCycle SF40
        set DrxProfile=1$ longDrxCycle SF40
        set DrxProfile=1$ onDurationTimer PSF4
        set DrxProfile=1$ drxInactivityTimer PSF4
        set DrxProfile=0$ longDrxCycleOnly SF160
        set DrxProfile=0$ drxRetransmissionTimer PSF2
        set DrxProfile=0$ shortDrxCycleTimer 4
        set DrxProfile=0$ shortDrxCycle SF40
        set DrxProfile=0$ longDrxCycle SF320
        set DrxProfile=0$ onDurationTimer PSF10
        set DrxProfile=0$ drxInactivityTimer PSF200
        set FeatureState=CXC4010990$ featureState ACTIVATED
        set FeatureState=CXC4011253$ featureState ACTIVATED
        set FeatureState=CXC4011050$ featureState ACTIVATED
        set FeatureState=CXC4011075$ featureState ACTIVATED
        set FeatureState=CXC4011327$ featureState ACTIVATED
        set FeatureState=CXC4011064$ featureState ACTIVATED
        set FeatureState=CXC4011251$ featureState ACTIVATED
        set FeatureState=CXC4010959$ featureState ACTIVATED
        set FeatureState=CXC4011183$ featureState ACTIVATED
        set ENodeBFunction rrcConnReestActive TRUE
        set FeatureState=CXC4011033$ featureState ACTIVATED
        set FeatureState=CXC4011255$ featureState ACTIVATED
        set FeatureState=CXC4011074$ featureState ACTIVATED
        set FeatureState=CXC4010616$ featureState ACTIVATED
        set FeatureState=CXC4010723$ featureState ACTIVATED
        set FeatureState=CXC4010319$ featureState ACTIVATED
        set FeatureState=CXC4010974$ featureState ACTIVATED
        set FeatureState=CXC4010618$ featureState ACTIVATED
        set FeatureState=CXC4010956$ featureState ACTIVATED
        set FeatureState=CXC4010949$ featureState ACTIVATED
        set FeatureState=CXC4010614$ featureState ACTIVATED
        set FeatureState=CXC4010609$ featureState ACTIVATED
        set EUtranCellFDD drxActive TRUE
        set FeatureState=CXC4010912$ featureState ACTIVATED
        set FeatureState=CXC4011157$ featureState ACTIVATED
        set FeatureState=CXC4011061$ featureState ACTIVATED
        set FeatureState=CXC4011062$ featureState ACTIVATED
        set FeatureState=CXC4010613$ featureState ACTIVATED
        set Rcs=1 tInactivityTimer 180
        set EUtranCellFDD cfraEnable TRUE
        set FeatureState=CXC4011482$ featureState ACTIVATED
        set EUtranCellTDD pZeroNominalPucch -117
        set EUtranCellTDD pZeroNominalPusch -96
        set EUtranCellFDD pZeroNominalPucch -117
        set EUtranCellFDD pZeroNominalPusch -96
        """,
}

HIGH_CAPACITY_VER1 = {
    "HIGH_CAPACITY_VER1":
        # function: config HIGH_CAPACITY_VER1
                """
        setm ManagedElement=1,ENodeBFunction=1,RadioBearerTable=default,SignalingRadioBearer=1 ulMaxRetxThreshold 16 tPollRetransmitUl 160 tPollRetransmitDl  160 dlMaxRetxThreshold  16
        set Lm=1,FeatureState=CXC4011946$ featureState 1
        set Lm=1,FeatureState=CXC4011941$ featureState 0
        set Lm=1,FeatureState=CXC4011813$ featureState 0
        set Lm=1,FeatureState=CXC4011258$ featureState 1
        set Lm=1,FeatureState=CXC4011074$ featureState 1
        set Lm=1,FeatureState=CXC4011050$ featureState 1
        set Lm=1,FeatureState=CXC4011317$ featureState 1
        set Lm=1,FeatureState=CXC4011917$ featureState 1
        set Lm=1,FeatureState=CXC4011356$ featureState 1
        set Lm=1,FeatureState=CXC4010961$ featureState 1
        set Lm=1,FeatureState=CXC4011156$ featureState 1
        set Lm=1,FeatureState=CXC4011938$ featureState 1
        set Lm=1,FeatureState=CXC4011033$ featureState 0
        set Lm=1,FeatureState=CXC4011515$ featureState 1
        set Lm=1,FeatureState=CXC4010723$ featureState 1
        set Lm=1,FeatureState=CXC4010613$ featureState 1
        set Lm=1,FeatureState=CXC4011482$ featureState 1
        set Lm=1,FeatureState=CXC4011937$ featureState 1
        set Lm=1,FeatureState=CXC4011255$ featureState 0
        set Lm=1,FeatureState=CXC4011476$ featureState 0
        set Lm=1,FeatureState=CXC4012018$ featureState 1
        set . tTimeAlignmentTimer 1920
        set . cfraEnable true
        setm ManagedElement=1,ENodeBFunction=1,RadioBearerTable=default,DataRadioBearer=1 tPollRetransmitUl 160 tPollRetransmitDl 160
        setm ManagedElement=1,ENodeBFunction=1,AdmissionControl=1 resourceReservationForPAState 0 nrOfPaConnReservationsPerCell 0 admNrRrcDifferentiationThr 1000        
        """,
}

set_4RX = {
    "set_4RX":
        # function: config 4Rx
                """
        set EUtranCellFDD channelSelectionSetSize 1
        set ManagedElement=1,ENodeBFunction=1,Paging=1 maxNoOfPagingRecords 16
        """,
}

set_CATM = {
    "set_CATM":
        # function: config CATM
                """
        set CXC4012082 featureState 1
        set . prachFreqSharing 0
        set . catm1SupportEnabled 1
        """,
}

set_NBIoT = {
    "set_NBIoT":
        # function: config NBIoT
                """
        set Lm=1,FeatureState=CXC4012081 featureState 1
        set Lm=1,FeatureState=CXC4012641 featureState 1
        set Lm=1,FeatureState=CXC4012263 featureState 1
        set Lm=1,FeatureState=CXC4012413 featureState 1
        set Lm=1,FeatureState=CXC4012719 featureState 1
        """,
}

set_Pucch = {
    "set_Pucch":
        # function: config Pucch
                """
        set EUtranCellFDD noOfPucchCqiUsers 300
        set EUtranCellFDD noOfPucchSrUsers 300
        set EUtranCellFDD=1_1$ noOfPucchCqiUsers 4000
        set EUtranCellFDD=1_1$ noOfPucchSrUsers 4000
        set EUtranCellFDD=1$ noOfPucchCqiUsers 4000
        set EUtranCellFDD=1$ noOfPucchSrUsers 4000
        hget . noOfPucchCqiUsers$|noOfPucchSrUsers$
        deb cell
        confb-
        """,
}

