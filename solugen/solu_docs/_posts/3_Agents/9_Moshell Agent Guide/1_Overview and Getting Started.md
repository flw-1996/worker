# Moshell Agent Overview and Getting Started

This document provides an overview of Moshell Agent capabilities and helps you choose the right approach for your needs.

## What is Moshell Agent?

Moshell Agent is an intelligent assistant for Ericsson Moshell network operations and RAN management. It provides comprehensive support for network engineers, testers, and operators through advanced AI-powered capabilities.

**📺 Watch the Demo**: [Moshell Agent Introduction Video](https://play.ericsson.net/media/t/1_pa0g2yqm)

### Core Capabilities

#### 🔍 **Knowledge Retrieval**
- **SC (System Constants)**: Query system parameters and constants (e.g., RP2198, RP1234)
- **License Features**: Retrieve license and feature information (e.g., CXC4012597)
- **MOM (Managed Object Model)**: Get details about MO classes, attributes, and PM counters
- **Features**: Learn about features and functionalities
- **Historical SP Configuration**: Reference past Solution Package configurations for testing *(CLI: Available, Web: Coming Soon)*

#### 🛠️ **Code Generation**
- Generate Moshell scripts for network configuration
- Create automation workflows for operational tasks
- Build complex test scenarios and procedures
- Develop cell management and optimization scripts

#### ⚡ **Script Execution** *(CLI Only)*
- Execute Moshell scripts directly on DU devices
- Monitor execution progress and results
- Handle device connectivity and authentication

## Architecture Overview

Moshell Agent is available through two different platforms with different feature sets:

### CLI Platform (Unified)
- **Tool**: KIRO CLI with unified `moshell-agent`
- **Features**: All capabilities (Knowledge Retrieval + Code Generation + Script Execution)
- **Environment**: E2C server required

### Web Platform (Separated)
- **Tool**: eSoluGen Web Application
- **Features**: Knowledge Retrieval + Code Generation (Historical SP Configuration coming soon in MKR)
- **Environment**: ECN/E2C network access required

## Choose Your Platform

### When to Use KIRO CLI

| ✅ **Choose CLI if you need:** | 📋 **Requirements** |
|--------------------------------|---------------------|
| Complete feature set (all capabilities) | E2C server access |
| Script execution on devices | KIRO CLI installed |
| Historical SP configuration queries | Command line comfort |
| Advanced automation workflows | Local installation |
| Integrated development workflow | |

### When to Use Web Application

| ✅ **Choose Web if you need:** | 📋 **Requirements** |
|--------------------------------|---------------------|
| Quick knowledge queries | ECN/E2C network access |
| Simple code generation | Web browser |
| No installation required | Microsoft account |
| Easy-to-use interface | |
| Occasional usage | |

## Feature Comparison

| Feature | KIRO CLI | Web Application |
|---------|----------|-----------------|
| **Knowledge Retrieval** | ✅ Full | ✅ Full |
| **Code Generation** | ✅ Full | ✅ Full |
| **Script Execution** | ✅ Yes | ❌ No |
| **Historical SP Config Query** | ✅ Yes | 🚧 Coming Soon
| **Automation Workflows** | ✅ Advanced | ✅ Basic |

## Quick Start Guide

### For KIRO CLI Users

1. **Install** (one-time setup):
   ```
   curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-iv/install | bash
   ```

2. **Launch**:
   ```
   kiro-cli chat --agent moshell-agent
   ```

3. **Try it out**:
   ```
   # Knowledge query
   what is NRCellDU?

   # Code generation
   generate a script to configure NR cell

   # Script execution
   execute this script on DU xxx
   ```

### For Web Application Users

1. **Access**: [eSoluGen Web Application](https://solugen.cnbj.gic.ericsson.se/#/app/login)

2. **Choose Agent**:
   - **MKR Agent** for knowledge queries
   - **MCG Agent** for code generation

3. **Try it out**:
   ```
   # In MKR Agent
   sc RP2198

   # In MCG Agent
   Configure 1 NR FDD sector and cell
   ```

## Common Use Cases

### Network Configuration
- **Scenario**: Configure new NR cells and sectors
- **Best Choice**: CLI for complete automation, Web for quick scripts
- **Example**: "Generate and execute a script to configure 3 NR cells with specific parameters"

### Knowledge Lookup
- **Scenario**: Understanding system constants or MO attributes
- **Best Choice**: Either platform works well
- **Example**: "What is RP692 and how does it affect cell performance?"

### Test Preparation
- **Scenario**: Setting up test configurations
- **Best Choice**: CLI for Historical SP queries and execution, Web for basic setup
- **Example**: "Find similar SP configurations for MR217 and generate setup script"

### Troubleshooting
- **Scenario**: Investigating network issues
- **Best Choice**: CLI for comprehensive analysis and fixes
- **Example**: "Check cell status, generate diagnostic script, and execute remediation"

## Migration Information

### From Legacy Agents
If you previously used separate `mkr-agent` or `mcg-agent` in KIRO CLI:

- **Old Commands**: `/agent swap mkr-agent` or `/agent swap mcg-agent`
- **New Command**: `/agent swap moshell-agent`
- **Benefits**: Unified experience with additional capabilities

### Upgrade Path
1. Uninstall old agents (automatic during new installation)
2. Install unified moshell-agent
3. Update your workflows to use the new agent name
4. Explore new capabilities (script execution, Historical SP queries)

## Getting Help

### Support Contacts
For technical support, feature requests, or troubleshooting:
- `jianguo.ma@ericsson.com`
- `mufeng.zhang@ericsson.com`

### Community Resources
- KIRO CLI Documentation: [https://kiro.dev/docs/cli/](https://kiro.dev/docs/cli/)
- Internal Ericsson Support: [Configuration Guide for RP Colleagues](https://ericsson-dwp.onbmc.com/dwp/app/#/knowledge/KBA00372921/rkm)

---

## Next Steps

1. **Choose your platform** based on your needs and requirements
2. **Follow the appropriate guide** for detailed setup and usage instructions
3. **Start with simple queries** to get familiar with the interface
4. **Explore advanced features** as you become more comfortable
5. **Provide feedback** to help improve the service

Ready to get started? Choose your platform and dive into the detailed guides!