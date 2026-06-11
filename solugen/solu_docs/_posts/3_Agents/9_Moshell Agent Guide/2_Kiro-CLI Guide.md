# Moshell Agent KIRO CLI Guide

This document provides comprehensive instructions for installing, configuring, and using the unified Moshell Agent in KIRO CLI environment.

## Introduction

**Moshell Agent** is a unified assistant for Ericsson Moshell operations that combines these powerful capabilities below:
- **Knowledge Retrieval (MKR)**: Query SC, License, MOM, Feature information
- **Code Generation (MCG)**: Generate Moshell scripts and automation workflows
- **Script Execution**: Execute Moshell scripts on DU devices
- **GTMS Test Configuration Query**: Retrieve historical Solution Package (SP) configurations for testing reference

## Prerequisites

### System Requirements
- **Environment**: E2C server environment (required)
- **KIRO CLI**: Installed and authenticated KIRO CLI
- **Network**: Access to E2C/VDI network

### Installation Guides
- [KIRO CLI Installation Guide](https://ericsson.sharepoint.com/sites/AutAppDev/SitePages/Amazon-Kiro-CLI-Installation-Instructions.aspx)

## Installation

### Install Moshell Agent
Run the installation script from any directory:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-iv/install | bash
```

### Installation Notes
1. **Environment Restriction**: This script only runs validly on your E2C server
2. **Installation Behavior**: The script will automatically install the unified Moshell Agent in KIRO CLI and attach available knowledge bases within your permission scope
3. **Automatic Setup**: The installation handles all dependencies and configurations automatically

## Getting Started

### Launch Moshell Agent
You can start the agent in two ways:

#### Method 1: Direct Launch
```
kiro-cli chat --agent moshell-agent
```

#### Method 2: Interactive Mode
1. First run KIRO CLI:
```
kiro-cli
```

2. Then switch to Moshell Agent:
```
/agent swap moshell-agent
```

### Verify Installation
After launching, you should see the agent greeting and capabilities introduction.

## Core Capabilities

### 1. Knowledge Retrieval (MKR)

Query various types of Ericsson knowledge:

#### SC (System Constant) Queries
```
sc RP2198
what's the parameter name for RP2194
what is RP692? how does it work?
```

#### License Queries
```
what's feature id for Nr4CcDlCarrierAggregation
what's the feature name for CXC4012597
what's feature id for UplinkSchedu
```

#### MOM (Managed Object Model) Queries
```
please introduce mo class NRCellDU to me
please tell me something about mo attribute caBufferSplitThresh
What is the details of pm counter pmActiveUeUlSum
```

#### Feature Queries
```
What is FAJ 121 4242?
What is 16-QAM Uplink?
Explain 256-QAM Uplink
```

### 2. Code Generation (MCG)

Generate Moshell scripts for various operational tasks:

#### Basic Configuration
```
Generate a script to configure 1 NR FDD sector and cell
Create a function to change NR cell power to 30W
Write a script to enable all NR cells
```

#### Complex Automation
```
Create a script to restart DU 3 times and check cell status after each restart
Generate a script to configure multiple NR sectors with different parameters
Write an automation script for cell unlock and alarm checking
```

#### Best Practices for Code Generation
- Be specific about your requirements
- Mention specific parameters or configurations needed
- Provide context about your network setup
- Review generated code before implementation

### 3. Script Execution

Execute generated or existing Moshell scripts on DU devices:

#### Execution Commands
```
execute this script on DU
run the generated script on node
deploy this moshell script
```

#### Execution Workflow
1. Generate or provide the Moshell script
2. Request execution with target device information
3. Monitor execution progress and results
4. Review execution logs and outputs

### 4. GTMS Test Configuration Query

Query historical Solution Package (SP) configurations for testing reference:

#### GTMS Queries
```
Find SP configurations for MR217
Show me solution packages 5825
Query test configurations for SP5
```

#### Use Cases
- Reference historical test configurations
- Find similar Solution Package setups
- Get configuration examples for specific test scenarios
- Understand test parameter settings

## Advanced Features

### Knowledge Base Management

#### View Available Knowledge
```
/knowledge show
```

This displays currently loaded knowledge items in the agent.

#### Knowledge Base Permissions
If you have the `xbpg` permission, you can access all knowledge bases. Successfully added knowledge bases will be displayed as:
```
👤 Agent (moshell-agent):
  📂 moshell-specs (xxxxxxxx)
     /xxx/xxx/xxx/agents/moshell/knowledge/kiro_cli_format_json
     xx items • Best • xx/xx xx:xx
```

### Combined Operations

The unified agent can handle multiple operations in sequence:

#### Knowledge + Code Generation
```
What is NRCellDU and how do I configure it?
```
*Agent will first retrieve NRCellDU information, then generate configuration code*

#### Code Generation + Execution
```
Generate a cell restart script and execute it on DU-1
```
*Agent will generate the script, then offer to execute it*

## Upgrade and Maintenance

### Upgrade Moshell Agent
Currently, upgrading is done by re-installation. The installation script will reset the soft link before installing the latest version:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-iv/install | bash
```

### Version Information
Check your current agent version and available updates through the KIRO CLI interface.

## Troubleshooting

### Common Issues

#### Installation Problems
- **Network Issues**: Verify network access and certificate trust (especially if using proxies or internal networks)
- **Permission Denied**: Ensure you're running on E2C server with proper permissions
- **Script Download Failure**: Consider manually downloading the script and reviewing its contents for security before execution

#### Agent Startup Issues
- **No Agent Response**:
  - Verify you're in the E2C server environment
  - Ensure KIRO CLI is authenticated and can run other commands normally
  - Check local logs for error messages
- **Knowledge Base Loading Failure**:
  - Verify your permissions for accessing knowledge bases
  - Check network connectivity to knowledge base servers

#### Functionality Issues
- **Knowledge Retrieval Not Working**:
  - Check if your query matches supported patterns (SC: RPxxx, License: CXCxxxxxxx)
  - Verify knowledge base permissions
  - Try rephrasing your query with more specific terms

- **Code Generation Issues**:
  - Be more specific about your requirements
  - Provide context about your network configuration
  - Check if your request matches supported Moshell operations

- **Script Execution Problems**:
  - Verify target device connectivity
  - Check device authentication and permissions
  - Review script syntax and parameters

### Getting Help

#### Log Analysis
Check KIRO CLI logs for detailed error information:
```
kiro-cli logs
```

#### Debug Mode
Enable verbose logging for troubleshooting:
```
kiro-cli chat --agent moshell-agent --debug
```

## Best Practices

### Query Optimization
- Use specific terminology (SC numbers, MO class names, feature names)
- Provide context when asking about configurations
- Be clear about whether you want information or code generation

### Code Review
- Always review generated scripts before execution
- Test scripts in a safe environment first
- Understand the generated code before deployment
- Keep backups of working configurations

### Security Considerations
- Review installation scripts before execution
- Verify target devices before script execution
- Use appropriate permissions and access controls
- Monitor execution logs for security events

## Migration from Legacy Agents

### Important Changes
- **Unified Agent**: The previous separate `mkr-agent` and `mcg-agent` have been merged into `moshell-agent`
- **Enhanced Capabilities**: Added script execution and GTMS query capabilities
- **Improved Integration**: Better coordination between knowledge retrieval and code generation

### Migration Steps
1. Uninstall old agents (if any):
   ```
   # Remove old installations if they exist
   rm -rf ~/.kiro/agents/mkr-agent.json
   rm -rf ~/.kiro/agents/mcg-agent.json
   ```

2. Install the new unified agent:
   ```
   curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-26Q1-pilot/install | bash
   ```

3. Update your workflows:
   - Replace `/agent swap mkr-agent` with `/agent swap moshell-agent`
   - Replace `/agent swap mcg-agent` with `/agent swap moshell-agent`
   - Existing queries and requests will work with the new agent

## Contact and Feedback

If you encounter any issues with KIRO CLI installation, agent functionality, or have questions about Moshell Agent capabilities, please contact `jianguo.ma@ericsson.com` or `mufeng.zhang@ericsson.com`

For KIRO CLI specific issues, refer to the [KIRO CLI documentation](https://kiro.dev/docs/cli/) or contact the KIRO support team.
