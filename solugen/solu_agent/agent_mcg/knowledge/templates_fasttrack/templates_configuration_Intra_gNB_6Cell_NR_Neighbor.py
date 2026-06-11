
INTRA_GNB_6CELL_NR_NEIGHBOR_TEMPLATES = {
    "config_Intra_gNB_6Cell_NR_Neighbor":
        # function: gNB内6小区NR邻区关系配置(NRFreqRelation/NRCellRelation/IntraFreqMC) | Intra-gNB 6-cell NR neighbor relation configuration (NRFreqRelation/NRCellRelation/IntraFreqMC)
        """
        confbl+
        cr GNBCUCPFunction=1,NRNetwork=1
        false
        deb sec
        wait 15
        deb cell
        wait 5
        lt all
        lpr NRNetwork
        bl cell
        wait 5
        bl NRSectorCarrier
        wait 10
        cr GNBCUCPFunction=1,NRCellCU=8290140161,NRFreqRelation=1
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140161,NRCellRelation=1
        GNBCUCPFunction=1,NRCellCU=8290140162
        GNBCUCPFunction=1,NRCellCU=8290140161,NRFreqRelation=1
        cr GNBCUCPFunction=1,NRCellCU=8290140162,NRFreqRelation=1
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140162,NRCellRelation=1
        GNBCUCPFunction=1,NRCellCU=8290140163
        GNBCUCPFunction=1,NRCellCU=8290140162,NRFreqRelation=1
        cr GNBCUCPFunction=1,NRCellCU=8290140163,NRFreqRelation=1
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140163,NRCellRelation=1
        GNBCUCPFunction=1,NRCellCU=8290140164
        GNBCUCPFunction=1,NRCellCU=8290140163,NRFreqRelation=1
        cr GNBCUCPFunction=1,NRCellCU=8290140164,NRFreqRelation=1
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140164,NRCellRelation=1
        GNBCUCPFunction=1,NRCellCU=8290140165
        GNBCUCPFunction=1,NRCellCU=8290140164,NRFreqRelation=1
        cr GNBCUCPFunction=1,NRCellCU=8290140165,NRFreqRelation=1
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140165,NRCellRelation=1
        GNBCUCPFunction=1,NRCellCU=8290140166
        GNBCUCPFunction=1,NRCellCU=8290140165,NRFreqRelation=1
        cr GNBCUCPFunction=1,NRCellCU=8290140166,NRFreqRelation=1
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140166,NRCellRelation=1
        GNBCUCPFunction=1,NRCellCU=8290140165
        GNBCUCPFunction=1,NRCellCU=8290140166,NRFreqRelation=1
        cr GNBCUCPFunction=1,NRCellCU=8290140165,NRFreqRelation=2
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140165,NRCellRelation=2
        GNBCUCPFunction=1,NRCellCU=8290140164
        GNBCUCPFunction=1,NRCellCU=8290140165,NRFreqRelation=2
        cr GNBCUCPFunction=1,NRCellCU=8290140164,NRFreqRelation=2
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140164,NRCellRelation=2
        GNBCUCPFunction=1,NRCellCU=8290140163
        GNBCUCPFunction=1,NRCellCU=8290140164,NRFreqRelation=2
        cr GNBCUCPFunction=1,NRCellCU=8290140163,NRFreqRelation=2
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140163,NRCellRelation=2
        GNBCUCPFunction=1,NRCellCU=8290140162
        GNBCUCPFunction=1,NRCellCU=8290140163,NRFreqRelation=2
        cr GNBCUCPFunction=1,NRCellCU=8290140162,NRFreqRelation=2
        GNBCUCPFunction=1,NRNetwork=1,NRFrequency=633984-30-20-0-1
        cr GNBCUCPFunction=1,NRCellCU=8290140162,NRCellRelation=2
        GNBCUCPFunction=1,NRCellCU=8290140161
        GNBCUCPFunction=1,NRCellCU=8290140162,NRFreqRelation=2
        
        confbl+
        cr  GNBCUCPFunction=1,IntraFreqMC=1
        cr  GNBCUCPFunction=1,IntraFreqMC=1,IntraFreqMCCellProfile=1
        set NRCellCU=  intraFreqMCCellProfileRef IntraFreqMC=1,IntraFreqMCCellProfile=1
        set IntraFreqMC=1,IntraFreqMCCellProfile=1 rsrpBetterSpCell hysteresis=10,offset=30,timeToTrigger=640
        confbl-
        """,
    "check_Intra_gNB_6Cell_NR_Neighbor":
        # function: 检查邻区关系和IntraFreqMC配置结果 | Check neighbor relation and IntraFreqMC configuration results
        """
        lt all
        lpr NRFreqRelation=
        lpr NRCellRelation=
        get . nRFreq
        get . rsrpBetterSpCell
        get . intraFreqMCCellProfileRef
        """,
}
