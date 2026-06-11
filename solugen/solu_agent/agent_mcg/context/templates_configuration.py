
#有MOM配置增删改的情况叫 configuration
DU_CONFIGURATION_TEMPLATES = {
    "cleanup_all_config":
        # Clean up all cell/sector/relation DU configurations
        # WARNING: This will delete ALL cells, sectors, and relations
        """
        bl cell
        bl nrsec
        del EUtranCellRelation
        y
        del EUtranFreqRelation
        y
        del NRCellRelation
        y
        del NRFreqRelation
        y
        del ExternalNRCellCU
        y
        bl TermPointToGNodeB
        del TermPointToGNodeB
        y
        del ExternalGNBCUCPFunction
        y
        set1x . nrdcCgSwitchRef
        set1x . nrdcUlCgSwitchRef
        set1x . endcCgSwitchRef
        set1x . endcUlCgSwitchRef
        commit
        del ENodeBFunction=1,EUtranCellFDD=
        y
        del ENodeBFunction=1,EUtranCellTDD=
        y
        del GNBDUFunction=1,NRCellDU=
        y
        del GNBCUCPFunction=1,NRCellCU=
        y
        # Delete sectors
        del GNBDUFunction=1,NRSectorCarrier=
        y
        del ENodeBFunction=1,SectorCarrier=
        y
        del EUtraNetwork=1,EUtranFrequency=
        y
        del GNBCUCPFunction=1,NRNetwork=1,NRFrequency=
        y
        """,
    "delete_rilink": 
        # Delete/remove Rilink
        """
        del Equipment=1,RiLink=
        y
        """,
    "create_rilink": 
        # Create/set/add Rilink
        """
        crn Equipment=1,RiLink=<riLinkId|1>
            riPortRef1 FieldReplaceableUnit=<bpuId|BPU-1>,RiPort=<riPort1|A>
            riPortRef2 FieldReplaceableUnit=<aasId|AAS-1>,RiPort=<riPort2|DATA_1>
        end
        """,
    "delete_MME": 
        # function: delete/remove MME
        """
        del ENodeBFunction=1,TermPointToMme=<mmeId|1>
        y
        """,
    "create_MME": 
        # function: create MME
        """
        cr ENodeBFunction=1,TermPointToMme=<mmeId>
        set ENodeBFunction=1,TermPointToMme=<mmeId> ipAddress1 <ipAddress1|10.163.41.97>
        deb ENodeBFunction=1,TermPointToMme=<mmeId>
        """,
    "delete_AMF": 
        # function: delete/remove AMF
        """
        del ENodeBFunction=1,TermPointToAmf=<amfId|1>
        y
        """,
    "create_AMF": 
        # function: create MME
        """
        cr ENodeBFunction=1,TermPointToAmf=<amfId>
        set ENodeBFunction=1,TermPointToAmf=<amfId> ipAddress1 <ipAddress1|10.163.41.103>
        deb ENodeBFunction=1,TermPointToAmf=<amfId>
        """,
    "set_NR_sector_power": 
        # function: set NR sector power (configuredMaxTxPower)
        # CRITICAL: Value MUST be in mW (milliwatt), NOT dBm
        # Conversion: 10W=10000mW, 20W=20000mW, 40W=40000mW
        # Precondition: Lock cell and sector first
        """
        set NRSectorCarrier=<scId|1> configuredMaxTxPower 10000
        """,
    "set_LTE_earfcn": 
        # function: set/configure LTE earfcn
        """
            acc <tddOrFdd|EUtranCellFDD>=<cellId|1>  changeFrequency
            y
            <earfcndl>
        """,
    "set_NR_arfcn": 
        # function: set/configure NR arfcn
        """
            setm NRSectorCarrier=<scId|1>  arfcnDL <arfcnDL> arfcnUL <arfcnUL>
        """,
    "set_NR_Bandwidth": 
        # function: set/configure NR DL/UL BW/Bandwidth
        """
            setm NRSectorCarrier=<scId|1> bSChannelBwDL <bSChannelBwDL> bSChannelBwUL <bSChannelBwUL>
        """,
    "set_LTE_Bandwidth": 
        # function: set/configure LTE DL/UL BW/Bandwidth
        """
            setm <tddOrFdd|EUtranCellFDD>=<cellId|1> dlChannelBandwidth$ <dlChannelBandwidth> ulChannelBandwidth$ <ulChannelBandwidth>
        """,
     "set_LTE_TDDPattern": 
        # function: set/configure LTE TDD Pattern
        """
            setm EUtranCellTDD=<scId|1> subframeAssignment$ <subframeAssignment> specialSubframePattern$ <specialSubframePattern>
        """,
        "set_NR_TDDPattern": 
        # function: set/configure NR TDD Pattern
        """
            setm NRCellDU=<scId|1> tddUlDlPattern$ <tddUlDlPattern> tddSpecialSlotPattern$ <tddSpecialSlotPattern>
        """,
        "set_NR_subcarrierspacing": 
        # function: set/configure NR subcarrierspacing, 30 for TDD, 15 for FDD
        """
            setm NRCellDU=<scId|1> subCarrierSpacing$ <subCarrierSpacing> ssbSubCarrierSpacing$ <ssbSubCarrierSpacing>
        """,
        "set_NR_LTE_Coexistence": 
        # function: set/configure NR LTE Coexistence, true or false
        """
            set NRCellDU=<scId|1> nrLteCoexistence$ <true|false>
        """,
        "set_NR_secondaryCellOnly": 
        # function: set/configure NR secondaryCellOnly, to indicate if this cell can only be NSA or both NSA&SA, true or false
        """
            set NRCellDU=<scId|1> secondaryCellOnly$ <true|false>
        """,
        "config_NR_neighbor_cell": 
        # function: configure NR cells neighbor cell mutually
        """
        crn GNBCUCPFunction=1,NRCellCU=<cell1CUid>,NRFreqRelation=cell1-cell2                     
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=<cell2arfcnValueNRDl-cell2smtcScs|425070-15>
        end                                                                                     

        crn GNBCUCPFunction=1,NRCellCU=<cell2CUid>,NRFreqRelation=cell2-cell1
        nRFrequencyRef GNBCUCPFunction=1,NRNetwork=1,NRFrequency=<cell1arfcnValueNRDl-cell1smtcScs|396030-15>
        end                                                                                     
        
        crn GNBCUCPFunction=1,NRCellCU=<cell1CUid>,NRCellRelation=Cell1-Cell2                    
        nRCellRef GNBCUCPFunction=1,NRCellCU=<cell2CUid>
        nRFreqRelationRef GNBCUCPFunction=1,NRCellCU=<cell1CUid>,NRFreqRelation=cell1-cell2
        end
            
        crn GNBCUCPFunction=1,NRCellCU=<cell2CUid>,NRCellRelation=Cell2-Cell1 
        nRCellRef GNBCUCPFunction=1,NRCellCU=<cell1CUid>
        nRFreqRelationRef GNBCUCPFunction=1,NRCellCU=<cell2CUid>,NRFreqRelation=Cell2-Cell1
        end
        """,
}

