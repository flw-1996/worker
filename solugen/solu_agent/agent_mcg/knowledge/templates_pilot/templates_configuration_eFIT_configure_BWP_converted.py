# ==================== 转换后的独立字典 ====================

Configure_BWP_NR_C2_TDD_CELL_FBWP50M_PBWP40M = {
    "Configure_BWP_NR_C2_TDD_CELL_FBWP50M_PBWP40M":
        # function: NRCellDU, "NRCellDU is a C2 TDD cell"
        # SCS=15khz: 5M=25PRB, 10M=52PRB, 15M=79PRB, 20M=106PRB, 25M=133PRB, 30M=160PRB, 40M=216PRB, 50M=270PRB
        # SCS=30khz: 10M=24PRB, 15M=38PRB, 20M=51PRB, 25M=65PRB, 30M=78PRB, 40M=106PRB, 50M=133PRB, 60M=162PRB, 80M=217PRB, 90M=245PRB, 100M=273PRB
        # Configure BWP for NRcellDU PBWP 40MHz FBWP 50MHz, NR Dynamic Power Optimizer feature enabled
        # IMPORTANT: Only use this template if user explicitly specifies that NR Dynamic Power Optimizer feature needs to be enabled
                """
        set CXC4012607 featureState 1
        set CXC4012606 featureState 1
       
        cr GNBDUFunction=1,BWP=1
        cr GNBDUFunction=1,BWP=2
        cr GNBDUFunction=1,BWP=3  
        cr GNBDUFunction=1,BWP=4  
        cr GNBDUFunction=1,BWP=5  
        cr GNBDUFunction=1,BWP=6  
        cr GNBDUFunction=1,BWP=7  
        cr GNBDUFunction=1,BWP=8  
        cr GNBDUFunction=1,BWP=9  
        cr GNBDUFunction=1,BWP=10
 
        #set P-BWP
        set BWP=(1$|2|3|4|5|6) numberOfRBs <NumOfRBs|106>
        
        #set F-BWP
        set BWP=(7|8|9|10) numberOfRBs <NumOfRBs|133>

        #set InitialBwp
        set BWP isInitialBwp false
        set BWP=1$ isInitialBwp true
        set BWP=2 isInitialBwp true
 
        set BWP=2 bwpContext 1
        set BWP=4 bwpContext 1
        set BWP=6 bwpContext 1
        set BWP=8 bwpContext 1
        set BWP=10 bwpContext 1

        lset GNBDUFunction=1,NRCellDU=<cellId|4> bWPRef BWP=1 BWP=2
        wait 2

        cr1x GNBDUFunction=1,BWPSet=1
        cr1x BWPSet=1,BWPSetUeCfg=1
		
        crn1x BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=0
        BWPDlRef BWP=3
        BWPUlRef BWP=4
        userLabel 
        end
		
        set1x BWPSet=1 allBWPRegularRef BWP=3 BWP=4 BWP=5 BWP=6 BWP=7 BWP=8 BWP=9 BWP=10
        set1x GNBDUFunction=1,BWPSet=1 startBWPDlRef BWP=3
        set1x GNBDUFunction=1,BWPSet=1 startBWPUlRef BWP=4
        commit
		
		cr BWPSet=1,DynPowerOpt=1
		
        crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=1
        BWPDlRef BWP=5
        BWPUlRef BWP=6
        dynPowerOptRef BWPSet=1,DynPowerOpt=1
        userLabel 
        End
		
		setm . upDlThreshold 100 upUlThreshold 100
		
		crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=2
        BWPDlRef BWP=7
        BWPUlRef BWP=8
        userLabel 
        End

        crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=3
        BWPDlRef BWP=9
        BWPUlRef BWP=10
        dynPowerOptRef BWPSet=1,DynPowerOpt=1
        userLabel 
        End
        
		set NRCellDU=<CellId|4> bWPSetRef BWPSet=1

        set .   lowDlActivityTimer 500
        set .   lowUlActivityTimer 500
        """,
}

