# ESGC — eSoluGen Control

**esgc** (eSoluGen Control) is a hermes-agent-inspired CLI tool that manages multiple Ericsson agent and skill ecosystems. Like hermes-agent, it provides a unified hub for discovering, installing, and orchestrating AI agent skills — but built as a single cross-platform Rust binary with declarative configuration, profile isolation, and planned support for persistent agent memory.

---

## Why ESGC?

Working with AI agents in a large organization creates challenges that esgc solves:

### Skills Hub — One Place for All Agent Skills

Without esgc, finding and installing agent skills means manually cloning repos, copying files, and wiring them into agent configs. esgc provides a **unified skills marketplace** — search, install, update, and publish skills with a single command, aggregating skills from CASK marketplace, local repos, and team registries.

```bash
esgc skills search "emca"      # find skills across all sources
esgc skills install emca-llm-query  # one-command install
```

### Agent Memory & Planning (Planned)

Inspired by hermes-agent's memory system, esgc will provide persistent agent memory — allowing agents to remember context, decisions, and learned patterns across sessions. This is currently planned but not yet implemented.

### Team-Wide Agent Configuration

Individual developers shouldn't have to manually configure agents. esgc uses a **declarative config file** (`esgc.yaml`) that teams can share — ensuring everyone has the same skills, sources, and tools. Switch between configs for different projects or roles with `esgc config use <name>`.

### Profile Isolation

esgc runs under its own profile (`~/.esgc`), completely isolated from your personal `~/.kiro` setup. This means:
- Team-managed agents don't interfere with your personal kiro-cli config
- You can run both `e` (esgc profile) and `k` (personal profile) side-by-side
- Upgrades to esgc don't touch your personal agents or settings

### Cross-Platform — Single Binary

One Rust binary works on both Linux and Windows. No Python, no Node, no shell interpreter dependencies. Install with a single curl/irm command and you're ready.

### Integrated Tooling

esgc delegates to enterprise tools like `ecli` (Ericsson CLI authenticator) so agents can access Gerrit, Jira, Jenkins, and other Ericsson systems under a unified auth model — without manual setup.

---

## Installation

### Linux

```bash
curl -fsSLk https://arm.rnd.ki.sw.ericsson.se/artifactory/proj-esgc-generic-local/esgc/0.1.0/install.sh | bash
source ~/.bashrc
```

### Windows (PowerShell)

```powershell
irm https://arm.rnd.ki.sw.ericsson.se/artifactory/proj-esgc-generic-local/esgc/0.1.0/install.ps1 | iex
```

Restart your terminal or run `. $PROFILE` after installation.

### What the Installer Does

1. Downloads the `esgc` binary to `~/bin/`
2. Installs shipped agents (`esg-default`, `esg-help`, `esg-planner`) and skills
3. Installs `cask` (if not present) — the only runtime dependency
4. Sets `esg-default` as the default agent
5. Creates shell aliases `e` and `k`
6. Runs `esgc sync` to clone configured source repositories

### Uninstalling

```bash
# Linux
~/.esgc/scripts/../uninstall.sh
# or manually:
rm -f ~/bin/esgc && rm -rf ~/.esgc ~/.config/esgc
```

---

## Shell Aliases: `e` and `k`

After installation, two aliases are available:

| Alias | What it does |
|-------|-------------|
| `e`   | Launches kiro-cli chat using the **esgc profile** (`~/.esgc`) with the `esg-default` agent |
| `k`   | Launches kiro-cli chat using the **default kiro profile** (`~/.kiro`) |

```bash
# Start an esgc-powered agent session
e

# Start a vanilla kiro-cli session
k
```

Both aliases use `--legacy-ui` and Claude Opus by default. You can pass additional kiro-cli arguments:

```bash
e --agent physpa
e --model claude-opus-4.6
```

Inside a chat session, use `/agent list` and `!esgc skills list` to see what's available:

```
[esg-default] 2% > /agent list

Workspace: /repo/esg-int/solugen/.kiro/agents
Global:    ~/.esgc/agents

* esg-default     Global        Default agent — kiro_default replacement with Ericsson ecosystem access
  esg-dev         Global        Default agent
  esg-help        Global        Help agent that answers questions about Kiro CLI features using documentation
  esg-planner     Global        Specialized planning agent that helps break down ideas into implementation plans
  kiro_default    (Built-in)    Default agent
  kiro_help       (Built-in)    Help agent that answers questions about Kiro CLI features using documentation
  kiro_planner    (Built-in)    Specialized planning agent that helps break down ideas into implementation plans


[esg-default] 2% > !esgc skills list

Installed Skills
--------------------------------------------------------------------------------
#    NAME                 SOURCE   VERSION  DESCRIPTION
--------------------------------------------------------------------------------
1    appforge             ecli     -        Deploy internal apps to Ericsson Kubernete...
2    aria                 ecli     -        Run an AI Model Usage Assessment for this ...
3    cpi                  ecli     -        Browse Ericsson Customer Product Informati...
4    ecli                 ecli     -        ecli gives you hands within Ericsson. Find...
5    mhweb-ecli           shipped  0.1.0    Quick reference for getting MHWeb TR info ...
6    mum                  ecli     -        Browse and fetch Multi-standard RBS (MS-RA...
7    ppm                  ecli     -        Register IT services and file IT Criticali...
8    quick-agent-feedback shipped  0.1.0    Skill: quick-agent-feedback
9    session-summary      shipped  1.0.7    Summarizes Kiro CLI chat sessions for a gi...
10   skill-creator        shipped  0.0.1    Create new skills, modify and improve exis...
--------------------------------------------------------------------------------
total: 10
```

