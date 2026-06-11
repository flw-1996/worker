# DCGM Analyzer Agent — Reference

## Overview

## DCG Data Collection Commands

| Command | Description | Node Type |
|---------|-------------|-----------|
| dcgm    | Collect full mandatory data (modump, logs, PM ROPs, COLI, ESI) | CPP/COM/YANG |
| dcge    | Emergency data collection (use before restart, small ESI) | CPP/COM |
| dcgf    | Fetch logs/ROPs/CV as zipfile only | CPP/COM |
| dcgk    | Collect MO dump only (kget format, supports multiple nodes) | CPP/COM/YANG |
| dcgb    | Collect all backups as zipfile | COM |
| dcgmsr  | Mandatory data + SS7 + RNC-specific | CPP (RNC) |
| dcgmi   | Mandatory data + IP printouts | CPP |
| dcgma   | Mandatory data + ATM/AAL2 printouts | CPP |
| dcgms   | Mandatory data + SS7 printouts | CPP |
| dcgmr   | Mandatory data + RNC-specific | CPP (RNC) |

## Common Options

```
dcgm -m 24              Collect ROPs from the last 24 hours
dcgm -e 2 hours         Collect event ROPs from the last 2 hours
dcgm -d 30              Collect logs from the last 30 days
dcgm -d 2 hours         Collect logs from the last 2 hours
dcgm -k 0               Small ESI (COM nodes)
dcgm -k -1              Static ESI (COM nodes)
dcgm -f !relation=      Exclude relation MOs
dcgm -t 3600            Max allowed execution time 3600 seconds
dcgm /path/to/logdir    Specify custom output directory
```

Output path: `~/moshell_logfiles/logs_moshell/dcg/<node>/<date_time>/`

---

## Viewing / Parsing a dcgm zip

| Command | Description |
|---------|-------------|
| `pmr -l /path/to/dcgm.zip` | Parse PM ROP report offline |
| `pmx <mofilter> <counter> -l /path/to/dcgm.zip` | Parse PM counters offline |
| `diff /path/to/dcgm.zip` | Compare MO parameters |
| `diffs /path/to/dcgm.zip` | Compare System Constants (MSRBS) |
| `lfc /path/to/dcgm.zip` | Load COLI files in offline mode |

---

## Comparing Two DCGM Zip Files

Run moshell in offline mode without specifying a zip (or with any zip), then use the `diff` command with two zip paths:

Interactive mode:
```
moshell
diff <dcgm1.zip> <dcgm2.zip>
```

Non-interactive mode (for scripting/automation):
```bash
moshell <dcgm1.zip> "diff <dcgm2.zip>" > /tmp/dcgm/diff_output.log 2>&1 ; CSVFILE=$(ls -t ~/moshell_logfiles/logs_moshell/diff/$(date +%Y%m%d)/*.csv 2>/dev/null | head -1) ; cp "$CSVFILE" /tmp/dcgm/diff_result.csv 2>/dev/null ; echo "=== DIFF RESULT: $CSVFILE ($(wc -l < "$CSVFILE") lines) ===" ; head -100 "$CSVFILE"
```

Example:
```bash
moshell /tmp/dcgm/input/node52.zip "diff /tmp/dcgm/input/node53.zip" > /tmp/dcgm/diff_output.log 2>&1 ; CSVFILE=$(ls -t ~/moshell_logfiles/logs_moshell/diff/$(date +%Y%m%d)/*.csv 2>/dev/null | head -1) ; cp "$CSVFILE" /tmp/dcgm/diff_result.csv 2>/dev/null ; echo "=== DIFF RESULT: $CSVFILE ($(wc -l < "$CSVFILE") lines) ===" ; head -100 "$CSVFILE"
```

Notes:
- Use `;` (not `&&`) because moshell may exit with non-zero status even on success
- `ls -t | head -1` gets only the latest CSV
- Outputs first 100 lines directly; full CSV saved at `/tmp/dcgm/diff_result.csv`
- CSV format: `MOClass;Attribute;Flag;nrMOs;CurrentValue;ReferenceValue`

Moshell will unpack both zips, parse their MO dumps, and produce a comparison report:

- `MO  Attribute  Value1  Value2` — parameters that differ between the two dumps
- `MOs only found in dump 1` — MOs present in zip1 but not zip2
- `MOs only found in dump 2` — MOs present in zip2 but not zip1
- `Attributes only found in dump 1/2` — attributes unique to one side

Output files saved automatically:
- CSV report: `$diffcsvfile` — `~/moshell_logfiles/logs_moshell/diff/<date>/<name>.csv`
- Command file to align dump1 params to dump2 values: `$diffcmdfile` — same path with `.mos` extension

To convert the `.mos` command file to trun/emas format:
```
u! <commandfile>
```

---

## Notes

- If MO layer is unavailable on CPP nodes: run `uv nocorba=1` before dcg commands
- YANG nodes additionally support `-c <profile>` and `-de <ddb-enddate>` options
- For `pmr` offline parsing, use the `$enmfiles.zip` variable to point to ENM ropfiles path
- `diff` between two dcgm zips is available in offline mode; `diff` against a single zip compares against the currently loaded dump
