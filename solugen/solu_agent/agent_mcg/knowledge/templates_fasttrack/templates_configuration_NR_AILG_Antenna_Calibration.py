NR_AILG_ANTENNA_CALIBRATION_TEMPLATES = {
    "config_NR_AILG_Antenna_Calibration":
        # function: NR天线校准AILG测试脚本(含干扰抑制状态检查) | NR AILG antenna calibration test script (with interference suppression status check)
        """
        gs+
        lhsh fru_2048 antCalAdv saveAlg off
        lhsh fru_2048 antCalAdv savedata off
        lhsh fru_2048 antCalAdv saveAlg on
        lhsh fru_2048 antCalAdv savedata on
        lhsh fru_2048 filemgr list
        lh ru te log clear
        lh ru elog clear
        set . ailgDlPrbLoadLevel 0
        set . ailgPdcchLoadLevel 0
        deb nrs|cell
        wait 30
        lh ru fte s
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults
        wait 45
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        pget . pmMacRBSymUsedPdcchAilg$|pmMacRBSymUsedPdschAilg
        alt
        lh ru fm getfaults
        set . ailgDlPrbLoadLevel 100
        set . ailgPdcchLoadLevel 100
        pget . pmMacRBSymUsedPdcchAilg$|pmMacRBSymUsedPdschAilg
        wait 40
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults
        wait 45
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults
        wait 45
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults
        set . ailgDlPrbLoadLevel 0
        set . ailgPdcchLoadLevel 0
        pget . pmMacRBSymUsedPdcchAilg$|pmMacRBSymUsedPdschAilg
        pget . pmMacRBSymUsedPdcchAilg$|pmMacRBSymUsedPdschAilg
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults 
        wait 45
        lh ru antCalBasic acia show -c 303 1 
        lh ru antCalBasic acia show -c 303 3 
        lhsh fru_2048 antCalBasic showAlg all 
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d 
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults 
        wait 45
        lh ru antCalBasic acia show -c 303 1 
        lh ru antCalBasic acia show -c 303 3 
        lhsh fru_2048 antCalBasic showAlg all 
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4 
        lhsh fru_2048 dfepwr ipwr dra:0 all -d 
        lhsh fru_2048 dfepwr ipwr dra:1 all -d 
        alt
        lh ru fm getfaults
        lh ru te log read
        lh ru elog read
        st cell|sect
        cvls
        lhlist
        stzr
        lhsh fru_2048 lmclist
        alt
        lh ru fm getfaults
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/raiseDepth
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/enableInterferenceSv
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/lte100_11520/pwrThreshold
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/nrFdd100_Id9/pwrThreshold
        lh ru antCalBasic acia show -c 303 1 
        lh ru antCalBasic acia show -c 303 3 
        lhsh fru_2048 antCalBasic showAlg all 
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4 
        lhsh fru_2048 dfepwr ipwr dra:0 all -d 
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        gs-
        l-
        
        """,
    "check_NR_test_script":
        # function: 对上述配置进行验证: 查询状态,查询硬件信息,查询告警 | verify the above config: check status, query HW info, check alarms
        """
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        alt
        lh ru fm getfaults
        lh ru te log read
        lh ru elog read
        st cell|sect
        cvls
        lhlist
        stzr
        lhsh fru_2048 lmclist
        alt
        lh ru fm getfaults
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/raiseDepth
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/enableInterferenceSv
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/lte100_11520/pwrThreshold
        lhsh fru_2048 db list /id_prdType_3.2.x/brSup/interfSup/nrFdd100_Id9/pwrThreshold
        lh ru antCalBasic acia show -c 303 1
        lh ru antCalBasic acia show -c 303 3
        lhsh fru_2048 antCalBasic showAlg all
        lhsh fru_2048 bs interfsup status all
        lhsh fru_2048 bs interfsup status 2
        lhsh fru_2048 bs interfsup status 4
        lhsh fru_2048 dfepwr ipwr dra:0 all -d
        lhsh fru_2048 dfepwr ipwr dra:1 all -d
        """,
}