NR_CELL_SECTOR_CONFIG_TEMPLATES = {
    
    "create_NR_sector": 
        # function: create/add/configure NR sector carrier
        # USER INPUT: <arfcnDL> <arfcnUL> <bSChannelBwDL|50> <bSChannelBwUL|50> bSChannelBwUL|bSChannelBwDL default 50M
        # DEFAULTS: configuredMaxTxPower=20000, sectorEquipmentFunctionRef=NodeSupport=1,SectorEquipmentFunction=AAS-1
        """
        crn GNBDUFunction=1,NRSectorCarrier=<sectorCarrierId|1>
            arfcnDL <arfcnDL>
            arfcnUL <arfcnUL>
            bSChannelBwDL <bSChannelBwDL|50>
            bSChannelBwUL <bSChannelBwUL|50>
            configuredMaxTxPower <power|20000>
            sectorEquipmentFunctionRef <equipmentId|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        end
        """,

    "create_NR_cell": 
        # function: create/add/configure NR cell
        # USER INPUT: <cellLocalId> <nRPCI> <nRTAC>
        # DEFAULTS: mcc=460, mnc=99, sd=3, sst=1, subCarrierSpacing=15
        """
        crn GNBDUFunction=1,NRCellDU=<cellName|Cell1>
            cellLocalId <cellLocalId>
            nRPCI <nRPCI>
            nRTAC <nRTAC>
            pLMNIdList mcc=<mcc|460>,mnc=<mnc|99>
            sNSSAIList sd=<sd|3>,sst=<sst|1>
            ssbSubCarrierSpacing <ssbSpacing|15>
            subCarrierSpacing <scSpacing|15>
            nRSectorCarrierRef <sectorCarrierId|GNBDUFunction=1,NRSectorCarrier=1>
            secondaryCellOnly <secondaryOnly|false>
        end
        """,
    "delete_NR_sector": 
        # function: delete/remove NR sector carrier
        """
        del GNBDUFunction=1,NRSectorCarrier=<scId|1>
        y
        """,
    "delete_NR_cell": 
        # function: delete/remove NR cell
        """
        del GNBDUFunction=1,NRCellDU=<scId|1>
        y
        """,
}
LTE_CELL_SECTOR_CONFIG_TEMPLATES = {
    "create_LTE_sector": 
        # function: create/add LTE sector carrier
        """
        crn ENodeBFunction=1,SectorCarrier=<scId>
            sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
            end
        """,
    "create_LTE_FDD_cell": 
        # function: create/add/configure LTE FDD cell, Note: earfcndl and earfcnul must be different
        # <dlChannelBandwidth|20000>|<dlChannelBandwidth|20000> ulChannelBandwidth|dlChannelBandwidth default 20M
        """
        crn ENodeBFunction=1,EUtranCellFDD=<cellName>
            earfcndl <earfcndl>
            earfcnul <earfcnul>
            cellId <cellId>
            physicalLayerCellIdGroup <physicalLayerCellIdGroup|160>
            physicalLayerSubCellId <physicalLayerSubCellId|0>
            tac <earfcndl|0>
            cellDefinedPrimaryPlmnId d
            sectorCarrierRef <sectorCarrierRef|ENodeBFunction=1,SectorCarrier=1>
            dlChannelBandwidth <dlChannelBandwidth|20000>
            ulChannelBandwidth <ulChannelBandwidth|20000>
            additionalPlmnList d
            additionalPlmnReservedList d
            end
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl>
            arfcnValueEUtranDl <earfcndl>
            end
        crn ENodeBFunction=1,EUtranCellFDD=<cellName>,EUtranFreqRelation=<cellName>
            eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl>
            cellReselectionPriority <cellReselectionPriority|7>
            end
        """,
    "create_LTE_TDD_cell": 
        # function: create/add/configure LTE TDD cell, Note: only earfcn, no earfcndl/earfcnul
        """
        crn ENodeBFunction=1,EUtranCellTDD=<cellName|1>
        subframeAssignment <subframeAssignment|2>
        earfcn <earfcn|40620>
        cellId <cellId|1>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup|84>
        physicalLayerSubCellId <physicalLayerSubCellId|0>
        tac <tac|8448>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef <sectorCarrierRef|ENodeBFunction=1,SectorCarrier=RU8863>
        additionalPlmnList d
        additionalPlmnReservedList d
        end
        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcn>
            arfcnValueEUtranDl <earfcn>
            end
        crn ENodeBFunction=1,EUtranCellFDD=<cellName>,EUtranFreqRelation=<cellName>
            eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcn>
            cellReselectionPriority <cellReselectionPriority|7>
            end
        """,
    "delete_LTE_sector": 
        # function: delete/remove LTE sector carrier
        """
        del ENodeBFunction=1,SectorCarrier=<scId>
        y
        """,
    "delete_LTE_cell": 
        # function: delete/remove LTE FDD cell
        """
        del <tddOrFdd|ENodeBFunction=1,EUtranCellFDD>=<cellName>,EUtranFreqRelation=<cellName>
        y
        del ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl>
        y
        del <tddOrFdd|ENodeBFunction=1,EUtranCellFDD>=<cellName>
        y
        """,
    "create_LTE_2DS_cell": 
        # function: create/configure LTE 2DS(Digital Sector) cells, sectorCarrierType: 1=DSL, 2=DSR
        # Note: For TDD use subframeAssignment+earfcn instead of earfcndl+earfcnul
        """
        crn ENodeBFunction=1,SectorCarrier=1
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 2
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|DSR>
        earfcndl <earfcndl|8140>
        earfcnul <earfcnul|26140>
        cellId <cellId1|1>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup|104>
        physicalLayerSubCellId 0
        tac <tac|8448>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=1
        dlChannelBandwidth <dlChannelBandwidth|20000>
        ulChannelBandwidth <ulChannelBandwidth|20000>
        rachRootSequence <rachRootSequence1|483>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=2
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 1
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|DSL>
        earfcndl <earfcndl|8140>
        earfcnul <earfcnul|26140>
        cellId <cellId2|2>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup|104>
        physicalLayerSubCellId 1
        tac <tac|8448>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=2
        dlChannelBandwidth <dlChannelBandwidth|20000>
        ulChannelBandwidth <ulChannelBandwidth|20000>
        rachRootSequence <rachRootSequence2|498>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        arfcnValueEUtranDl <earfcndl|8140>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|DSR>,EUtranFreqRelation=<cellName1|DSR>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|DSL>,EUtranFreqRelation=<cellName2|DSL>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        end
        """,
    "create_LTE_3DS_cell": 
        # function: create/configure LTE 3DS(Digital Sector) cells, sectorCarrierType: 3=LEFT, 4=RIGHT, 5=MIDDLE
        # Note: For TDD use subframeAssignment+earfcn instead of earfcndl+earfcnul
        """
        crn ENodeBFunction=1,SectorCarrier=1
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 3
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|DS_Cell1>
        earfcndl <earfcndl|8140>
        earfcnul <earfcnul|26140>
        cellId <cellId1|1>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup|104>
        physicalLayerSubCellId 0
        tac <tac|8448>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=1
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence1|386>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=2
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 5
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|DS_Cell2>
        earfcndl <earfcndl|8140>
        earfcnul <earfcnul|26140>
        cellId <cellId2|2>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup|104>
        physicalLayerSubCellId 1
        tac <tac|8448>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=2
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence2|387>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=3
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 4
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName3|DS_Cell3>
        earfcndl <earfcndl|8140>
        earfcnul <earfcnul|26140>
        cellId <cellId3|3>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup|104>
        physicalLayerSubCellId 2
        tac <tac|8448>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=3
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence3|388>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        arfcnValueEUtranDl <earfcndl|8140>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|DS_Cell1>,EUtranFreqRelation=<cellName1|DS_Cell1>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|DS_Cell2>,EUtranFreqRelation=<cellName2|DS_Cell2>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName3|DS_Cell3>,EUtranFreqRelation=<cellName3|DS_Cell3>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|8140>
        cellReselectionPriority <cellReselectionPriority|7>
        end
        """,
    "create_configure_LTE_mode2_4DS_cell": 
        # function: create/configure LTE 4DS(Digital Sector) 2(rectangle) mode cells, sectorCarrierType: 10=A2, 11=B2, 12=C2, 13=D2
        # Note: For TDD use subframeAssignment+earfcn instead of earfcndl+earfcnul
        """
        crn ENodeBFunction=1,SectorCarrier=<scId1|1>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 10
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|Cell6_4DS_2_A2>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId1|1>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup1|107>
        physicalLayerSubCellId 0
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId1|1>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence1|389>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=<scId2|2>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 11
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|Cell2_4DS_2_B2>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId2|2>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup1|107>
        physicalLayerSubCellId 1
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId2|2>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence2|390>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=<scId3|3>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 12
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName3|Cell3_4DS_2_C2>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId3|3>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup1|107>
        physicalLayerSubCellId 2
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId3|3>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence3|391>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=<scId4|4>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 13
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName4|Cell9_4DS_2_D2>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId4|4>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup2|108>
        physicalLayerSubCellId 0
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId4|4>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence4|392>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        arfcnValueEUtranDl <earfcndl|100>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|Cell6_4DS_2_A2>,EUtranFreqRelation=<cellName1|Cell6_4DS_2_A2>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|Cell7_4DS_2_B2>,EUtranFreqRelation=<cellName2|Cell7_4DS_2_B2>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName3|Cell8_4DS_2_C2>,EUtranFreqRelation=<cellName3|Cell8_4DS_2_C2>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName4|Cell9_4DS_2_D2>,EUtranFreqRelation=<cellName4|Cell9_4DS_2_D2>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end
        """,
    "create_LTE_mode1_4DS_cell": 
        # function: create LTE 4DS(Digital Sector) 1(line) mode cells, sectorCarrierType: 6=A1, 7=B1, 8=C1, 9=D1
        """
        crn ENodeBFunction=1,SectorCarrier=<scId1|1>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 6
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|Cell1_4DS_1_A1>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId1|1>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup1|107>
        physicalLayerSubCellId 0
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId1|1>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence1|389>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=<scId2|2>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 7
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|Cell2_4DS_1_B1>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId2|2>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup1|107>
        physicalLayerSubCellId 1
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId2|2>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence2|390>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=<scId3|3>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 8
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName3|Cell3_4DS_1_C1>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId3|3>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup1|107>
        physicalLayerSubCellId 2
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId3|3>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence3|391>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,SectorCarrier=<scId4|4>
        sectorFunctionRef <sectorFunctionRef|NodeSupport=1,SectorEquipmentFunction=AAS-1>
        sectorCarrierType 9
        verticalTaperType 0
        configuredMaxTxPower <power|20000>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName4|Cell4_4DS_1_D1>
        earfcndl <earfcndl|100>
        earfcnul <earfcnul|18100>
        cellId <cellId4|4>
        physicalLayerCellIdGroup <physicalLayerCellIdGroup2|108>
        physicalLayerSubCellId 0
        tac <tac|1>
        cellDefinedPrimaryPlmnId d
        sectorCarrierRef ENodeBFunction=1,SectorCarrier=<scId4|4>
        dlChannelBandwidth <dlChannelBandwidth|10000>
        ulChannelBandwidth <ulChannelBandwidth|10000>
        rachRootSequence <rachRootSequence4|392>
        transmissionMode <transmissionMode|4>
        additionalPlmnList d
        additionalPlmnReservedList d
        end

        crn ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        arfcnValueEUtranDl <earfcndl|100>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName1|Cell1_4DS_1_A1>,EUtranFreqRelation=<cellName1|Cell1_4DS_1_A1>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName2|Cell2_4DS_1_B1>,EUtranFreqRelation=<cellName2|Cell2_4DS_1_B1>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName3|Cell3_4DS_1_C1>,EUtranFreqRelation=<cellName3|Cell3_4DS_1_C1>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end

        crn <fddOrTdd|ENodeBFunction=1,EUtranCellFDD>=<cellName4|Cell4_4DS_1_D1>,EUtranFreqRelation=<cellName4|Cell4_4DS_1_D1>
        eutranFrequencyRef ENodeBFunction=1,EUtraNetwork=1,EUtranFrequency=<earfcndl|100>
        cellReselectionPriority <cellReselectionPriority|7>
        end
        """,
}


