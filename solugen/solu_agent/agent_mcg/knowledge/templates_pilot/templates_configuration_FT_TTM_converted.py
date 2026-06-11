# ==================== 转换后的独立字典 ====================

set_CP7_TTM_SC = {
    "set_CP7_TTM_SC":
        # function: set SystemConstants for TTM
                """
        labsysconwrite PP233 1
        labsysconwrite RC778 1
        labsysconwrite RP111 8 
        labsysconwrite RP112 1 
        labsysconwrite RP145 64 
        labsysconwrite RP15 800 
        labsysconwrite RP1532 800 
        labsysconwrite RP16 11 
        labsysconwrite RP1616 1 
        labsysconwrite RP24 5505024 
        labsysconwrite RP25 8 
        labsysconwrite RP2523 1 
        labsysconwrite RP27 400 
        labsysconwrite RP290 1 
        labsysconwrite RP291 24 
        labsysconwrite RP292 24 
        labsysconwrite RP335 12 
        labsysconwrite RP336 12 
        labsysconwrite RP354 0 
        labsysconwrite RP36 3 
        labsysconwrite RP37 13
        labsysconwrite RP418 2 
        labsysconwrite RP45 1600 
        labsysconwrite RP518 1 
        labsysconwrite RP522 1 
        labsysconwrite RP53 10 
        labsysconwrite RP6 40 
        labsysconwrite RP634 10000000 
        labsysconwrite RP7 80 
        labsysconwrite RP74 8211 
        labsysconwrite RP750 1 
        labsysconwrite RP78 61 
        labsysconwrite RP828 12 
        labsysconwrite RP829 120 
        labsysconwrite RP909 681066504 
        labsysconwrite RP915 2093304599 
        labsysconwrite RP929 9284 
        labsysconwrite RP930 9276 
        labsysconwrite RP97 1 
        labsysconwrite RP999 100
        labsysconwrite RP1050 996933697
        labsysconwrite RP1016 20
        labsysconwrite RP1014 10
        labsysconwrite RP1017 2
        labsysconwrite RP1015 4
        labsysconwrite RP1052 10000
        """,
}

add_CP8_TTM_SC = {
    "add_CP8_TTM_SC":
        # function: add SystemConstants for CP8 TTM
                """
        labsysconwrite RP2731 0    
        labsysconwrite PR998 0
        labsysconwrite RP2970 0
        labsysconwrite RP2255 0
        labsysconwrite RP2481 0
        """,
}

set_CP8_TTM_Mom = {
    "set_CP8_TTM_Mom":
        # function: set Mom for CP8 TTM
                """
        set . maxPf3Resources 4
        set PowerSaving=1 bbPowerSavingsEnabled true
        set SystemFunctions=1,Lm=1,FeatureState=CXC4012637 featureState 1
        
        crn ManagedElement=1,GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1
        linkAdaptationUeMode 3
        dlMcsTable 1
        end
        
        set GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1,DlLinkAdaptation=1 dlMaxMcsIndex 21
        set GNBDUFunction=1,UeCC=1,UeBb=1,UeBbProfile=Default,UeBbProfileUeCfg=Base linkAdaptationUeCfgRef ManagedElement=1,GNBDUFunction=1,UeCC=1,LinkAdaptation=1,LinkAdaptationUeCfg=1
        set . pZeroNomPuschGrant -86
        set . pZeroNomPucch -92
        set CUCP5qiTable=1,CUCP5qi=1 tPdcpDiscard 250
        """,
}

