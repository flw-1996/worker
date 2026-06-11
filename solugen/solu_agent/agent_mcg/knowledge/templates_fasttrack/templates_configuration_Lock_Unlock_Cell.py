
LOCK_UNLOCK_CELL_TEMPLATES = {
    "config_Lock_Unlock_Cell":
        # function: 循环锁定/解锁小区20次,每次检查状态/告警/日志 | Loop lock/unlock cell 20 times, check status/alarms/logs each iteration
        """
        for 20
            confb+
            tec
            lh ru tec
            bl nrs|cell
            wait 20
            get cell|sect avail
            deb nrs|cell
            wait 60
            lt all
            al
            st sect|cell
            get cell|sect avail
            st rilink
            ter | grep -i abn:
        	ter | grep -i error:
            lh ru ter | grep -i abn:
            lh ru ter | grep -i error:
            lst fieldreplaceable
            lh ru hwlog read
            lh ru fm getfaults
            ##te log read -b | grep "ricrai_server.c" ; date
        done
        """,
    "check_Lock_Unlock_Cell":
        # function: 锁定/解锁后检查日志/校准/DB/CV/告警 | Post lock/unlock check logs/calibration/DB/CV/alarms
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
        """,
}
