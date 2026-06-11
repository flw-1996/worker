FT ISAC agent is a test assistant for FT ISAC bbReplay environment, including to start testcase, monitor running status, collect logs and data from all servers, analyze KPI results, verify against NBV baseline, and send test report emails.

**📺 Watch the Demo**: [FT ISAC Agent Introduction Video](https://play.ericsson.net/media/t/1_5mljd2y0)

## Prerequisites
- Installed KIRO CLI

```
module add kiro_cli/latest
```
- Authenticated KIRO CLI [Guide](https://ericsson.sharepoint.com/sites/AutAppDev/SitePages/Amazon-Kiro-CLI-Installation-Instructions.aspx#c.-common-installation-steps-for-windows-wsl-and-linux)
- SSH access to all test servers(replay Host/Fusion/VB server, sensing servers). Currently host server IP is 10.163.233.103
- Each SP under test has a dedicated directory under host server xe103's home path, with directory name starting with 'SP'
- Under the SP directory, there should be a CI_SCRIPTS* directory for storing replay host configuration and related content
- Under the SP directory, there should be an ISAC UP directory with name CXP2010407_1-*, the agent will extract the R-state from the directory name as CXP VERSION for subsequent use
- Under the ISAC UP directory, there should be a subdirectory with the same name CXP2010407_1-* for white UP, and/or subdirectory such as ftcx_bbfusion-CXC2014826_1-* for black lmc. If black lmc exists, it will be used with priority
- Under the SP directory, there should be a tools directory for storing vbnew.py
- On each sensing server, there should be sensing lmc matching the CXP VERSION under xe's home directory, either as white UP in CXP2010407_1-${CXP_VERSION} directory or as black lmc in ftcx_bbsensing-CXC2014825_1-${CXP_VERSION} directory, also black lmc will be used with priority if it exists


## Install

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-isac/install | bash
```

### How to Launch ft-isac-bbRep Agent

```
kiro-cli chat --agent ft-isac-bbRep
```

Or within Kiro CLI:
```
/agent swap ft-isac-bbRep
```

## Quick Start
Say: **"help"** to have a command overview

## Commands

### 1. Run BBReplay Test (Automated Execution)
Say: **"start bbreplay"** or **"run bbreplay"**

The agent will guide you through the full automated workflow:
1. **SP Name Selection**: Provide or confirm the SP name (e.g., `SP_demo`)
   - If you provide SP name in command (e.g., "start bbreplay SP_demo"), it validates the format
   - If SP name matches last used one in current kiro-cli session, skips verification
   - Otherwise verifies SP name exists on remote replayHost server
   - When switching to a different SP, previous CASE_NAME, CXP_VERSION, and LOG_DIR are cleared
2. **Version Detection**: Automatically detects CXP version
3. **Test Case Selection**: Lists all available test cases, choose one (0-13)
4. **Automatic Execution**: Starts Fusion/VB/VF servers, then starts sensing servers (in parallel) and replayHost
5. **Automatic Monitoring**: Monitors every 30 seconds until replay completes and all counts from servers stable for two consecutive checks
6. **Auto VB Trajectory Generation**: Generates VB trajectory data when test completes
7. **Next Steps Prompt**: Suggests collect → analyze → send → run another → stop

### 2. Monitor Running Tests Manually
Say: **"monitor"**

For manual monitoring (without prior bbreplay run in current session):
- Provide `SP_NAME`, `CASE_NAME`, `CXP_VERSION` when prompted
- Uses same monitoring logic and completion criteria as automatic monitoring
- When complete, suggests: generate → collect → analyze → send → run another → stop

### 3. Generate VB Trajectory Manually
Say: **"generate"**

> **Note**: ALWAYS generate VB trajectory before typing stop/clear

The agent will:
- Use CASE_NAME from current session (or prompt if missing)
- Generate trajectory data via VB server API
- Display generation results

### 4. Collect Logs and Data
Say: **"collect"**

The agent will:
- Prompt for any missing parameters (SP_NAME, CASE_NAME, CXP_VERSION)
- Gather all logs and data files from all servers
- Display collection results with save location
- Remember the log directory path (LOG_DIR) for subsequent analyze/send steps

Collected data includes:
- ReplayHost logs
- Fusion server logs, config files
- VB server logs and trajectories.xlsx
- Sensing server logs, config files, and /dev/shm/sensing data

Logs and data are saved on the host server at: `/home/xe/<SP_NAME>/logs/logs_${SP_NAME}_${TESTCASE}_${TIMESTAMP}/`

### 5. Analyze Test Results
Say: **"analyze"**

The agent will:
- Prompt for any missing parameters (SP_NAME, CASE_NAME, LOG_DIR)
- If LOG_DIR was saved from a previous collect step, uses it automatically
- Run KPI analysis on collected data (via jcasKpiPlot.py on host server)
- Extract KPI values (false negative/positive, azimuth/altitude error)
- Read fusion parameters
- Download KPI result images (PNG) to local `/tmp/kpi_images_<SP_NAME>_<CASE_NAME>/`
- Generate summary report at `/tmp/kpi_summary_<SP_NAME>_<CASE_NAME>.md`
- Ask if you want to verify KPI against NBV baseline

**KPI Verification** (optional):
- Compares actual KPI values against baseline values in NBVKpi.json
- Tolerance: 1%
- Results: PASSED, FAILED, or SKIPPED (for multi-range cases or missing baselines)
- Verification results are appended to the summary report

### 6. Send Test Report Email
Say: **"send"**

> **Note**: Requires analyze to be completed first

The agent will:
1. **Show Recipients**: Display current To/CC recipients from `~/.kiro/agents/ft-isac-bbRep/recipients.md`
2. **Modify Recipients** (optional): Add/change To and CC email addresses
3. **Generate Report**: Create test report from mail template + KPI summary
4. **Send Email**: Send test report summary with KPI result images as JPEG attachments. Each image is attached individually (not zipped)

Recipients are persisted in `~/.kiro/agents/ft-isac-bbRep/recipients.md` and reused across sessions.

### 7. Stop All Processes
Say: **"clear"** or **"stop"**

The agent will:
- Stop all processes on all servers (replayHost, sensing, VB, fusion)
- Clean up monitor cache files
- Clean up temporary files (KPI summaries, image directories)

> **Recommended**: Execute stop/clear before exiting kiro-cli or when any process starts abnormally

## Typical Workflow

### Full Automated Flow
```
start bbreplay → (auto: monitor → generate) → collect → analyze → send → stop
```

### Manual Flow
```
monitor → generate → collect → analyze → send → stop
```

### Running Multiple Test Cases
After completing one test case, you can run another without exiting:
```
... → send → run (same or new SP) → collect → analyze → send → stop
```

## Support

For issues or questions, please contact qiuyue.shi@ericsson.com