Configure_BWP_NR_C2_TDD_CELL_FBWP100M_PBWP40M = {
    "Configure_BWP_NR_C2_TDD_CELL_FBWP100M_PBWP40M":
        # function: NRCellDU, "NRCellDU is a C2 TDD cell"
        # SCS=15khz: 5M=25PRB, 10M=52PRB, 15M=79PRB, 20M=106PRB, 25M=133PRB, 30M=160PRB, 40M=216PRB, 50M=270PRB
        # SCS=30khz: 10M=24PRB, 15M=38PRB, 20M=51PRB, 25M=65PRB, 30M=78PRB, 40M=106PRB, 50M=133PRB, 60M=162PRB, 80M=217PRB, 90M=245PRB, 100M=273PRB
        # Configure BWP for NRcellDU PBWP 40MHz FBWP 100MHz, NR Dynamic Power Optimizer feature enabled
        # IMPORTANT: Only use this template if user explicitly specifies that NR Dynamic Power Optimizer feature needs to be enabled
                """
        set CXC4012607 featureState 1
        set CXC4012606 featureState 1
       
        cr GNBDUFunction=1,BWP=1
        cr GNBDUFunction=1,BWP=2
        cr GNBDUFunction=1,BWP=3  
        cr GNBDUFunction=1,BWP=4  
        cr GNBDUFunction=1,BWP=5  
        cr GNBDUFunction=1,BWP=6  
        cr GNBDUFunction=1,BWP=7  
        cr GNBDUFunction=1,BWP=8  
        cr GNBDUFunction=1,BWP=9  
        cr GNBDUFunction=1,BWP=10
 
        #set P-BWP
        set BWP=(1$|2|3|4|5|6) numberOfRBs <NumOfRBs|106>
        
        #set F-BWP
        set BWP=(7|8|9|10) numberOfRBs <NumOfRBs|273>

        #set InitialBwp
        set BWP isInitialBwp false
        set BWP=1$ isInitialBwp true
        set BWP=2 isInitialBwp true
 
        set BWP=2 bwpContext 1
        set BWP=4 bwpContext 1
        set BWP=6 bwpContext 1
        set BWP=8 bwpContext 1
        set BWP=10 bwpContext 1

        lset GNBDUFunction=1,NRCellDU=<cellId|5> bWPRef BWP=1 BWP=2
        wait 2

        cr1x GNBDUFunction=1,BWPSet=1
        cr1x BWPSet=1,BWPSetUeCfg=1
		
        crn1x BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=0
        BWPDlRef BWP=3
        BWPUlRef BWP=4
        userLabel 
        end
		
        set1x BWPSet=1 allBWPRegularRef BWP=3 BWP=4 BWP=5 BWP=6 BWP=7 BWP=8 BWP=9 BWP=10
        set1x GNBDUFunction=1,BWPSet=1 startBWPDlRef BWP=3
        set1x GNBDUFunction=1,BWPSet=1 startBWPUlRef BWP=4
        commit
		
		cr BWPSet=1,DynPowerOpt=1
		
        crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=1
        BWPDlRef BWP=5
        BWPUlRef BWP=6
        dynPowerOptRef BWPSet=1,DynPowerOpt=1
        userLabel 
        End
		
		setm . upDlThreshold 100 upUlThreshold 100
		
		crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=2
        BWPDlRef BWP=7
        BWPUlRef BWP=8
        userLabel 
        End

        crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=3
        BWPDlRef BWP=9
        BWPUlRef BWP=10
        dynPowerOptRef BWPSet=1,DynPowerOpt=1
        userLabel 
        End
        
		set NRCellDU=<CellId|5> bWPSetRef BWPSet=1

        set .   lowDlActivityTimer 500
        set .   lowUlActivityTimer 500
        """,
}

Configure_BWP_C2_NRCellDU_Dynamic_Power_Optimizer_disabled = {
    "Configure_BWP_C2_NRCellDU_Dynamic_Power_Optimizer_disabled":
        # function: configure NR common BWP when Dynamic Power Optimizer disabled | 配置基础,基本，简单的BWP当Dynamic Power Optimizer这个feature是关闭,不需要被打开的时候
        # IMPORTANT: Use this template if user does NOT specify that NR Dynamic Power Optimizer feature needs to be enabled
        # SCS=15khz: 5M=25PRB, 10M=52PRB, 15M=79PRB, 20M=106PRB, 25M=133PRB, 30M=160PRB, 40M=216PRB, 50M=270PRB
        # SCS=30khz: 10M=24PRB, 15M=38PRB, 20M=51PRB, 25M=65PRB, 30M=78PRB, 40M=106PRB, 50M=133PRB, 60M=162PRB, 80M=217PRB, 90M=245PRB, 100M=273PRB
                """
        set CXC4012606 featureState 1
       
        cr GNBDUFunction=1,BWP=1
        cr GNBDUFunction=1,BWP=2
        cr GNBDUFunction=1,BWP=3  
        cr GNBDUFunction=1,BWP=4  
        cr GNBDUFunction=1,BWP=5  
        cr GNBDUFunction=1,BWP=6

        
 
        #set P-BWP
        set BWP=(1$|2|3|4) numberOfRBs <NumOfRBs|106>
        
        #set F-BWP
        set BWP=(5|6) numberOfRBs <NumOfRBs|133>

        #set InitialBwp
        set BWP isInitialBwp false
        set BWP=1$ isInitialBwp true
        set BWP=2 isInitialBwp true
 
        set BWP=2 bwpContext 1
        set BWP=4 bwpContext 1
        set BWP=6 bwpContext 1

        lset GNBDUFunction=1,NRCellDU=<cellId|4> bWPRef BWP=1 BWP=2
        wait 2

        cr1x GNBDUFunction=1,BWPSet=1
        cr1x BWPSet=1,BWPSetUeCfg=1
		
        crn1x BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=0
        BWPDlRef BWP=3
        BWPUlRef BWP=4
        userLabel 
        end
		
        set1x BWPSet=1 allBWPRegularRef BWP=3 BWP=4 BWP=5 BWP=6
        set1x GNBDUFunction=1,BWPSet=1 startBWPDlRef BWP=3
        set1x GNBDUFunction=1,BWPSet=1 startBWPUlRef BWP=4
        commit
		
		crn BWPSet=1,BWPSetUeCfg=1,BWPSetCfg=1
        BWPDlRef BWP=5
        BWPUlRef BWP=6
        userLabel 
        End
        
		set NRCellDU=<CellId|4> bWPSetRef BWPSet=1
        """,
}

