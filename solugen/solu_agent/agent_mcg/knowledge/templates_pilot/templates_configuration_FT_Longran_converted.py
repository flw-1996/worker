# ==================== 转换后的独立字典 ====================

set_CP7_Longran_SC = {
    "set_CP7_Longran_SC":
        # function: set SystemConstants for CP7 TTM long run
                """
        labsysconwrite PP233 1
        labsysconwrite RC778 1
        labsysconwrite RP1050 184321
        labsysconwrite RP1052 10000
        labsysconwrite RP111 7
        labsysconwrite RP112 1
        labsysconwrite RP1367 80
        labsysconwrite RP145 80
        labsysconwrite RP146 4
        labsysconwrite RP15 1000
        labsysconwrite RP1532 1000
        labsysconwrite RP16 11
        labsysconwrite RP1616 9
        labsysconwrite RP2523 1
        labsysconwrite RP27 400
        labsysconwrite RP290 1
        labsysconwrite RP291 40
        labsysconwrite RP292 40
        labsysconwrite RP354 0
        labsysconwrite RP36 11
        labsysconwrite RP37 12
        labsysconwrite RP45 8000
        labsysconwrite RP5 100
        labsysconwrite RP6 80
        labsysconwrite RP634 10000000
        labsysconwrite RP7 80
        labsysconwrite RP750 1
        labsysconwrite RP78 60
        labsysconwrite RP828 12
        labsysconwrite RP829 800
        labsysconwrite RP909 143654920
        labsysconwrite RP915 109194240
        labsysconwrite RP929 1055
        labsysconwrite RP930 1047
        labsysconwrite RP97 9
        labsysconwrite RP999 70
        """,
}

add_CP8_Longran_SC = {
    "add_CP8_Longran_SC":
        # function: add SystemConstants for CP8 TTM long run
                """
        labsysconwrite RP2731 0    
        labsysconwrite PR998 0
        labsysconwrite RP2970 0
        labsysconwrite RP2255 0
        labsysconwrite RP2481 0
        """,
}

set_CP8_Longran_Mom = {
    "set_CP8_Longran_Mom":
        # function: set Mom for TTM long run
                """
        set1 GNBCUUPFunction=1 sNSSAIList
        set1 GNBDUFunction=1,NRCellDU sNSSAIList
        set . tPollRetransmitDl 500
        set . tPollRetransmitUl 500
        set . drxEnabled         false
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    dlMaxRetxThreshold 16
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 dlMaxRetxThreshold 8
        set GNBDUFunction=1,RadioBearerTable=1,DataRadioBearer=1    ulMaxRetxThreshold 32
        set GNBDUFunction=1,RadioBearerTable=1,SignalingRadioBearer=1 ulMaxRetxThreshold 8
        set . t300     1000
        set . rachPreambleTransMax 3
        set . preambleTransMax 3
        set . cipheringAlgoPrio 0

        """,
}

