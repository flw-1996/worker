# ==================== 转换后的独立字典 ====================

open_jcasEnabled = {
    "open_jcasEnabled":
        # function: open/enable jcasEnabled,打开/使能 Jcas开关
                """
        set NRCellDU=<scId|1>,NRCellDUAppendix=1 jcasEnabled true
        y
        """,
}

close_jcasEnabled = {
    "close_jcasEnabled":
        # function: close/disable jcasEnabled,关闭/去使能 Jcas开关
                """
        set NRCellDU=<scId|1>,NRCellDUAppendix=1 jcasEnabled false
        y
        """,
}

delete_sensingResourceRef = {
    "delete_sensingResourceRef":
        # function: delete/remove/empty sensingResourceRef,删除sensing资源绑定sensingResourceRef，绑定的资源为空. References to instances of SensingResourceAppendix MO. It includes the sensing resource configuration per beam per sensing type.  
                """
        set GNBDUFunction=1,JcasAppendix=<scId|1> sensingResourceRef
        y
        """,
}

delete_jcasRef = {
    "delete_jcasRef":
        # function: delete/remove/empty jcasRef,删除jcas资源绑定jcasRef，绑定的资源为空. If its empty, it means this cell doesnt have the capability to switch on sensing function
                """
        set GNBDUFunction=1,NRCellDU=<scId|1>,NRCellDUAppendix=1 jcasRef
        y
        """,
}

create_NRCellDUAppendix = {
    "create_NRCellDUAppendix":
        # function: create NRCellDUAppendix,创建NRCellDUAppendix,添加NRCellDUAppendix
                """
        cr GNBDUFunction=1,NRCellDU=<scId|1>,NRCellDUAppendix=1
        y
        """,
}

delete_NRCellDUAppendix = {
    "delete_NRCellDUAppendix":
        # function: delete/remove NRCellDUAppendix,删除NRCellDUAppendix
                """
        del GNBDUFunction=1,NRCellDU=<scId|1>,NRCellDUAppendix=1
        y
        """,
}

create_JcasAppendix = {
    "create_JcasAppendix":
        # function: create JcasAppendix,创建JcasAppendix,添加JcasAppendix
                """
        cr GNBDUFunction=1,JcasAppendix=<scId|1>
        y
        """,
}

delete_JcasAppendix = {
    "delete_JcasAppendix":
        # function: delete/remove JcasAppendix,删除JcasAppendix
                """
        del GNBDUFunction=1,JcasAppendix=<scId|1>
        y
        """,
}

create_GNBDUFunctionAppendix = {
    "create_GNBDUFunctionAppendix":
        # function: create GNBDUFunctionAppendix,创建GNBDUFunctionAppendix,添加GNBDUFunctionAppendix
                """
        cr GNBDUFunction=1,GNBDUFunctionAppendix=1
        y
        """,
}

delete_GNBDUFunctionAppendix = {
    "delete_GNBDUFunctionAppendix":
        # function: delete/remove GNBDUFunctionAppendix,删除GNBDUFunctionAppendix
                """
        del GNBDUFunction=1,GNBDUFunctionAppendix=1
        y
        """,
}

connect_NRCellDUAppendix_and_JcasAppendix = {
    "connect_NRCellDUAppendix_and_JcasAppendix":
        # function: create JcasAppendix,创建JcasAppendix,添加JcasAppendix
                """
        set GNBDUFunction=1,NRCellDU=<scId|1>,NRCellDUAppendix=1 jcasRef GNBDUFunction=1,JcasAppendix=<scId|1>
        y
        """,
}

set_sensingPulseNum = {
    "set_sensingPulseNum":
        # function: Number of sensing pulse per cell,设置，修改sensing pulse
        # CRITICAL: Range: 0 to 1000
                """
        set JcasAppendix=<scId|1> sensingPulseNum 64
        """,
}

set_sensingScanInterval = {
    "set_sensingScanInterval":
        # function: Interval of scanning sensing signal,设置，修改Interval of scanning
        # CRITICAL: Range: 10 to 1000
                """
        set JcasAppendix=<scId|1> sensingScanInterval 96
        """,
}

set_sensingPulseInterval = {
    "set_sensingPulseInterval":
        # function: Interval of sensing pulse,设置，修改Interval of sensing pulse
        # CRITICAL: Default=2 ,Range: 1 to 20; Unit: slot (i.e. one slot, which is 0.5ms in TDD using Chinese TDD Pattern)
                """
        set JcasAppendix=<scId|1> sensingPulseInterval 5
        """,
}

set_sensingVLANOffset = {
    "set_sensingVLANOffset":
        # function: VLAN offset index of the sensing cell,设置，修改VLAN offset
        # CRITICAL: Range: 0 to 2
                """
        set JcasAppendix=<scId|1> sensingVLANOffset 0
        set JcasAppendix=<scId|2> sensingVLANOffset 1
        set JcasAppendix=<scId|3> sensingVLANOffset 2
        """,
}

set_sensingPowerOffset = {
    "set_sensingPowerOffset":
        # function: It's the power reduction of sensing transmitting power to avoid strong self-interference.Unit:0.1dB,设置，修改sensingPowerOffset
        # CRITICAL: Range: -180 to 100
                """
        set JcasAppendix=<scId|1> sensingPowerOffset -50
        """,
}

set_sensingConnectionMode = {
    "set_sensingConnectionMode":
        # function: It defines the IDLe connection options.设置，修改sensingConnectionMode
        # function:1: IDLe connection option1: TN_IDL_C for three cells
        # function:2: IDLe connection option2: TN_IDL_A_1 and TN_IDL_A_2 for the two EMCA respectively
        # function:3: IDLe connection option3: TN_IDL_A_1/2/3 for the three cells respectively
        # function:4: IDLe connection option4: TN_IDL_A_1/2/3/4, grouped with resource index for the three cells
        # CRITICAL: Range: 1 to 4，Default=3
                """
        set GNBDUFunctionAppendix=1 sensingConnectionMode 3
        """,
}

