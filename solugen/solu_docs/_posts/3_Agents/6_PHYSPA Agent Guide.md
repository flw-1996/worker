# PHY Solution Package Analyzer Agent

## Overview

The PHYSPA (PHY Solution Package Analyzer) agent provides comprehensive analysis of Ericsson Solution Package (SP) implementations in the nrbbphy project.

📺 [Watch the PHYSPA demo video](https://play.ericsson.net/media/t/1_2k6gmzj3)

## Install

```
curl -fsSLk https://solugen.cnbj.gic.ericsson.se/manifest-bb/install | bash
```

## Key Features

- **Automated SP Analysis**: Complete workflow from git history to documentation
- **Call Graph Generation**: Uses Kiro CLI built-in tree-sitter for comprehensive call analysis
- **MCT Analysis**: Multi-Component Test analysis with AST generation
- **Integration Analysis**: Cross-component dependency mapping
- **Autonomous Execution**: Runs complete analysis without user intervention

## Usage

The PHYSPA agent is invoked automatically when analyzing Solution Packages. See the agent configuration for detailed workflow steps.

```
kiro-cli chat --agent physpa
```

## Tools Integration

- **Kiro CLI tree-sitter**: Built-in AST-based call graph generation (C, Python)
- **git**: Version control history analysis
- **grep/ripgrep**: Pattern matching and code search
