This document provides instructions for installing, launching, viewing the knowledge base, and upgrading the DLPHY-MCT Agent in KIRO CLI.

# Introduction
The DLPHY-MCT agent is an intelligent assistant specialized for DLPHY (Downlink PHY) MCT (Multi-Component Test) domain, providing automated end-to-end MCT test creation, execution, and debugging.

**📺 Watch the Demo**: [DLPHY MCT Agent Introduction Video](https://play.ericsson.net/media/t/1_d4fkytr6)

## Current capabilities:
  - Support analyzing Falcon parameters.
  - Support extending/generating MCT scenario files (Falcon YAML), C test code, and MCT configuration files with user interaction.
  - Support running MCT test cases automatically and collecting test results to check.
  - Support analyzing test results, code review, and iterative debugging to refine the test case.
  - Equipped with skills for 3GPP NR parameter reasoning, Falcon YAML parameter reference, function-to-YAML mapping, YAML-to-C parameter mapping, testbench architecture analysis, MCT creation guide, and test execution flow understanding.


# Prerequisites

- Install and authenticate KIRO CLI
  - [KIRO CLI Installation Instructions](https://ericsson.sharepoint.com/sites/AutAppDev/SitePages/Amazon-Kiro-CLI-Installation-Instructions.aspx)

# Install DLPHY-MCT Agent in KIRO CLI
Run the installation script from any directory:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-bb/install | bash
```

## Notes:

1. **Environment Restriction**: This script only runs validly on your E2C server.
2. **Installation Behavior**: This script will automatically install the DLPHY-MCT agent (main agent + 4 sub-agents) and all 7 skills in KIRO CLI, and attach the knowledge bases available within your permission scope.

# How to Launch DLPHY-MCT Agent
You can start the agent in two ways:

1. **Directly via KIRO CLI chat mode:**

```
kiro-cli chat --agent dlphy-mct
```

2. **From KIRO CLI interactive mode:**

- First run:
```
kiro-cli
```

- Then execute:
```
/agent swap dlphy-mct
```

# How to View DLPHY-MCT Agent Knowledge Base
After starting DLPHY-MCT Agent, run:

```
/knowledge show
```

This will list the currently loaded or available knowledge items in the agent.

## Knowledge Base Permission Management

  1. If you have the `xbpg` permission, you can add knowledge base including the Falcon Yaml parameter descriptions. The successfully added knowledge base will be displayed as follows:
  ```
  👤 Agent (dlphy-mct):
    📂 dlphy-mct-knowledge (xxxxxxxx)
       /xxx/xxx
       1 items • Best • xx/xx xx:xx

    📂 dlphy-mct-knowledge-restricted (xxxxxxxx)
       /xxx/xxx
       1 items • Best • xx/xx xx:xx
  ```
  2. If you do not have the `xbpg` permission, you will not be able to add the falcon parameter as part of the knowledge base. **Falcon (xbpg) access is restricted and granted only if needed.** The following log will appear during the installation process:
  ```
    [WARNING] The additional Falcon knowledge was not added due to restricted access.
    [INFO] Details: https://lte-5g-wiki.sero.wh.rnd.internal.ericsson.com/wiki/Falcon/Access
    [INFO] Once your access to Falcon is granted, re-install this agent for a better user experience.
  ```

# How to Use DLPHY-MCT Agent

After launching the agent, you will see a welcome message prompting you to provide the following inputs:

1. **Workspace Root** — Your project root directory (e.g., `/repo/$USER/nrbbphy`)
2. **Test Object** — What you want to test (e.g., `mimo 100MHz 4layers 256QAM`, `csirs`, `ssb`, `pdcch`)
3. **atest_config .cfg** — The ATEST configuration file (e.g., `bbTestDlphyNrMdbfMctDus52Hw.cfg`)
4. **Reference Testcase** — An existing testcase to use as reference (e.g., `tc_simple_datapath_pdsch_100MHz_64tx_4Layers`)
5. **Key YAML Parameters** — Parameters you already know (bandwidth, numerology, layers, modulation, etc.)

Provide as much or as little as you know — the agent will guide you through the rest.

The agent will then proceed through the 6 phases sequentially, asking for your confirmation after each phase before moving to the next.

# How to Upgrade DLPHY-MCT Agent
Currently, upgrading is done by re-installation. The installation script will reset the soft link before installing the latest version:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-bb/install | bash
```

# Common Issues and Troubleshooting
- Installation failure or network issues:
    * Verify network access and certificate trust (especially if using proxies or internal networks).
    * Consider manually downloading the script and reviewing its contents for security before execution.
- Startup failure or no agent response:
    * This script only runs validly on your E2C server. Make sure you are in the right environment.
    * Ensure KIRO CLI is authenticated and can run other commands normally.
    * Check local logs to locate error messages.

# Contact and Feedback
For further assistance or unresolved issues, please contact `lynn.nong@ericsson.com`.
