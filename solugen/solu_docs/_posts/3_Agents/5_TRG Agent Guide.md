This document provides instructions for installing, launching, and upgrading the TRG Agent in KIRO CLI and eSoluGen web application.

# Introduction

**TRG (Test Report Generation)**.<br/>An intelligent test report generation agent for Ericsson FV testing. Automatically generates professional test reports with test results from GTMS and DTAR file, streamlining the documentation process for verification.

**📺 Watch the Demo**: [TRG Agent Introduction Video](https://play.ericsson.net/media/t/1_jpoa451k)

# Prerequisites

## For CLI Usage
- Installed and authenticated KIRO CLI.

### Guides:

- [KIRO CLI Guide](https://kiro.dev/docs/cli/)
- [Installation Guide for RP Colleagues](https://ericsson.sharepoint.com/sites/AutAppDev/SitePages/Amazon-Kiro-CLI-Installation-Instructions.aspx)

## For Web Application Usage
- Log in to the eSoluGen web application using your authenticated account.
- If you are a new user, please register and wait for approval. The current approver is `jianguo.ma@ericsson.com`, please contact him if necessary.

# Kiro CLI TRG Agent Usage

## Install TRG Agent in KIRO CLI
Run the installation script from any directory:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-iv/install | bash
```

### Notes:

1. **Environment Restriction**: This script only runs validly on your E2C server.
2. **Installation Behavior**: This script will automatically install the TRG agent (main agent + 2 sub-agents)
3. **Automatic Setup**: The installation handles all dependencies and configurations automatically

## How to Launch TRG Agent
You can start the agent in two ways:

1. **Directly via KIRO CLI chat mode:**

```
kiro-cli chat --agent trg-agent
```

2. **From within KIRO CLI interactive mode:**

- First run:
```
kiro-cli
```

- Then execute:
```
/agent swap trg-agent
```

## How to Upgrade TRG Agent
Currently, upgrading is done by re-installation. The installation script will clean up existing installations before reinstalling:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-iv/install | bash
```

---

# eSoluGen Web Application

## Login eSoluGen
[eSoluGen](https://solugen.cnbj.gic.ericsson.se/#/app/login)

### Notes:

1. **Environment Restriction**: The eSoluGen web application can only be accessed through the ECN/E2C network.
2. **Agent Selection**: Select the TRG agent from the agent selector or agent panel.

---

# Usage Examples
The TRG agent can generate test reports from GTMS and DTAR files.

## Example Prompts:

### Generate Test Report:
```
please generate test report for mr217 sp3
GTMS login name: your EID
GTMS password: your password
DTAR fiel name: 'DTAR MR217-SP3 CAPS improvements for 5000 CU.docx'
```


---

# Common Issues and Troubleshooting

## CLI Issues
- Installation failure or network issues:
    * Verify network access and certificate trust (especially if using proxies or internal networks).
    * Consider manually downloading the script and reviewing its contents for security before execution.
- Startup failure or no agent response:
    * This script only runs validly on your E2C server. Make sure you are in the right environment.
    * Ensure KIRO CLI is authenticated and can run other commands normally.
    * Check local logs to locate error messages.

## Web Application Issues
- If the web application returns errors, please contact `jianguo.ma@ericsson.com` or `debo.zhang@ericsson.com`.

# Contact and Feedback
For further assistance or unresolved issues, please contact `debo.zhang@ericsson.com`.
