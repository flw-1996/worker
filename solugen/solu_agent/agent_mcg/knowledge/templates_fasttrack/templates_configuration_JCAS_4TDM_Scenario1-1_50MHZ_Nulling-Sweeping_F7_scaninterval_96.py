JCAS_4TDM_SCENARIO1_1_50MHZ_NULLING_SWEEPING_F7_SCANINTERVAL_96_TEMPLATES = {
    "config_4TDM_Scenario1_1_50MHZ_Nulling_Sweeping_F7_scaninterval_96": 
        # function: 配置JCAS 4TDM场景1-1, 50MHz Nulling-Sweeping F7, 扫描间隔96, 3小区感知资源配置 | Configure JCAS 4TDM Scenario1-1 with 50MHz Nulling-Sweeping F7 and scan interval 96, 3-cell sensing resource config
        # sensingConnectionMode: 感知连接模式(1=TN-C, 3=TN-A), jcasEnabled: JCAS使能(0=off, 1=on)
        """
        confbld+
        
        bl cell
        bl sector
        
        set . jcasEnabled false
        set . sensingResourceRef
        set . jcasRef
        
        ldel Appendix=
        
        
        unset all
        ma CELLDU celldu=[123]$
        for $mo in CELLDU
            $celldu = ldn($mo)
            unset $cellid
            # get $celldu duCellID > $cellid
            get $celldu$ nRCellDUId > $cellid
            get $celldu$ nrPCI > $pci[$cellid]
        done
        
        cr GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1
        cr GNBDUFunction=1,NRCellDU=2,NRCellDUAppendix=1
        cr GNBDUFunction=1,NRCellDU=3,NRCellDUAppendix=1
        
        cr GNBDUFunction=1,JcasAppendix=1
        cr GNBDUFunction=1,JcasAppendix=2
        cr GNBDUFunction=1,JcasAppendix=3
        cr GNBDUFunction=1,GNBDUFunctionAppendix=1
        
        set GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=1
        set GNBDUFunction=1,NRCellDU=2,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=2
        set GNBDUFunction=1,NRCellDU=3,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=3
        
        cr GNBDUFunction=1,SensingResourceAppendix=1-01
        cr GNBDUFunction=1,SensingResourceAppendix=1-02
        cr GNBDUFunction=1,SensingResourceAppendix=1-03
        cr GNBDUFunction=1,SensingResourceAppendix=1-04
        cr GNBDUFunction=1,SensingResourceAppendix=1-05
        cr GNBDUFunction=1,SensingResourceAppendix=1-06
        cr GNBDUFunction=1,SensingResourceAppendix=1-07
        cr GNBDUFunction=1,SensingResourceAppendix=1-08
        cr GNBDUFunction=1,SensingResourceAppendix=1-09
        cr GNBDUFunction=1,SensingResourceAppendix=1-10
        cr GNBDUFunction=1,SensingResourceAppendix=1-11
        cr GNBDUFunction=1,SensingResourceAppendix=1-12
        cr GNBDUFunction=1,SensingResourceAppendix=1-13
        cr GNBDUFunction=1,SensingResourceAppendix=1-14
        cr GNBDUFunction=1,SensingResourceAppendix=1-15
        cr GNBDUFunction=1,SensingResourceAppendix=1-16
        cr GNBDUFunction=1,SensingResourceAppendix=1-17
        cr GNBDUFunction=1,SensingResourceAppendix=1-18
        
        
        
        cr GNBDUFunction=1,SensingResourceAppendix=2-01
        cr GNBDUFunction=1,SensingResourceAppendix=2-02
        cr GNBDUFunction=1,SensingResourceAppendix=2-03
        cr GNBDUFunction=1,SensingResourceAppendix=2-04
        cr GNBDUFunction=1,SensingResourceAppendix=2-05
        cr GNBDUFunction=1,SensingResourceAppendix=2-06
        cr GNBDUFunction=1,SensingResourceAppendix=2-07
        cr GNBDUFunction=1,SensingResourceAppendix=2-08
        cr GNBDUFunction=1,SensingResourceAppendix=2-09
        cr GNBDUFunction=1,SensingResourceAppendix=2-10
        cr GNBDUFunction=1,SensingResourceAppendix=2-11
        cr GNBDUFunction=1,SensingResourceAppendix=2-12
        cr GNBDUFunction=1,SensingResourceAppendix=2-13
        cr GNBDUFunction=1,SensingResourceAppendix=2-14
        cr GNBDUFunction=1,SensingResourceAppendix=2-15
        cr GNBDUFunction=1,SensingResourceAppendix=2-16
        cr GNBDUFunction=1,SensingResourceAppendix=2-17
        cr GNBDUFunction=1,SensingResourceAppendix=2-18
        
        
        cr GNBDUFunction=1,SensingResourceAppendix=3-01
        cr GNBDUFunction=1,SensingResourceAppendix=3-02
        cr GNBDUFunction=1,SensingResourceAppendix=3-03
        cr GNBDUFunction=1,SensingResourceAppendix=3-04
        cr GNBDUFunction=1,SensingResourceAppendix=3-05
        cr GNBDUFunction=1,SensingResourceAppendix=3-06
        cr GNBDUFunction=1,SensingResourceAppendix=3-07
        cr GNBDUFunction=1,SensingResourceAppendix=3-08
        cr GNBDUFunction=1,SensingResourceAppendix=3-09
        cr GNBDUFunction=1,SensingResourceAppendix=3-10
        cr GNBDUFunction=1,SensingResourceAppendix=3-11
        cr GNBDUFunction=1,SensingResourceAppendix=3-12
        cr GNBDUFunction=1,SensingResourceAppendix=3-13
        cr GNBDUFunction=1,SensingResourceAppendix=3-14
        cr GNBDUFunction=1,SensingResourceAppendix=3-15
        cr GNBDUFunction=1,SensingResourceAppendix=3-16
        cr GNBDUFunction=1,SensingResourceAppendix=3-17
        cr GNBDUFunction=1,SensingResourceAppendix=3-18
        
        
        
        set JcasAppendix= sensingPulseNum 64
        set JcasAppendix= sensingScanInterval 96
        set JcasAppendix= sensingPulseInterval 5
        
        set JcasAppendix=1 sensingVLANOffset 0
        set JcasAppendix=2 sensingVLANOffset 1
        set JcasAppendix=3 sensingVLANOffset 2
        
        set . sensingPowerOffset 50
        
        
        
        setm GNBDUFunction=1,SensingResourceAppendix=1-01 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot 3    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-02 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot 14   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-03 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot 3   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-04 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot 14  sensingType 0
        																   
        setm GNBDUFunction=1,SensingResourceAppendix=1-05 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 30 sensingSymbInSlot 24   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-06 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 31 sensingSymbInSlot 112  sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-07 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 32 sensingSymbInSlot 24   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-08 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 33 sensingSymbInSlot 112  sensingType 0
        
        setm GNBDUFunction=1,SensingResourceAppendix=1-09 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot 3   sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=1-10 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot 14  sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=1-11 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot 3   sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=1-12 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot 14  sensingType 1 sensingTxCellPCI $pci[2]
        
        setm GNBDUFunction=1,SensingResourceAppendix=1-13 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot 3   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=1-14 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot 14  sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=1-15 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot 3   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=1-16 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot 14  sensingType 1 sensingTxCellPCI $pci[3]
        
        setm GNBDUFunction=1,SensingResourceAppendix=1-17 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex  0 sensingSymbInSlot 16383   sensingType 2
        setm GNBDUFunction=1,SensingResourceAppendix=1-18 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex  0 sensingSymbInSlot 16383   sensingType 2 
        
        
        
        
        
        
        
        setm GNBDUFunction=1,SensingResourceAppendix=2-01 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot  3     sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=2-02 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot  14    sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=2-03 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot  3     sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=2-04 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot  14    sensingType 1 sensingTxCellPCI $pci[1]
        																																								 
        setm GNBDUFunction=1,SensingResourceAppendix=2-05 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot 3    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-06 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot 14   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-07 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot 3    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-08 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot 14   sensingType 0
        																																								 
        setm GNBDUFunction=1,SensingResourceAppendix=2-09 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 30 sensingSymbInSlot 24    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-10 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 31 sensingSymbInSlot 112   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-11 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 32 sensingSymbInSlot 24    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-12 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 33 sensingSymbInSlot 112   sensingType 0
        																																								 
        setm GNBDUFunction=1,SensingResourceAppendix=2-13 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot 24    sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=2-14 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot 112   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=2-15 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot 24    sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=2-16 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot 112   sensingType 1 sensingTxCellPCI $pci[3]
                                                                           
        setm GNBDUFunction=1,SensingResourceAppendix=2-17 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 0 sensingSymbInSlot 16383   sensingType 2
        setm GNBDUFunction=1,SensingResourceAppendix=2-18 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64 sensingSlotStart 0 sensingBeamIndex  0 sensingSymbInSlot 16383   sensingType 2 
        
        
        setm GNBDUFunction=1,SensingResourceAppendix=3-01 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 30 sensingSymbInSlot  24    sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=3-02 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 31 sensingSymbInSlot  112   sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=3-03 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 32 sensingSymbInSlot  24    sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=3-04 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 33 sensingSymbInSlot  112   sensingType 1 sensingTxCellPCI $pci[1]
        																																								 
        setm GNBDUFunction=1,SensingResourceAppendix=3-05 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 48 sensingSlotStart 0 sensingBeamIndex 30 sensingSymbInSlot  24    sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=3-06 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 48 sensingSlotStart 0 sensingBeamIndex 31 sensingSymbInSlot  112   sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=3-07 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 48 sensingSlotStart 0 sensingBeamIndex 32 sensingSymbInSlot  24    sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=3-08 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 48 sensingSlotStart 0 sensingBeamIndex 33 sensingSymbInSlot  112   sensingType 1 sensingTxCellPCI $pci[2]
        																																								 
        setm GNBDUFunction=1,SensingResourceAppendix=3-09 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 20 sensingSymbInSlot 3     sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-10 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 21 sensingSymbInSlot 14    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-11 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 22 sensingSymbInSlot 3     sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-12 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 23 sensingSymbInSlot 14    sensingType 0
        																																								 
        setm GNBDUFunction=1,SensingResourceAppendix=3-13 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 30 sensingSymbInSlot 24    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-14 sensingBandWidth 1 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 31 sensingSymbInSlot 112   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-15 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 32 sensingSymbInSlot 24    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-16 sensingBandWidth 2 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 33 sensingSymbInSlot 112   sensingType 0
        
        setm GNBDUFunction=1,SensingResourceAppendix=3-17 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0  sensingSlotStart 0 sensingBeamIndex  0 sensingSymbInSlot 16383   sensingType 2
        setm GNBDUFunction=1,SensingResourceAppendix=3-18 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32 sensingSlotStart 0 sensingBeamIndex  0 sensingSymbInSlot 16383   sensingType 2 
        
        
        
        set GNBDUFunction=1,JcasAppendix=1 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=1-01 GNBDUFunction=1,SensingResourceAppendix=1-02 GNBDUFunction=1,SensingResourceAppendix=1-03 GNBDUFunction=1,SensingResourceAppendix=1-04 GNBDUFunction=1,SensingResourceAppendix=1-05 GNBDUFunction=1,SensingResourceAppendix=1-06 GNBDUFunction=1,SensingResourceAppendix=1-07 GNBDUFunction=1,SensingResourceAppendix=1-08 GNBDUFunction=1,SensingResourceAppendix=1-09 GNBDUFunction=1,SensingResourceAppendix=1-10 GNBDUFunction=1,SensingResourceAppendix=1-11 GNBDUFunction=1,SensingResourceAppendix=1-12 GNBDUFunction=1,SensingResourceAppendix=1-13 GNBDUFunction=1,SensingResourceAppendix=1-14 GNBDUFunction=1,SensingResourceAppendix=1-15 GNBDUFunction=1,SensingResourceAppendix=1-16 GNBDUFunction=1,SensingResourceAppendix=1-17 GNBDUFunction=1,SensingResourceAppendix=1-18
        set GNBDUFunction=1,JcasAppendix=2 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=2-01 GNBDUFunction=1,SensingResourceAppendix=2-02 GNBDUFunction=1,SensingResourceAppendix=2-03 GNBDUFunction=1,SensingResourceAppendix=2-04 GNBDUFunction=1,SensingResourceAppendix=2-05 GNBDUFunction=1,SensingResourceAppendix=2-06 GNBDUFunction=1,SensingResourceAppendix=2-07 GNBDUFunction=1,SensingResourceAppendix=2-08 GNBDUFunction=1,SensingResourceAppendix=2-09 GNBDUFunction=1,SensingResourceAppendix=2-10 GNBDUFunction=1,SensingResourceAppendix=2-11 GNBDUFunction=1,SensingResourceAppendix=2-12 GNBDUFunction=1,SensingResourceAppendix=2-13 GNBDUFunction=1,SensingResourceAppendix=2-14 GNBDUFunction=1,SensingResourceAppendix=2-15 GNBDUFunction=1,SensingResourceAppendix=2-16 GNBDUFunction=1,SensingResourceAppendix=2-17 GNBDUFunction=1,SensingResourceAppendix=2-18
        set GNBDUFunction=1,JcasAppendix=3 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=3-01 GNBDUFunction=1,SensingResourceAppendix=3-02 GNBDUFunction=1,SensingResourceAppendix=3-03 GNBDUFunction=1,SensingResourceAppendix=3-04 GNBDUFunction=1,SensingResourceAppendix=3-05 GNBDUFunction=1,SensingResourceAppendix=3-06 GNBDUFunction=1,SensingResourceAppendix=3-07 GNBDUFunction=1,SensingResourceAppendix=3-08 GNBDUFunction=1,SensingResourceAppendix=3-09 GNBDUFunction=1,SensingResourceAppendix=3-10 GNBDUFunction=1,SensingResourceAppendix=3-11 GNBDUFunction=1,SensingResourceAppendix=3-12 GNBDUFunction=1,SensingResourceAppendix=3-13 GNBDUFunction=1,SensingResourceAppendix=3-14 GNBDUFunction=1,SensingResourceAppendix=3-15 GNBDUFunction=1,SensingResourceAppendix=3-16 GNBDUFunction=1,SensingResourceAppendix=3-17 GNBDUFunction=1,SensingResourceAppendix=3-18
        
        
        # while not use last 7 symbol, should disable below mom
        set . ssbTimeShiftEnabled true
        
        
        #scw RP2477:3,RP2634:32,RP2635:6,RP2637:0,RP2638:10,RP2640:0,RP2641:98,RP2642:0
        
        # sensingConnectionMode, 1 for TN-C, 3 for TN-A
        set . sensingConnectionMode 3
        
        set . jcasEnabled 1
        
        deb sector
        deb celldu=[123]$
        
        lt all
        
        confbld-
        """,
}
