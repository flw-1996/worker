# eSoluGen: End-to-End Agentic AI Pilot Platform

**eSoluGen** is an end-to-end agentic AI experimental platform designed around R&D development and testing workflows, enabling a multi-agent system that supports both question answering and task execution. It integrates intelligent agentic workflows by leveraging local and remote tools to automate key stages such as systemization, development, and testing. With human-in-the-loop feedback and annotation, **eSoluGen** continuously improves agent performance, reliability, and usability.

📺 [Watch the eSoluGen introduction video](https://play.ericsson.net/media/t/1_2k6gmzj3)

---

## Getting Started

### Access Methods

#### 1. CLI

Connect to your VDI via PuTTY, then use tmux for session management and vim as your editor. tmux also allows long-running agent jobs to continue in the background even if your connection drops.

#### 2. IDE Terminal

Use the integrated terminal in your IDE, for example Aether.

#### 3. Web

Access eSoluGen via the web interface at [solugen.cnbj.gic.ericsson.se](https://solugen.cnbj.gic.ericsson.se/).

### Prerequisites

- kiro-cli
- uv

### Installation

Install eSoluGen agents and skills on your `VDI` by selecting a manifest:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-all/install | bash
```

This installs the selected agents and skills to `~/.kiro/`.

---

## Agents Overview

### Available Agents on Web Page

- **3GPP Agent**
  A domain expert agent specializing in 3GPP standards, offering accurate and standards-compliant answers on mobile communication protocols and specifications. Covers comprehensive 3GPP documentation including the 38 series from Release 15 onwards. Supports intelligent version comparison capabilities for analyzing differences between releases, specifications, and technical topics.

- **MKR Agent**
  Moshell Knowledge Retrieval. An intelligent knowledge retrieval system for Ericsson Moshell network operations and configuration management. Provides expert assistance with test procedures, system constant parameters, MoM configurations, and license feature details through advanced RAG-based contextual search.

- **MCG Agent**
  Moshell Code Generator. An intelligent code generator for creating Moshell scripts, commands, and automation workflows for Ericsson network management.

- **TRG Agent**
  Test Report Generation. An intelligent test report generation agent for Ericsson RA capacity FV testing. Automatically generates professional test reports with test results from GTMS and DTAR files.

### Available Agents on Kiro CLI

- **Moshell Agent** ⭐ **New Unified Agent**
  A unified intelligent assistant for Ericsson Moshell network operations that combines knowledge retrieval (MKR), code generation (MCG), script execution, and GTMS test configuration query capabilities. This replaces the previous separate mkr-agent and mcg-agent. See [Moshell Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=1_Overview%20and%20Getting%20Started) for more details.

- **DLPHY-MCT Agent**
  Specialized for DLPHY (Downlink PHY) MCT domain, providing automated end-to-end MCT test creation, execution, and debugging. See [DLPHY-MCT Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=3_DLPHY-MCT%20Agent%20Guide) for more details.

- **ULPHY-MCT Agent**
  Specialized for ULPHY (Uplink PHY) MCT domain, providing automated end-to-end MCT test creation, execution, and debugging for 5G NR physical layer uplink testing. See [ULPHY-MCT Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=4_ULPHY-MCT%20Agent%20Guide) for more details.

- **TRG Agent**
  Test Report Generation. Automatically generates professional test reports with test results from GTMS and DTAR files. See [TRG Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=5_TRG%20Agent%20Guide) for more details.

- **PHYSPA Agent**
  PHY Solution Package Analyzer. Provides comprehensive analysis of Ericsson Solution Package (SP) implementations in the nrbbphy project with automated SP analysis, call graph generation, MCT analysis, and integration analysis. See [PHYSPA Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=6_PHYSPA%20Agent%20Guide) for more details.

- **FT ISAC Agent**
  FT ISAC bbReplay Agent. An automated testing framework for FT ISAC bbReplay environment, including starting bbReplay testcases, monitoring running status, and collecting logs and data from all servers. See [FT ISAC Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=8_FT%20ISAC%20Agent) for more details.

- **DTAR2Moshell Agent**
  The DTAR2Moshell agent is an intelligent orchestrator that converts test descriptions from DTAR Excel files, GTMS, or direct user input into executable Moshell scripts. It automates the end-to-end pipeline from test case parsing to script generation. See [DTAR2Moshell Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=10_DTAR2Moshell%20Agent%20Guide) for more details.

- **GTMS Uploader Agent**
  The GTMS Uploader agent is an intelligent orchestrator that reads test information from Excel template files and uploads them to GTMS (gtms.lmera.ericsson.se). It automates the end-to-end pipeline from Excel parsing to GTMS API interaction. See [GTMS Uploader Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=11_GTMS%20Uploader%20Agent) for more details.

### Deprecated Agents

- **MCT Agent** ❌ **Deprecated**
  Split into specialized DLPHY-MCT and ULPHY-MCT agents. See [MCT Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=2_MCT%20Agent%20Guide) for migration information.

### Evaluation Tools

- **Evaluation Tool**
  An evaluation tool to assess the quality of agents. Available both as CLI tool (clone repo: Bumblebees/ai/eval) and web application (http://10.163.233.107:8501, Citrix server only). See [Evaluation Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=7_Evaluation%20Guide) for more details.

### Installed Agents List

After installation, you can view all available agents:

```
1% > /agent list

Workspace: /repo/$USER/nrbbphy/.kiro/agents
Global:    ~/.kiro/agents

  dlphy-mct                       Global        Spec-driven orchestrator for DLPHY MCT test creation
  dlphy-mct-function-adapter      Global        Step 3: Verify C infrastructure supports YAML params
  dlphy-mct-function-registrar    Global        Step 2: Create test entry function and register in configs
  dlphy-mct-reviewer              Global        Step 4: Code review and debug DLPHY MCT testcase
  dlphy-mct-yaml-creator          Global        Step 1: Create minimal diff-based Falcon YAML for DLPHY MCT tests
  dtar2moshell                    Global        An orchestrator agent that parses DTAR Excel, GTMS, or user input
  ft-isac                         Global        FT ISAC document assistant
  ft-isac-bbRep                   Global        Agent for ISAC BBReplay system
  generateReport                  Global        Subagent to generate test report from GTMS results
  getTestResult                   Global        Get test results for a solution package from GTMS
  gtms-uploader                   Global        AI agent that reads test case information from Excel templates
  mcg-agent                       Global        Moshell code generation agent
  mct-agent                       Global        DLPHY and ULPHY MCT test architect
  mkr-agent                       Global        Moshell Knowledge Retrieval
  moshell-agent                   Global        Moshell agent: knowledge retrieval, code generation, and execution
  physpa                          Global        PHY Solution Package Analyzer
  trg-agent                       Global        Test report generation agent
  ulphy-mct                       Global        ULPHY MCT test architect
```

---

## Feedback & Issue Reporting

When using any agent, your feedback is always welcome. You can submit feedback or report any issues you encounter through Jira.

### Setup Jira Token

Go to the Jira page, then navigate to:
User Profile → Personal Access Tokens → Create Token

Copy the generated token and add it to your `~/.bashrc`:

```bash
export JIRA_ETEAM_TOKEN="replace-with-your-jira-token"
```

Then restart your shell or run `source ~/.bashrc`.

### Report Issues

To report agent issues or submit evaluation feedback to Jira ([GENAIDEV](https://eteamproject.internal.ericsson.com/projects/GENAIDEV/issues)), use the `@feedback-esg` prompt:

```
@feedback-esg
```

The agent will guide you through scoring the session and submitting it to Jira.

```
    ┌──────────────────────────────────────────────────────┐
    │              Quality Assurance Loop                   │
    │                                                      │
    │   ┌───────────┐      ┌───────────────────┐           │
    │   │ Use Agent ├─────►│ Feedback & Report  │          │
    │   │ (e.g.     │      │ Issues             │          │
    │   │  PHYSPA)  │      │ (@feedback-esg)    │          │
    │   └─────▲─────┘      └────────┬──────────┘           │
    │         │                     │                      │
    │         │                     ▼                      │
    │   ┌─────┴─────┐      ┌───────────────────┐          │
    │   │ Improved  │◄─────┤ Jira (GENAIDEV)   │          │
    │   │ Agent     │      │ Track & Prioritize ├────┐     │
    │   └───────────┘      └───────────────────┘    │     │
    │                                                │     │
    │   ┌───────────────────┐                        │     │
    │   │ Usage Statistics  ├────────────┐           │     │
    │   │ (agent hooks)     │            │           │     │
    │   └───────────────────┘            ▼           │     │
    │                      ┌───────────────────┐     │     │
    │                      │ Quality Reporter  │◄────┘     │
    │                      │ Agent (ongoing)   │           │
    │                      │ Charts & Tables   │           │
    │                      └───────────────────┘           │
    │                                                      │
    └──────────────────────────────────────────────────────┘
```

---

## Support

For support and questions, please contact through [Support Teams](https://teams.microsoft.com/l/channel/19%3Aeee9e52c88524567bc93ebb3ed4d4bd9%40thread.tacv2/AI-Community%20Kiro%20CLI%20Agents%20Users?groupId=47a2e146-1483-4999-807d-52b33c7f3fa2&tenantId=92e84ceb-fbfd-47ab-be52-080c6b87953f).
