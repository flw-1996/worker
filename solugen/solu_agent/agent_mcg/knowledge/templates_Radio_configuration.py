
AAS_Mute_Branch_to_Degrade_Cell = {
    "Mute Branch to Degrade Cell":
        #function: Mute branch to degrade cell
        #step1: check branch status
        #step2: check threshold
        #step3: check current temperature
        #step4: set mute branch threshold to 40°
                """
        lh ru tc dump
        lh ru tc sensor getlimit mibTempSv:2
        lh ru ts r | grep mibtemp
        lh ru tc sensor setlimit mibTempSv:2 300 400 1150
        """,
}

AAS_Trigger_High_Temperature_Alarm = {
    "Trigger High Temperature Alarm":
        #function: Trigger high temperature alarm
        #step1: check current temperature
        #step2: check current threshold
        #step3: set high temp threshold to 0°, low temp threshold to -43°
        #step4: check alarms on radio and llog
                """
        lh ru ts r | grep -i temp
        lh ru eqpm svte get PaFinal:30
        lh ru eqpm svte set PaFinal:30 0 -5 -300 -430
        lh ru fm getfaults detail
        lh ru llog -l
        """,
}

AAS_enable_AAS_UL_SBPS_function = {
    "enable_AAS_UL_SBPS_function":
        #function: UL SBPS feature开关/查询当前状态
                """
        lhsh <fruId|fru_2048> rxm sbps all dump | grep -E 'currentState|SbpsService|isSbpsCapable|carrierId'"
        lhsh <fruId|fru_2048> rxm brc all sbps-enable
        """,
}

AAS_disable_AAS_UL_SBPS_function = {
    "disable_AAS_UL_SBPS_function":
        #function: UL SBPS feature开关/查询当前状态
                """
        lhsh <fruId|fru_2048> rxm sbps all dump | grep -E 'currentState|SbpsService|isSbpsCapable|carrierId'"
        lhsh <fruId|fru_2048> rxm brc all sbps-disable
        """,
}

Radio_Introduce_low_DC_voltage_indication_for_DU_TEMPLATES = {
    "enable_low_DC_voltage_indication": 
        #step 1: 如何配置 | how to enable indication
        """
        get EnergyMeter lowDcInputVoltageNotification
        acl FieldReplaceableUnit=DU,EnergyMeter=1
        accn FieldReplaceableUnit=DU,EnergyMeter=1 configureLowDcInputVoltageNotification 5 -430 -600 50 50
        get EnergyMeter lowDcInputVoltageNotification
        """,
    "trigger_low_DC_voltage_indication": 
        #step 2: 如何触发并检查告警| how to trigger indication via coli command, then check alarm
        """
        upmivoltage set -40000
        alt
        """,
    "cease_low_DC_voltage_indication": 
        #step 3: 告警消除| cease alarm
        """
        upmivoltage reset
        alt
        """,
}

ABS_Configuration = {
    "disable_ABS":
        #function: 关闭ABS | Disable Antenna Branch Supervision
        #note: 0: enable HW Supervision based ABS; 1: enable power based ABS; 2: enable SNR based ABS; 3: enable power based ABS with production DB
        """
        lh ru db prod copy /brSup/dl/enableAntennaBranchSv
        lh ru db prod copy /brSup/ul/enableAntennaBranchSv
        lh ru db write /brSup/dl/enableAntennaBranchSv 0
        lh ru db write /brSup/ul/enableAntennaBranchSv 0
        lh ru db prod save
        lh ru restart
        """,
    "check_ABS":
        #function: 查看ABS | Check ABS status
        """
        lh ru db list /*/enableAntennaBranchSv
        """,
}

