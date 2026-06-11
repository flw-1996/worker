ISAC_4TDM_CMCC_3cell_gnb1_14sym_100M_60M_Sensing100M_TEMPLATES = {
    "config_ISAC_3cell_gnb1_14sym_100M_60M_Sensing100M":
        # function: 配置3小区gnb1的ISAC功能，14symbol sensing，1RU双小区(100M+60M)，通信和感知共存，感知带宽100M | configure ISAC for 3-cell gNB1 (3-cell config) with 14-symbol sensing and 1RU dual-cell (100M+60M) with comm and sensing on both cells, sensing BW 100M
        # celldu: 小区DU匹配模式, nRCellDUId: NR小区DU标识, nrPCI: NR物理小区标识
        # jcasRef: NRCellDUAppendix指向JcasAppendix的引用
        # sensingPulseNum: sensing脉冲数量, sensingScanInterval: 扫描间隔, sensingPulseInterval: 脉冲间隔
        # sensingVLANOffset: VLAN偏移值，每个小区不同
        # sensingPowerOffset: 功率偏移值，单位0.1dB
        # sensingBandWidth: sensing信号带宽（0=100M, 1=前半50M, 2=后半50M）
        # sensingSeqId: BB用于Tx/Rx sensing信号的序列ID
        # sensingSfnStart: sensing信号起始SFN（每个snapshot 160ms，即16个SFN）
        # sensingSlotStart: sensing信号起始slot
        # sensingBeamIndex: sensing波束索引（10~13, 20~23, 30~33）
        # sensingSymbInSlot: 14bit位图，指示slot中哪些symbol用于sensing
        # sensingType: 0=Tx, 1=Rx, 2=Muting
        # sensingTxCellPCI: Rx类型时指定对应Tx小区的PCI
        # sensingResourceRef: 指向SensingResourceAppendix的引用列表
        # ssbTimeShiftEnabled: true=启用SSB时移（sensing不使用最后7个symbol时需开启）
        # sensingConnectionMode: 1=TN_IDL_C（三个小区共用）, 3=TN_IDL_A_1/2/3（每个小区独立）
        # jcasEnabled: 1=启用, false=禁用
        """
        confbld+


        bl cell
        bl sector


        set . jcasEnabled false
        set . sensingResourceRef
        set . jcasRef

        ldel Appendix=


        unset all
        ma CELLDU celldu=[123456]$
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

        cr GNBDUFunction=1,NRCellDU=4,NRCellDUAppendix=1
        cr GNBDUFunction=1,NRCellDU=5,NRCellDUAppendix=1
        cr GNBDUFunction=1,NRCellDU=6,NRCellDUAppendix=1


        cr GNBDUFunction=1,JcasAppendix=1
        cr GNBDUFunction=1,JcasAppendix=2
        cr GNBDUFunction=1,JcasAppendix=3

        cr GNBDUFunction=1,JcasAppendix=4
        cr GNBDUFunction=1,JcasAppendix=5
        cr GNBDUFunction=1,JcasAppendix=6


        cr GNBDUFunction=1,GNBDUFunctionAppendix=1


        set GNBDUFunction=1,NRCellDU=1,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=1
        set GNBDUFunction=1,NRCellDU=2,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=2
        set GNBDUFunction=1,NRCellDU=3,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=3

        set GNBDUFunction=1,NRCellDU=4,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=4
        set GNBDUFunction=1,NRCellDU=5,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=5
        set GNBDUFunction=1,NRCellDU=6,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=6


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

        cr GNBDUFunction=1,SensingResourceAppendix=4-01
        cr GNBDUFunction=1,SensingResourceAppendix=4-02
        cr GNBDUFunction=1,SensingResourceAppendix=4-03
        cr GNBDUFunction=1,SensingResourceAppendix=4-04
        cr GNBDUFunction=1,SensingResourceAppendix=4-05
        cr GNBDUFunction=1,SensingResourceAppendix=4-06
        cr GNBDUFunction=1,SensingResourceAppendix=4-07
        cr GNBDUFunction=1,SensingResourceAppendix=4-08
        cr GNBDUFunction=1,SensingResourceAppendix=4-09
        cr GNBDUFunction=1,SensingResourceAppendix=4-10
        cr GNBDUFunction=1,SensingResourceAppendix=4-11
        cr GNBDUFunction=1,SensingResourceAppendix=4-12

        cr GNBDUFunction=1,SensingResourceAppendix=5-01
        cr GNBDUFunction=1,SensingResourceAppendix=5-02
        cr GNBDUFunction=1,SensingResourceAppendix=5-03
        cr GNBDUFunction=1,SensingResourceAppendix=5-04
        cr GNBDUFunction=1,SensingResourceAppendix=5-05
        cr GNBDUFunction=1,SensingResourceAppendix=5-06
        cr GNBDUFunction=1,SensingResourceAppendix=5-07
        cr GNBDUFunction=1,SensingResourceAppendix=5-08
        cr GNBDUFunction=1,SensingResourceAppendix=5-09
        cr GNBDUFunction=1,SensingResourceAppendix=5-10
        cr GNBDUFunction=1,SensingResourceAppendix=5-11
        cr GNBDUFunction=1,SensingResourceAppendix=5-12

        cr GNBDUFunction=1,SensingResourceAppendix=6-01
        cr GNBDUFunction=1,SensingResourceAppendix=6-02
        cr GNBDUFunction=1,SensingResourceAppendix=6-03
        cr GNBDUFunction=1,SensingResourceAppendix=6-04
        cr GNBDUFunction=1,SensingResourceAppendix=6-05
        cr GNBDUFunction=1,SensingResourceAppendix=6-06
        cr GNBDUFunction=1,SensingResourceAppendix=6-07
        cr GNBDUFunction=1,SensingResourceAppendix=6-08
        cr GNBDUFunction=1,SensingResourceAppendix=6-09
        cr GNBDUFunction=1,SensingResourceAppendix=6-10
        cr GNBDUFunction=1,SensingResourceAppendix=6-11
        cr GNBDUFunction=1,SensingResourceAppendix=6-12


        set JcasAppendix= sensingPulseNum 64
        set JcasAppendix= sensingScanInterval 96
        set JcasAppendix= sensingPulseInterval 5


        set JcasAppendix=1 sensingVLANOffset 0
        set JcasAppendix=2 sensingVLANOffset 1
        set JcasAppendix=3 sensingVLANOffset 2


        set . sensingPowerOffset -50


        setm GNBDUFunction=1,SensingResourceAppendix=1-01 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-02 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256  sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-03 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=1-04 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256  sensingType 0

        setm GNBDUFunction=1,SensingResourceAppendix=1-05 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=1-06 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=1-07 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=1-08 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[2]

        setm GNBDUFunction=1,SensingResourceAppendix=1-09 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=1-10 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=1-11 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80   sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=1-12 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80   sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[3]

        setm GNBDUFunction=1,SensingResourceAppendix=2-01 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=2-02 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=2-03 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=2-04 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[1]

        setm GNBDUFunction=1,SensingResourceAppendix=2-05 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-06 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-07 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=2-08 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 0

        setm GNBDUFunction=1,SensingResourceAppendix=2-09 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=2-10 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=2-11 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[3]
        setm GNBDUFunction=1,SensingResourceAppendix=2-12 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[3]

        setm GNBDUFunction=1,SensingResourceAppendix=3-01 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127    sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=3-02 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256  sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=3-03 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127    sensingType 1 sensingTxCellPCI $pci[1]
        setm GNBDUFunction=1,SensingResourceAppendix=3-04 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256  sensingType 1 sensingTxCellPCI $pci[1]

        setm GNBDUFunction=1,SensingResourceAppendix=3-05 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127     sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=3-06 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256   sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=3-07 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127     sensingType 1 sensingTxCellPCI $pci[2]
        setm GNBDUFunction=1,SensingResourceAppendix=3-08 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256   sensingType 1 sensingTxCellPCI $pci[2]

        setm GNBDUFunction=1,SensingResourceAppendix=3-09 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-10 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256  sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-11 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=3-12 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256  sensingType 0


        setm GNBDUFunction=1,SensingResourceAppendix=4-01 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=4-02 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256  sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=4-03 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=4-04 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256  sensingType 0

        setm GNBDUFunction=1,SensingResourceAppendix=4-05 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[5]
        setm GNBDUFunction=1,SensingResourceAppendix=4-06 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[5]
        setm GNBDUFunction=1,SensingResourceAppendix=4-07 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[5]
        setm GNBDUFunction=1,SensingResourceAppendix=4-08 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[5]

        setm GNBDUFunction=1,SensingResourceAppendix=4-09 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[6]
        setm GNBDUFunction=1,SensingResourceAppendix=4-10 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[6]
        setm GNBDUFunction=1,SensingResourceAppendix=4-11 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80   sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[6]
        setm GNBDUFunction=1,SensingResourceAppendix=4-12 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80   sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[6]

        setm GNBDUFunction=1,SensingResourceAppendix=5-01 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[4]
        setm GNBDUFunction=1,SensingResourceAppendix=5-02 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[4]
        setm GNBDUFunction=1,SensingResourceAppendix=5-03 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[4]
        setm GNBDUFunction=1,SensingResourceAppendix=5-04 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[4]

        setm GNBDUFunction=1,SensingResourceAppendix=5-05 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=5-06 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=5-07 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=5-08 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 0

        setm GNBDUFunction=1,SensingResourceAppendix=5-09 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[6]
        setm GNBDUFunction=1,SensingResourceAppendix=5-10 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[6]
        setm GNBDUFunction=1,SensingResourceAppendix=5-11 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127   sensingType 1 sensingTxCellPCI $pci[6]
        setm GNBDUFunction=1,SensingResourceAppendix=5-12 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256 sensingType 1 sensingTxCellPCI $pci[6]

        setm GNBDUFunction=1,SensingResourceAppendix=6-01 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127    sensingType 1 sensingTxCellPCI $pci[4]
        setm GNBDUFunction=1,SensingResourceAppendix=6-02 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 0   sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256  sensingType 1 sensingTxCellPCI $pci[4]
        setm GNBDUFunction=1,SensingResourceAppendix=6-03 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127    sensingType 1 sensingTxCellPCI $pci[4]
        setm GNBDUFunction=1,SensingResourceAppendix=6-04 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 16  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256  sensingType 1 sensingTxCellPCI $pci[4]

        setm GNBDUFunction=1,SensingResourceAppendix=6-05 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127     sensingType 1 sensingTxCellPCI $pci[5]
        setm GNBDUFunction=1,SensingResourceAppendix=6-06 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 32  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256   sensingType 1 sensingTxCellPCI $pci[5]
        setm GNBDUFunction=1,SensingResourceAppendix=6-07 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127     sensingType 1 sensingTxCellPCI $pci[5]
        setm GNBDUFunction=1,SensingResourceAppendix=6-08 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 48  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256   sensingType 1 sensingTxCellPCI $pci[5]

        setm GNBDUFunction=1,SensingResourceAppendix=6-09 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 10 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=6-10 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 64  sensingSlotStart 0 sensingBeamIndex 11 sensingSymbInSlot 16256  sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=6-11 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 12 sensingSymbInSlot 127    sensingType 0
        setm GNBDUFunction=1,SensingResourceAppendix=6-12 sensingBandWidth 0 sensingSeqId 1 sensingSfnStart 80  sensingSlotStart 0 sensingBeamIndex 13 sensingSymbInSlot 16256  sensingType 0


        set GNBDUFunction=1,JcasAppendix=1 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=1-01 GNBDUFunction=1,SensingResourceAppendix=1-02 GNBDUFunction=1,SensingResourceAppendix=1-03 GNBDUFunction=1,SensingResourceAppendix=1-04 GNBDUFunction=1,SensingResourceAppendix=1-05 GNBDUFunction=1,SensingResourceAppendix=1-06 GNBDUFunction=1,SensingResourceAppendix=1-07 GNBDUFunction=1,SensingResourceAppendix=1-08 GNBDUFunction=1,SensingResourceAppendix=1-09 GNBDUFunction=1,SensingResourceAppendix=1-10 GNBDUFunction=1,SensingResourceAppendix=1-11 GNBDUFunction=1,SensingResourceAppendix=1-12
        set GNBDUFunction=1,JcasAppendix=2 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=2-01 GNBDUFunction=1,SensingResourceAppendix=2-02 GNBDUFunction=1,SensingResourceAppendix=2-03 GNBDUFunction=1,SensingResourceAppendix=2-04 GNBDUFunction=1,SensingResourceAppendix=2-05 GNBDUFunction=1,SensingResourceAppendix=2-06 GNBDUFunction=1,SensingResourceAppendix=2-07 GNBDUFunction=1,SensingResourceAppendix=2-08 GNBDUFunction=1,SensingResourceAppendix=2-09 GNBDUFunction=1,SensingResourceAppendix=2-10 GNBDUFunction=1,SensingResourceAppendix=2-11 GNBDUFunction=1,SensingResourceAppendix=2-12
        set GNBDUFunction=1,JcasAppendix=3 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=3-01 GNBDUFunction=1,SensingResourceAppendix=3-02 GNBDUFunction=1,SensingResourceAppendix=3-03 GNBDUFunction=1,SensingResourceAppendix=3-04 GNBDUFunction=1,SensingResourceAppendix=3-05 GNBDUFunction=1,SensingResourceAppendix=3-06 GNBDUFunction=1,SensingResourceAppendix=3-07 GNBDUFunction=1,SensingResourceAppendix=3-08 GNBDUFunction=1,SensingResourceAppendix=3-09 GNBDUFunction=1,SensingResourceAppendix=3-10 GNBDUFunction=1,SensingResourceAppendix=3-11 GNBDUFunction=1,SensingResourceAppendix=3-12

        set GNBDUFunction=1,JcasAppendix=4 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=4-01 GNBDUFunction=1,SensingResourceAppendix=4-02 GNBDUFunction=1,SensingResourceAppendix=4-03 GNBDUFunction=1,SensingResourceAppendix=4-04 GNBDUFunction=1,SensingResourceAppendix=4-05 GNBDUFunction=1,SensingResourceAppendix=4-06 GNBDUFunction=1,SensingResourceAppendix=4-07 GNBDUFunction=1,SensingResourceAppendix=4-08 GNBDUFunction=1,SensingResourceAppendix=4-09 GNBDUFunction=1,SensingResourceAppendix=4-10 GNBDUFunction=1,SensingResourceAppendix=4-11 GNBDUFunction=1,SensingResourceAppendix=4-12
        set GNBDUFunction=1,JcasAppendix=5 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=5-01 GNBDUFunction=1,SensingResourceAppendix=5-02 GNBDUFunction=1,SensingResourceAppendix=5-03 GNBDUFunction=1,SensingResourceAppendix=5-04 GNBDUFunction=1,SensingResourceAppendix=5-05 GNBDUFunction=1,SensingResourceAppendix=5-06 GNBDUFunction=1,SensingResourceAppendix=5-07 GNBDUFunction=1,SensingResourceAppendix=5-08 GNBDUFunction=1,SensingResourceAppendix=5-09 GNBDUFunction=1,SensingResourceAppendix=5-10 GNBDUFunction=1,SensingResourceAppendix=5-11 GNBDUFunction=1,SensingResourceAppendix=5-12
        set GNBDUFunction=1,JcasAppendix=6 sensingResourceRef GNBDUFunction=1,SensingResourceAppendix=6-01 GNBDUFunction=1,SensingResourceAppendix=6-02 GNBDUFunction=1,SensingResourceAppendix=6-03 GNBDUFunction=1,SensingResourceAppendix=6-04 GNBDUFunction=1,SensingResourceAppendix=6-05 GNBDUFunction=1,SensingResourceAppendix=6-06 GNBDUFunction=1,SensingResourceAppendix=6-07 GNBDUFunction=1,SensingResourceAppendix=6-08 GNBDUFunction=1,SensingResourceAppendix=6-09 GNBDUFunction=1,SensingResourceAppendix=6-10 GNBDUFunction=1,SensingResourceAppendix=6-11 GNBDUFunction=1,SensingResourceAppendix=6-12


        # while not use last 7 symbol, should disable below mom


        set . ssbTimeShiftEnabled true


        scw RP1856:1,RP2477:3
        scw RP2480:1,RP2481:0,RP2482:33769,RP750:1
        labsysconwrite RP2477 3
        labsysconwrite RP2480 1

        # sensingConnectionMode, 1 for TN-C, 3 for TN-A


        set . sensingConnectionMode 3


        set . jcasEnabled 1


        deb sector
        deb celldu=[123456]$


        lt all


        confbld-
        """,
    "check_ISAC_3cell_gnb1_14sym_100M_60M_Sensing100M":
        # function: 检查配置 | check configuration
        # st cell: cell状态，是否enable
        # hget  .  Jcas: jcas是否enable
        # hget  .  sensing: sensing的配置
        """
        st cell
        hget  .  Jcas
        hget  .  sensing
        """,
}
