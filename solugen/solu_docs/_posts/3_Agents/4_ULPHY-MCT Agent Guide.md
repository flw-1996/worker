This document provides instructions for installing, launching, viewing the knowledge base, and upgrading the ULPHY-MCT Agent in KIRO CLI.

# Introduction
The ULPHY-MCT agent is an intelligent assistant specialized for ULPHY (Uplink PHY) MCT (Multi-Component Test) domain, providing automated end-to-end MCT test creation, execution, and debugging for 5G NR physical layer uplink testing.

**📺 Watch the Demo**: [ULPHY MCT Agent Introduction Video](https://play.ericsson.net/media/t/1_m173vqvn)

## Current capabilities:
  - Support analyzing Falcon parameters.
  - Support extending/generating MCT scenario files (Falcon YAML), configuration files, and test suite files with user interaction for 6 elements: ull1nrmdbfupe, ull1nrmdbflpe, ulphyNrSingleEmcaMct, phyNrMdbfLowerMct, nrPhyLowerMctOran, and ulScPe.
  - Support testbench code modification covering YAML change analysis, code impact analysis, and change validation — for all elements above except ulScPe.
  - Support running MCT test cases automatically, collecting and analyzing test results.


# Prerequisites

- Install and authenticate KIRO CLI
  - [KIRO CLI Installation Instructions](https://ericsson.sharepoint.com/sites/AutAppDev/SitePages/Amazon-Kiro-CLI-Installation-Instructions.aspx)

# Install ULPHY-MCT Agent in KIRO CLI
Run the installation script from any directory:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-bb/install | bash
```

## Notes:

1. **Environment Restriction**: This script only runs validly on your E2C server.
2. **Installation Behavior**: This script will automatically install the ULPHY-MCT agent and all knowledge bases in KIRO CLI, and attach the knowledge bases available within your permission scope.

# How to Launch ULPHY-MCT Agent
You can start the agent in two ways:

1. **Directly via KIRO CLI chat mode:**

```
kiro-cli chat --agent ulphy-mct
```

2. **From KIRO CLI interactive mode:**

- First run:
```
kiro-cli
```

- Then execute:
```
/agent swap ulphy-mct
```

# How to View ULPHY-MCT Agent Knowledge Base
After starting ULPHY-MCT Agent, run:

```
/knowledge show
```

This will list the currently loaded or available knowledge items in the agent.

## Knowledge Base Permission Management

  1. If you have the `xbpg` permission, you can add knowledge base including the Falcon YAML parameter descriptions. The successfully added knowledge base will be displayed as follows:
  ```
  👤 Agent (ulphy-mct):
    📂 falcon_parameters (xxxxxxxx)
       /home/xxxxxxx/.kiro/agents/falcon_parameters.md
       1 items • Best • xx/xx xx:xx
  ```
  2. If you do not have the `xbpg` permission, you will not be able to add the falcon parameter as part of the knowledge base. **Falcon (xbpg) access is restricted and granted only if needed.** The following log will appear during the installation process:
  ```
    [WARNING] The additional Falcon knowledge was not added due to restricted access.
    [INFO] Details: https://lte-5g-wiki.sero.wh.rnd.internal.ericsson.com/wiki/Falcon/Access
    [INFO] Once your access to Falcon is granted, re-install this agent for a better user experience.
  ```

# How to Use ULPHY-MCT Agent

After launching the agent, you will see a welcome message prompting you to provide the following inputs:

1. **Key Parameters** — Provide as many case details as possible: key parameters in YAML (bandwidth, numerology, layers, modulation, etc.)
2. **Testbench Element Name** — The target element (e.g., `ull1nrmdbfupe`, `ull1nrmdbflpe`, `ulphyNrSingleEmcaMct`, `phyNrMdbfLowerMct`, `nrPhyLowerMctOran`, or `ulScPe`)
3. **Reference Case** — If you have a reference case, provide the case path
4. **CFG File** — If you can determine the cfg, provide the cfg file path

Provide as much or as little as you know — the agent will guide you through the rest.


# How to Upgrade ULPHY-MCT Agent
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
