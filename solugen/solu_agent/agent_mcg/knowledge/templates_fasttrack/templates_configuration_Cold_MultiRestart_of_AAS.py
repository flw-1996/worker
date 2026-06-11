
COLD_MULTIRESTART_OF_AAS_TEMPLATES = {
    "config_Cold_MultiRestart_of_AAS":
        # function: 循环冷重启AAS 20次,每次检查状态/告警/日志 | Cold restart AAS 20 times in loop, check status/alarms/logs each iteration
        # restartUnit: 重启单元(FieldReplaceableUnit=AAS-1)
        """
        for 20
            confb+
            tec
            lh ru tec
            lh ru elog clear
            acc  FieldReplaceableUnit=AAS-1 restartUnit
            1
            0
            0 
            wait 200
            lt all
            st cell|sect
            lst field
            lst ril
            get cell|sect avail
            alt
            lh ru fm getfaults
            lh ru ter | grep -i ABN:
            lh ru ter | grep -i ERROR:
            ter | grep -i ABN:
            ter | grep -i ERROR:
            lh ru hwlog read
            lh ru ter -b | grep -i "HW initialization completed" ; date
            lh ru ter -b | grep -i "O&M interfaces" ; date
            ter -b | grep -i  "AvailabilityStatus=NO_STATUS, OperationalState=ENABLED"
            lh ru startuptime
        done
        """,
    "check_Cold_MultiRestart_of_AAS":
        # function: 冷重启后检查日志/校准/DB/CV/告警 | Post cold-restart check logs/calibration/DB/CV/alarms
        """
        llog -l
        lh ru llog -l
        get . calibra
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/raiseDepth
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/enableInterferenceSv
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/lte100_11520/pwrThreshold
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/nrFdd100_Id9/pwrThreshold
        cvls
        lhlist
        stzr
        lhsh fru_2048 lmclist
        alt
        lh ru fm getfaults
        lh ru tec
        lh ru elog clear
        run LTE_test_script.mos
        l-
        """,
}