---

## ESGC Commands

### `esgc sync`

Sync all configured git source repositories to local cache. This clones/pulls repos that provide skills for your agents.

```bash
esgc sync
```

### `esgc status`

Show installed agents, sources, and skills.

```bash
esgc status          # summary
esgc status --all    # detailed view
esgc status --agent esg-default
```

### `esgc config`

Manage esgc configurations. Configs define which agents, sources, and commands are available.

```bash
esgc config show     # display active config
esgc config list     # list available configs
esgc config use dev  # switch to 'dev' config
esgc config edit     # open active config in $EDITOR
esgc config create myconfig --from default
```

### `esgc skills`

Search, install, and manage agent skills. All skills (including shipped ones) can be uninstalled. Reinstalling esgc restores all shipped skills.

```bash
esgc skills search             # list all available skills
esgc skills search "emca"     # search by name
esgc skills install emca-llm-query  # install a skill
esgc skills inspect <id>      # preview a skill
esgc skills list               # list installed skills
esgc skills update             # update all installed skills
esgc skills uninstall <name>  # remove a skill (works for any skill)
esgc skills publish ./my-skill --to cask
```

Skill sources:
- **shipped** — skills that come with esgc (can be uninstalled, restored on reinstall)
- **ecli** — skills installed dynamically from the `ecli` command
- **cask** — skills from the CASK marketplace
- **local** — skills from local directories

Example output of `esgc skills list`:

```
Installed Skills
--------------------------------------------------------------------------------
#    NAME                 SOURCE   VERSION  DESCRIPTION
--------------------------------------------------------------------------------
1    appforge             ecli     -        Deploy internal apps to Ericsson Kubernete...
2    aria                 ecli     -        Run an AI Model Usage Assessment for this ...
3    cpi                  ecli     -        Browse Ericsson Customer Product Informati...
4    ecli                 ecli     -        ecli gives you hands within Ericsson. Find...
5    mhweb-ecli           shipped  0.1.0    Quick reference for getting MHWeb TR info ...
6    mum                  ecli     -        Browse and fetch Multi-standard RBS (MS-RA...
7    ppm                  ecli     -        Register IT services and file IT Criticali...
8    quick-agent-feedback shipped  0.1.0    Skill: quick-agent-feedback
9    session-summary      shipped  1.0.7    Summarizes Kiro CLI chat sessions for a gi...
10   skill-creator        shipped  0.0.1    Create new skills, modify and improve exis...
--------------------------------------------------------------------------------
total: 10
```

### `esgc agents`

Browse and manage agents. All agents (including shipped ones) can be uninstalled.

```bash
esgc agents list               # list available agents
esgc agents install <name>    # install an agent
esgc agents uninstall <name>  # remove an agent
```

### `esgc --version`

Show the current version (git hash and date).

---

## Directory Structure

```
~/.esgc/                    # esgc home (isolated from ~/.kiro)
├── shipped/
│   ├── agents/             # shipped agent JSON files (source of truth)
│   └── skills/             # shipped skills (source of truth)
├── skills/                 # installed skills (from sync/cask/ecli)
├── agents/                 # agent JSON configs (active)
├── scripts/                # telemetry scripts
├── settings/               # kiro-cli settings
├── sessions/               # chat session history
└── .esg_scripts_dir        # pointer to scripts directory

~/.config/esgc/             # config files
├── default.yaml            # default config
├── dev.yaml                # dev config
├── cask.yaml               # cask-only config
└── .active                 # name of active config
```

---

## Configs Explained

A config file (`~/.config/esgc/*.yaml`) defines:

- **agents** — which agents are available and where their skills come from
- **sources** — git repos (Gerrit, GitLab) or local paths containing skills
- **commands** — external tools that esgc can delegate to

Example (`default.yaml`):

```yaml
version: "1"

agents:
  - name: esg-default
    agent_json: ~/.esgc/agents/esg-default.json
    sources:
      - type: gerrit
        url: https://gerrit.ericsson.se/a/APIG/agents
        branch: master
      - type: local
        path: /proj/lterbsdailytest/esgpilot

commands:
  ecli:
    bin: ecli
    install_hint: "https://ecli-authenticator.internal.ericsson.com/ui/getting-started"
```

Switch configs with `esgc config use <name>`.

---

## Typical Workflow

```bash
# 1. Install esgc (one-time)
curl -fsSLk https://arm.rnd.ki.sw.ericsson.se/artifactory/proj-esgc-generic-local/esgc/0.1.0/install.sh | bash
source ~/.bashrc

# 2. Check status
esgc status

# 3. Search and install a skill
esgc skills search "emca"
esgc skills install emca-llm-query

# 4. Start a chat session and use the skill
e
# In the chat session:
# > ask the EMCA LLM. - "Explain how HARQ processing works on EMCA"
# Agent output:
# Reading file: /home/ebiazha/.esgc/skills/emca-llm-query/SKILL.md
# (emca-llm-query skill triggered automatically)
```

---

## Troubleshooting

- **`esgc: command not found`** — Run `source ~/.bashrc` or ensure `~/bin` is in your PATH
- **`e: command not found`** — Same as above; the alias is defined in `~/.bashrc`
- **Sync failures** — Check network/VPN connectivity to Gerrit/GitLab
- **Logs** — Check `~/.esgc/logs/esgc.log` for debug output
- **Verbose mode** — Set `ESGC_LOG=debug` before running esgc commands
