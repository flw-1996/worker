# Moshell Agent Web Application Guide

This document provides instructions for using Moshell Agent through the eSoluGen web application, including both knowledge retrieval (MKR) and code generation (MCG) functionalities.

## Access and Login

### Login to eSoluGen
[eSoluGen Web Application](https://solugen.cnbj.gic.ericsson.se/#/app/login)

### Prerequisites
- Log in to the eSoluGen web application using your Microsoft or authenticated account
- **Environment Restriction**: The eSoluGen web application can only be accessed through the ECN/E2C network

## How to Choose the Right Agent

The web application provides two specialized agents for different use cases:

| Your Need | Select Agent | Description |
|-----------|--------------|-------------|
| **Knowledge Retrieval** | **MKR Agent** | Query SC, License, MOM, Feature information |
| **Code Generation** | **MCG Agent** | Generate Moshell scripts and automation workflows |

### Agent Selection
Select the appropriate agent from the agent selector or agent panel based on your specific requirements.

---

# MKR Agent - Knowledge Retrieval

## Introduction
**MKR (Moshell Knowledge Retrieval)** is an intelligent knowledge retrieval system for Ericsson Moshell network operations and RAN configuration management. It provides expert assistance with **test procedures, system constant parameters, MoM configurations, and license feature details** through advanced RAG-based contextual search.

## Available Modes

When using MKR Agent, you can choose between different modes:

| Mode | Status | Description |
|----------|--------|--------------|
| **Default** | ✅ Available | SC/License/MOM/Feature knowledge retrieval |
| **Historical SP Configuration** | 🚧 Coming Soon | Retrieve historical SP (Solution Package) configurations for testing reference |

### Historical SP Configuration (Coming Soon)
This upcoming feature is designed for testers who need to configure specific features but are unsure about the proper setup. It allows you to:
- Search historical SP (Solution Package) configurations for similar features
- Reference past successful configurations
- Get configuration examples from previous test scenarios

*Note: This feature is currently under development and will be available in a future release.*

## Supported Query Types

### SC (System Constant) Queries
Query system constants and parameters:
```
sc RP2198
what's the parameter name for RP2194
what is RP692? how does it work?
```

### License Queries
Retrieve license and feature information:
```
what's feature id for Nr4CcDlCarrierAggregation
what's the feature name for CXC4012597
what's feature id for UplinkSchedu
```

### MOM (Managed Object Model) Queries
Get information about managed objects and attributes:
```
please introduce mo class NRCellDU to me
please tell me something about mo attribute caBufferSplitThresh
What is the details of pm counter pmActiveUeUlSum
```

### Feature Queries
Learn about specific features and capabilities:
```
What is FAJ 121 4242?
What is 16-QAM Uplink?
Explain 256-QAM Uplink
```

---

# MCG Agent - Code Generation

## Introduction
**Moshell Code Generator (MCG)** is an intelligent code generator for creating Moshell scripts, commands, and automation workflows for Ericsson network management.

## Usage Examples

### 1. Configure NR FDD Sectors and Cells

**Request:** "Configure 1 NR FDD sectors and cells"

**Generated Code:**
```
#MOSHELL_CODE_START
l+ nr_fdd_sector_cell_config.txt
confb+
gs+
lt all
unset all

func configure_nr_fdd_sector_and_cell
    ### Step 1: Create NR Sector Carrier
    crn GNBDUFunction=1,NRSectorCarrier=1
        arfcnDL 432000
        arfcnUL 384000
        bSChannelBwDL 20
        bSChannelBwUL 20
        configuredMaxTxPower 20000
        sectorEquipmentFunctionRef NodeSupport=1,SectorEquipmentFunction=AAS-1
    end

    ### Step 2: Create NR FDD Cell
    crn GNBDUFunction=1,NRCellDU=Cell1
        cellLocalId 1
        nRPCI 100
        nRTAC 1
        pLMNIdList mcc=460,mnc=99
        sNSSAIList sd=3,sst=1
        ssbSubCarrierSpacing 15
        subCarrierSpacing 15
        nRSectorCarrierRef GNBDUFunction=1,NRSectorCarrier=1
        secondaryCellOnly false
    end

    ### Step 3: Enable sector and cell
    deb GNBDUFunction=1,NRSectorCarrier=1
    deb GNBDUFunction=1,NRCellDU=Cell1
endfunc

configure_nr_fdd_sector_and_cell

gs-
confb-
l-
#MOSHELL_CODE_STOP
```

### 2. Complex Automation with Testing

**Request:** "Create 1 NR sector and cell, unlock this cell and check if the cell is enabled, if there are any alarms, etc. Restart DU 3 times, after each restart check if the cell is enabled, if there are any alarms, etc."

**Generated Code:**
```
#MOSHELL_CODE_START
l+ create_cell_and_restart_du.log
confb+
gs+
lt all
unset all

### Helper function: Check cell status and alarms
func check_cell_status
    ### Check cell operational state
    get GNBDUFunction=1,NRCellDU=$cellId operationalState$ > $cellState

    if $cellState ~ ^1
        print "✅ Cell $cellId is ENABLED (operationalState=1)"
    else
        print "❌ Cell $cellId is DISABLED (operationalState=$cellState)"
    fi

    ### Check alarms
    al
    if $nr_of_alarms = 0
        print "✅ No alarms detected"
    else
        print "⚠️ Warning: $nr_of_alarms alarm(s) detected"
    fi
endfunc

### Helper function: Wait for cell to become enabled
func wait_cell_enabled
    print "⏳ Waiting for cell to become enabled..."
    for 300s
        get GNBDUFunction=1,NRCellDU=$cellId operationalState$ > $cellState
        if $cellState ~ ^1
            print "✅ Cell enabled successfully"
            break
        fi
        wait 10
    done
endfunc

### Main function: Create NR sector and cell
func create_nr_sector_and_cell
    ### Step 1: Create NR Sector Carrier
    print "📡 Step 1: Creating NR Sector Carrier..."
    crn GNBDUFunction=1,NRSectorCarrier=$sectorId
        arfcnDL $arfcnDL
        arfcnUL $arfcnUL
        bSChannelBwDL $bwDL
        bSChannelBwUL $bwUL
        configuredMaxTxPower $txPower
        sectorEquipmentFunctionRef $sefRef
    end

    ### Step 2: Create NR Cell
    print "📱 Step 2: Creating NR Cell..."
    crn GNBDUFunction=1,NRCellDU=$cellId
        cellLocalId $localId
        nRPCI $pci
        nRTAC $tac
        pLMNIdList mcc=$mcc,mnc=$mnc
        sNSSAIList sd=$sd,sst=$sst
        ssbSubCarrierSpacing $scs
        subCarrierSpacing $scs
        nRSectorCarrierRef GNBDUFunction=1,NRSectorCarrier=$sectorId
        secondaryCellOnly false
    end

    ### Step 3: Unlock the cell
    print "🔓 Step 3: Unlocking cell..."
    deb GNBDUFunction=1,NRCellDU=$cellId

    ### Step 4: Wait for cell to become enabled
    wait_cell_enabled

    ### Step 5: Check cell status and alarms
    print "🔍 Step 5: Checking cell status and alarms..."
    check_cell_status
endfunc

### Main function: Restart DU and check status
func restart_du_and_check
    for $i = 1 to 3
        print "=========================================="
        print "🔄 DU Restart Cycle $i/3"
        print "=========================================="

        ### Restart DU
        print "⚡ Restarting DU (cold restart)..."
        accn Equipment=1,FieldReplaceableUnit=$bpuId restartUnit 1 0 0

        ### Wait for DU to restart (5 minutes)
        print "⏳ Waiting 5 minutes for DU to restart..."
        wait 5m

        ### Wait for cell to become enabled
        wait_cell_enabled

        ### Check cell status and alarms
        print "🔍 Checking cell status and alarms after restart $i..."
        check_cell_status

        print "✅ Restart cycle $i completed"
        print ""
    done

    print "=========================================="
    print "✅ All 3 DU restart cycles completed"
    print "=========================================="
endfunc

### USER CONFIGURATION - Modify these values as needed
$sectorId = 1
$cellId = Cell1
$arfcnDL = 632628
$arfcnUL = 632628
$bwDL = 100
$bwUL = 100
$txPower = 20000
$sefRef = NodeSupport=1,SectorEquipmentFunction=AAS-1
$localId = 1
$pci = 100
$tac = 1
$mcc = 460
$mnc = 99
$sd = 3
$sst = 1
$scs = 30
$bpuId = BPU-1

### Execute main workflow
print "=========================================="
print "🚀 Starting NR Cell Creation and DU Restart Test"
print "=========================================="

### Task 1: Create NR sector and cell
create_nr_sector_and_cell

### Task 2: Restart DU 3 times and check status
restart_du_and_check

print "=========================================="
print "✅ Script execution completed successfully"
print "=========================================="

gs-
confb-
l-
#MOSHELL_CODE_STOP
```

### 3. Simple Configuration Changes

**Request:** "Change NR cell power to 30W"

**Generated Code:**
```
#MOSHELL_CODE_START
l+ change_nr_cell_power_30w.log
confb+
gs+
lt all
unset all

### Change NR cell power to 30W
func change_nr_cell_power_30w
    ### Lock NR sector before modification
    bl GNBDUFunction=1,NRSectorCarrier=1

    ### Set power to 30W (30000 mW)
    set GNBDUFunction=1,NRSectorCarrier=1 configuredMaxTxPower 30000

    ### Unlock NR sector to apply changes
    deb GNBDUFunction=1,NRSectorCarrier=1

    ### Verify the power setting
    get GNBDUFunction=1,NRSectorCarrier=1 configuredMaxTxPower > $power
    print "NR sector power set to: $power mW (30W)"
endfunc

change_nr_cell_power_30w

gs-
confb-
l-
#MOSHELL_CODE_STOP
```

---

# Best Practices

## For Knowledge Retrieval (MKR)
- Be specific in your queries for better results
- Use proper terminology (SC, MOM, Feature names)
- Include context when asking about parameters or configurations

## For Code Generation (MCG)
- Provide clear requirements and specifications
- Mention specific parameters or configurations needed
- Review generated code before implementation
- Test scripts in a safe environment first

---

# Troubleshooting

## Common Issues
- **Access Problems**: Ensure you're connected to ECN/E2C network
- **Login Issues**: Verify your Microsoft account credentials
- **Agent Selection**: Make sure you've selected the correct agent (MKR for queries, MCG for code generation)
- **No Response**: Check network connectivity and try refreshing the page

---

# Contact and Feedback
If you encounter any issues with the web application or MKR/MCG agent problems, please contact `jianguo.ma@ericsson.com` or `mufeng.zhang@ericsson.com`