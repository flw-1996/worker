This document provides instructions for installing, launching, and using the DTAR2Moshell Agent (v0.0.2) in KIRO CLI.

# Introduction
The DTAR2Moshell agent is an intelligent orchestrator that converts test descriptions from DTAR Excel files, GTMS, or direct user input into executable Moshell scripts. It uses a **Skills + Sub-agents architecture** to automate the end-to-end pipeline from test case parsing to script generation.

## Current capabilities:
  - Parse DTAR Case List Excel files (`.xlsx`, `.csv`, `.tsv`) and extract FV test cases automatically with agentic column detection.
  - Fetch test cases directly from GTMS by Test Case ID or System ID.
  - Extract structured parameters from test descriptions (including precondition commands).
  - Compute output file paths and naming based on CTC and test slogan.
  - Delegate Moshell script generation to `moshell-agent` sub-agent (up to 4 in parallel).
  - Generate precondition handling with Phase A (CONFIGURE) and Phase B (VERIFY).
  - Verify generated `.mos` files on disk with automatic retry on failure.

## Architecture

The agent operates as an orchestrator with defined **Skills** and **Sub-agents**:

| Skills (Orchestrator-owned) | Description |
|-----------------------------|-------------|
| `parse_dtar_excel` | Parse Excel/CSV input into structured JSON |
| `fetch_gtms_test_cases` | Login to GTMS, fetch test instructions by TC ID or System ID |
| `compute_output_paths` | Sanitize slogans, build file names, resolve OUTPUT_DIR |
| `extract_parameters` | Parse test descriptions into structured Parameters block |
| `verify_files` | Check .mos files exist on disk, handle retries |

| Sub-agents (Delegated) | Description |
|-------------------------|-------------|
| `moshell-agent` | Generate Moshell script content + write `.mos` file to disk |

# Prerequisites

- Install and authenticate KIRO CLI
  - [KIRO CLI Installation Instructions](https://ericsson.sharepoint.com/sites/AutAppDev/SitePages/Amazon-Kiro-CLI-Installation-Instructions.aspx)
- Install Moshell agent
  - [Moshell Agent Guide](https://solugen.cnbj.gic.ericsson.se/#/app/docs?page=1_Overview%20and%20Getting%20Started)

# Install DTAR2Moshell Agent in KIRO CLI
Run the installation script from any directory:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/dtar2moshell/install | bash
```

## Notes:

1. **Environment Restriction**: This script only runs validly on your E2C server.
2. **Installation Behavior**: This script creates a symlink from `~/.kiro/agents/dtar2moshell.json` to the shared agent configuration. It will back up any existing agent file before overwriting.

# How to Launch DTAR2Moshell Agent
You can start the agent in two ways:

1. **Directly via KIRO CLI chat mode:**

```
kiro-cli chat --agent dtar2moshell
```

2. **From KIRO CLI interactive mode:**

- First run:
```
kiro-cli
```

- Then execute:
```
/agent swap dtar2moshell
```

# How to Use DTAR2Moshell Agent

## Input Sources

The agent accepts three types of input:

1. **DTAR Case List Excel/CSV File** — provide the path to an `.xlsx`, `.csv`, or `.tsv` file containing test cases. The parser auto-detects columns by header name (case-insensitive).
2. **GTMS Test Cases** — provide GTMS Test Case ID(s) (e.g., `4G5G-224740`), System ID(s) (UUID format), or an Excel file containing IDs. The agent will prompt for GTMS credentials.
3. **Direct User Input** — describe a test scenario in free text.

## Typical Usage (DTAR Excel)

After launching the agent, provide the DTAR Excel file path:

```
Please generate moshell scripts from /repo/$USER/DTAC_CaseList_SP8340-3.xlsx
```

The agent will then:

1. **Parse** the Excel/CSV file using the `parse_dtar_excel` skill (auto-installs `openpyxl` in a temporary venv).
2. **Filter** to FV test cases only using a three-tier filter:
   - Tier 1: FV-specific sheet exists (e.g., "FV case", "FV_case") → keep only those.
   - Tier 2: No FV sheet → look for FV-prefixed test cases across all sheets.
   - Tier 3: No FV content found → ask user which sheets to process.
3. **Compute** output file names: `{CTC}_{sanitized_test_slogan}.mos`.
4. **Create** the output directory: `./<SP_ID>/`.
5. **Extract parameters** from each test description (including precondition set/setm commands).
6. **Dispatch** test cases to `moshell-agent` sub-agent in batches of 4 for parallel Moshell script generation.
7. **Verify** each generated `.mos` file exists on disk (retries up to 2 times if missing).
8. **Print** a final summary of total, successful, and failed/skipped test cases.

## Typical Usage (GTMS)

Provide GTMS Test Case IDs directly:

```
Please generate moshell scripts for GTMS test cases 4G5G-224740, 4G5G-224741
```

The agent will:

1. **Prompt** for GTMS credentials (username/password) if not provided.
2. **Fetch** test case data from GTMS using the `fetch_gtms_test_cases` skill.
3. **Compute** output file names: `{test_case_id}_{sanitized_name}.mos`.
4. **Extract parameters** and **dispatch** to `moshell-agent` sub-agent.
5. **Verify** and **print** summary.

## Output

Generated scripts are placed in a directory named after the SP identifier:

```
./<SP_ID>/
  1_1_MOM_bSChannelBwDL_and_bSChannelBwUL_can_be_set_to_10_and_15_in_ENM.mos
  2_1_10_MHZ_cell_Can_enable_by_setting_MOM_bSChannelBwDL_and_bSChannelBwUL_to_10_G3_BB.mos
  ...
```

### Precondition Handling in Generated Scripts

Generated scripts include two-phase precondition handling:

- **Phase A (CONFIGURE)**: Executes all `set`/`setm`/`labsysconwrite` commands from the Precondition section to configure the node.
- **Phase B (VERIFY)**: Uses `get` + `if` assertions to confirm each configured value was applied correctly.

## Script Validation (Optional)

# How to Upgrade DTAR2Moshell Agent
Currently, upgrading is done by re-installation. The installation script will remove the existing symlink before installing the latest version:

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/dtar2moshell/install | bash
```

# Tips

## Terminal Display Issue

If the agent output is not displayed correctly (e.g., colors or formatting look broken), you need to enable system theme colors in your terminal:

**Edit → Profile Preferences → Colors** → Enable **"Use colors from system theme"**

This ensures the terminal renders the agent's colored output properly.

# Common Issues and Troubleshooting
- **Excel parse failure**:
    * Ensure the Excel file has at least one naming column ("Test Slogan", "Title", or "Description").
    * The parser auto-detects columns by header name (case-insensitive).
    * Supported formats: `.xlsx`, `.csv`, `.tsv`.
- **No FV cases found**:
    * The agent uses a three-tier filter. If no FV sheet or FV-prefixed test cases are found, it will ask you which sheets to process.
- **GTMS login failure**:
    * Verify your signum and password are correct.
    * The agent reuses the auth token across fetches in the same session.
- **Missing `.mos` files after generation**:
    * The agent retries failed generations up to 2 times automatically. Check the final summary for skipped test cases.
- **Installation failure**:
    * Verify KIRO CLI is installed and authenticated.
    * Ensure you are running on your E2C server.
- **Startup failure or no agent response**:
    * Ensure KIRO CLI can run other commands normally.
    * Check local logs to locate error messages.

# Contact and Feedback
For further assistance or unresolved issues, please contact the DTAR2Moshell agent maintainers.
