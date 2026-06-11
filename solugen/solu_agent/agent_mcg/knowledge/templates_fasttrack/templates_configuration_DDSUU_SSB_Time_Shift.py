DDSUU_SSB_TIME_SHIFT_TEMPLATES = {
    "fasttrack_config_DDSUU_SSB_Time_Shift":
        # TC4: Feature Interaction with SSB Time Shift
        # SW: 1*BB6651 + 1*AIR6449(3.5G): CXP2010174_2-T318
        # UP path: /proj/lterbsFtp_up/up/unofficial/ft/20260306-CXP2010174_2-T318-baseon-R48B09-J45514-ezwante-md5/CXP2010174_2-T318.zip
        # Testers: Jinping Ren/Wei Chen
        # Description: Verify DDSUU pattern interaction with SSB Time Shift
        # Test Tools: 1 MTK-M80
        # Precondition: Cell1 Frequency 3.5G 100M bandwidth (Replace 4.9G cell)
        # Steps:
        #   Step1: Configure DDSUU for cell and set cell PCI is 127; configure rachpreambleformat value 0 and ssbTimeShiftEnabled true for cell
        #   Step2: Trigger UE random access to cells and collect logs
        #   Step3: Modify cell PCI value is 128 and retest Step1-Step2
        #   Step4: Modify cell PCI value is 129 and retest Step1-Step2
        # Expected Results:
        #   1. Verify SSB index 0/1/2 selection based on PCI
        #   2. Verify SIB1 in slot 5/6/7 with SS0=2
        #   3. Verify AC move to slot 1
        #   4. Verify Paging in slot 2/10/11/17 (firstPDCCH-MonitoringOccasionOfPO={2,6,7,11})
        #   5. Verify SIB1 PDSCH SLIV in special slot: row index=13 (S=1, L=6) for SS:10:2:2
        # function: 配置DDSUU模式并启用SSB Time Shift | Configure DDSUU pattern and enable SSB Time Shift
        """
        setm . tddSpecialSlotPattern 3 tddUlDlPattern 4
        set . rachpreambleformat 0
        set CXC4012634 featureState 1
        set CXC4012347 featureState 1
        set . ssbTimeShiftEnabled true
        crn GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1
        prachConfigIndexForCaoacity 159
        end
        set GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1 tddUlDlPatternForCapacity 5
        set GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1 tddSpecialSlotPatternForCapacity 2
        """,
    "fasttrack_config_DDSUU_Throughput":
        # TC: DDSUU Pattern Configure and Activate
        # Purpose: Verify DDSUU pattern could configure and activate success
        # Precondition:
        #   1. Cell1 Frequency 3.5G 100M bandwidth (Replace 4.9G cell)
        #   2. Core network status is enable.
        # Steps:
        #   Step1: Configure DDSUU for 3.5G cell
        #   Step2: Trigger UE access to cell and make DL/UL throughput for cell
        # Expected Result: DDSUU cells could configure success; UE could access to cells and cell throughput meet expectation.
        # Note: if config RP27:400, UL peak to 440M
        # function: 配置DDSUU并验证吞吐量 | Configure DDSUU and verify throughput
        """
        setm . tddSpecialSlotPattern 3 tddUlDlPattern 4
        set . rachpreambleformat 0
        set CXC4012634 featureState 1
        set . ssbTimeShiftEnabled true
        crn GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1
        prachConfigIndexForCaoacity 159
        end
        set GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1 tddUlDlPatternForCapacity 5
        set GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1 tddSpecialSlotPatternForCapacity 2
        """,
}
