
DEGRADEDWITHOUTNOOPHIGHWLV1_TEMPLATES = {
    "config_DegradedWithoutNoopHighWLV1": 
        # function: 温度传感器降级测试(不含Noop高温工作负载WLV1) | Temperature sensor degraded state test (without Noop high workload WLV1)
        # tsName: 温度传感器名称(temperature sensor name), T_1a~T_4b: 温度阈值(temperature thresholds)
        """
        unset all
        
        $T_1a = 92000
        $T_1b = 93000
        $T_2a = 95000
        $T_2b = 95500
        $T_3a = 85000
        $T_3b = 83000
        $T_4a = 60000
        $T_4b = 41000
        
        $tsName = ts5
        $sensorId = 5
        
        $disabledCell = EUtranCell
        $enabledCell  = NRCellDU
        
        $disabledSector = ENodeBFunction=1,SectorCarrier=1
        $enabledSector  = GNBDUFunction=1,NRSectorCarrier=1
        
        # Temperature thresholds for the sensor
        # Name              ID  Roles  Status  Temp  ENoLow   NoLow   ExLow  ExHigh  NoHigh  DegrHi  NoReHi  State
        # ts5                5  CEL      0x01    41     -20      -5       0      92      97      95      82  NORMAL
        
        run /proj/crbs/Rocket/AutomatedNodeTest/selnitstp00051/testScripts_autoCheck/checkFunctions.mos $tsName
        run /proj/crbs/Rocket/AutomatedNodeTest/selnitstp00051/testScripts_autoCheck/preTest.mos
        
        l+mm /dev/null
        
        mr unlockedCells
        ma unlockedCells EUtranCell|NRCellDU administrativeState UNLOCKED
        
        ! echo "0. Set WLV1 temp sensor to T_0, exceptional low < T_0 < exceptional high."
        # Set all temperature sensor values to 71 degrees
        run /proj/crbs/Rocket/AutomatedNodeTest/selnitstp00051/testScripts_autoCheck/setAllTemperatureSensors.mos 71000 120
        wait 1s
        
        # Expect from ts_status: The changed sensor's "state" should be "NORMAL"
        checkTsStatus $tsName NORMAL
        
        ! echo "1a. Set WLV1 temp sensor to T_1a (exceptional high <= T_1a < degrade high)."
        rhdc ts_faketemp $sensorId $T_1a 120
        wait 10s
        
        # Expect from ts_status: The changed sensor's "state" should be "EXCEP_HIGH"
        checkTsStatus $tsName EXCEP_HIGH
        
        # Expect from altk: Alarm "Temperature High" raised.
        checkAlarm FieldReplaceableUnit=DU Temperature High
        
        
        ! echo "1b. Set WLV1 temp sensor to T_1b (exceptional high <= T_1b < degrade high)."
        # Expect: No change.
        rhdc ts_faketemp $sensorId $T_1b 120
        wait 10s
        
        # Expect from ts_status: The changed sensor's "state" should be "EXCEP_HIGH"
        checkTsStatus $tsName EXCEP_HIGH
        
        # Expect from altk: Alarm "Temperature High" is still on.
        checkAlarm FieldReplaceableUnit=DU Temperature High
        
        
        ! echo "2a. Set WLV1 temp sensor to T_2a (degrade high <= T_2a < noop high)."
        #     Expect: Alarm "Temperature High" ceased, "Critical Temperature Performance Degraded" raised. Heat-sensitive and overused EMCAs turned off, and their related cells and sector carriers disabled.
        rhdc ts_faketemp $sensorId $T_2a 120
        wait 10s
        
        # Expect from ts_status: The changed sensor's "state" should be "DEGRADED"
        checkTsStatus $tsName DEGRADED
        
        # Expect from altk: Alarm "Temperature High" ceased, "Critical Temperature Performance Degraded" raised
        checkAlarm FieldReplaceableUnit=DU Critical Temperature Performance Degraded
        
        # Expect from bbps: Only EMCAs that are related to UNLOCKED & ENABLED cells & SCs are shown. Heat-sensitive and overused EMCAs shall not be shown.
        bbps
        
        # Expect from st cell: Heat-sensitive and overused EMCAs' related cells are DISABLED
        checkCells $enabledCell UNLOCKED ENABLED 5
        
        checkCells $disabledCell UNLOCKED DISABLED 5
        
        # Expect from st sectorcarrier: Heat-sensitive and overused EMCAs' related SCs are DISABLED
        checkSCs GNBDUFunction=1,NRSectorCarrier=1 UNLOCKED ENABLED 5
        
        checkSCs ENodeBFunction=1,SectorCarrier=1 NOADMINSTATUS DISABLED 5
        
        
        ! echo "2b. Set WLV1 temp sensor to T_2b (degrade high <= T_2b < noop high)."
        # Expect: No change.
        rhdc ts_faketemp $sensorId $T_2b 120
        wait 10s
        
        # Expect from ts_status: The changed sensor's "state" should be "DEGRADED"
        checkTsStatus $tsName DEGRADED
        
        # Expect from altk: Alarm "Critical Temperature Performance Degraded" is still on.
        checkAlarm FieldReplaceableUnit=DU Critical Temperature Performance Degraded
        
        
        ! echo "3a. Set WLV1 temp sensor to T_3a (no restoration high <= T_3a < (exceptional high - 3))."
        #     Expect: No change.
        rhdc ts_faketemp $sensorId $T_3a 120
        wait 10s
        
        # Expect from ts_status: The changed sensor's "state" should be "DEGRADED"
        checkTsStatus $tsName DEGRADED
        
        # Expect from altk: Alarm "Critical Temperature Performance Degraded" is still on.
        checkAlarm FieldReplaceableUnit=DU Critical Temperature Performance Degraded
        
        
        ! echo "3b. Set WLV1 temp sensor to T_3b (no restoration high <= T_3b < (exceptional high - 3))."
        #     Expect: No change.
        rhdc ts_faketemp $sensorId $T_3b 120
        wait 10s
        
        # Expect from ts_status: The changed sensor's "state" should be "DEGRADED"
        checkTsStatus $tsName DEGRADED
        
        # Expect from altk: Alarm "Critical Temperature Performance Degraded" is still on.
        checkAlarm FieldReplaceableUnit=DU Critical Temperature Performance Degraded
        
        
        ! echo "4a. Set WLV1 temp sensor to T_4a (T_4a < no restoration high)."
        # Expect: ""Critical Temperature Performance Degraded"" ceased. Previously turned-off EMCAs turned on, and their related cells and sector carriers re-enabled.
        rhdc ts_faketemp $sensorId $T_4a 120
        
        zget -t 45 unlockedCells operationalstate ENABLED
        if $returncode = 1
            print " ERROR: Failed to enable cell in 45 s after temperature state restored."
            return
        fi
        
        # Expect from ts_status: The changed sensor's "state" should be "NORMAL"
        checkTsStatus $tsName NORMAL
        
        # Expect from altk: Alarm "Critical Temperature Performance Degraded" is ceased.
        checkAlarm FieldReplaceableUnit=DU NOALARM
        
        # Expect from bbps: All EMCAs that are related to UNLOCKED & ENABLED cells & SCs are shown.
        bbps
        
        # Expect from st cell: All UNLOCKED cells are ENABLED.
        checkCells EUtranCell|NRCellDU UNLOCKED ENABLED 5
        
        # Expect from st sectorcarrier: All UNLOCKED SCs are ENABLED.
        checkSCs sectorcarrier UNLOCKED ENABLED 5
        
        
        ! echo "4b. Set WLV1 temp sensor to T_4b (T_4b < no restoration high)."
        # Expect: No change.
        rhdc ts_faketemp $sensorId $T_4b 120
        wait 10s
        
        run /proj/crbs/Rocket/AutomatedNodeTest/selnitstp00051/testScripts_autoCheck/postTest.mos $tsName
        
        l-
        unset all
        """,
}
