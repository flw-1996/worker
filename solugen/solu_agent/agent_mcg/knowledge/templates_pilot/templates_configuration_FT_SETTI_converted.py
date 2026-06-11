# ==================== 转换后的独立字典 ====================

set_CP8_SETTI_SC = {
    "set_CP8_SETTI_SC":
        # function: set SystemConstants for CP8 SETTI
                """
        labsysconwrite RP100 24000
        labsysconwrite RP1532 1620
        labsysconwrite RP40 15
        labsysconwrite RP634 10000000

        labsysconwrite RP1020 1537
        labsysconwrite RP1050 1
        labsysconwrite RP111 13
        labsysconwrite RP112 1
        labsysconwrite RP1367 160
        labsysconwrite RP145 64
        labsysconwrite RP146 6
        labsysconwrite RP148 0
        labsysconwrite RP15 1620
        labsysconwrite RP16 11
        labsysconwrite RP190 2
        labsysconwrite RP2481 0
        labsysconwrite RP25 109
        labsysconwrite RP2523 1
        labsysconwrite RP27 384
        labsysconwrite RP2731 0
        labsysconwrite RP290 1
        labsysconwrite RP291 13
        labsysconwrite RP292 8
        labsysconwrite RP2970 0
        labsysconwrite RP336 8
        labsysconwrite RP354 0
        labsysconwrite RP36 8
        labsysconwrite RP37 32
        labsysconwrite RP418 2
        labsysconwrite RP45 3700
        labsysconwrite RP6 50
        labsysconwrite RP61 1600
        labsysconwrite RP7 80
        labsysconwrite RP750 1
        labsysconwrite RP78 60
        labsysconwrite RP829 1200
        labsysconwrite RP872 1040639
        labsysconwrite RP909 16392
        labsysconwrite RP915 267529216
        labsysconwrite RP929 1036
        labsysconwrite RP930 3109
        labsysconwrite RP954 1000
        labsysconwrite RP955 100
        """,
}

set_CP8_SETTI_Mom = {
    "set_CP8_SETTI_Mom":
        # function: set Mom for CP8 SETTI
                """
        set1 GNBCUUPFunction=1 sNSSAIList
        set1 GNBDUFunction=1,NRCellDU sNSSAIList
        set . tPollRetransmitDl 500
        set . tPollRetransmitUl 500
        set . drxEnable         false
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    dlMaxRetxThreshold 16
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 8
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    ulMaxRetxThreshold 32
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 8
        set . t300     1000
        set . rachPreambleTransMax 3
        set . preambleTransMax 3
        set . cellRange 500
        set Transport=1,VlanPort=Traffic isTagged false
        set . integrityProtectionActive false
        set . cipheringAlgoPrio 0
        set . imsEmSupportEnabled true
        set CXC4012538 featureState 1
        set Lm=1,FeatureState=CXC4012493$ featureState 0
        set GNBCUCPFunction=1,CUCP5qiTable=1,CUCP5qi=1 tPdcpDiscard 250
        set NRCellDU dl256QamEnabled false
        set NRCellDU pZeroNomPucch -114
        set NRCellDU ul256QamEnabled false

        """,
}

