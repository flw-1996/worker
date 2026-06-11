#!/bin/bash
SCRIPT_DIR="$(dirname $(dirname $(realpath $0)))"
TARGETS_FILE="$SCRIPT_DIR/common/.monitor_targets"

# Default monitor paths
DEFAULT_TARGETS="/workspace/ejiomaa/solugen
/workspace/ezhamuf/solugen/solu_rag"

# Parse arguments
INTERVAL_SEC=600  # default 600s (10 min)
while getopts "t:" opt; do
    case $opt in
        t) INTERVAL_SEC=$OPTARG ;;
    esac
done

# Convert to minutes, minimum 1 minute
if [ $INTERVAL_SEC -lt 60 ]; then
    echo "❌ Interval cannot be less than 60 seconds (1 minute)"
    exit 1
fi
INTERVAL_MIN=$(( INTERVAL_SEC / 60 ))

echo "=== EricAI Token Monitor Setup ==="
echo ""
echo "Check interval: every ${INTERVAL_MIN} minute(s)"
echo ""
echo "Default monitor paths:"
echo "$DEFAULT_TARGETS" | while read -r p; do echo "  - $p"; done
echo ""

# Ask if user wants to add more paths
read -p "Do you want to monitor additional paths? (yes/no): " answer
EXTRA_TARGETS=""
if [ "$answer" = "yes" ] || [ "$answer" = "y" ]; then
    echo "Enter paths (one per line, empty line to finish):"
    while true; do
        read -p "  Path: " path
        [ -z "$path" ] && break
        EXTRA_TARGETS="$EXTRA_TARGETS
$path"
    done
fi

# Save monitor targets
echo "$DEFAULT_TARGETS$EXTRA_TARGETS" > "$TARGETS_FILE"
echo ""
echo "✅ Monitor paths saved to $TARGETS_FILE:"
cat "$TARGETS_FILE" | while read -r p; do [ -n "$p" ] && echo "  - $p"; done

# Configure crontab
VENV_DIR="${VIRTUAL_ENV:-}"
if [ -z "$VENV_DIR" ]; then
    echo "❌ No virtual environment active. Please activate your venv first."
    exit 1
fi
echo "Python venv: $VENV_DIR"

# Configure crontab
JOB="*/$INTERVAL_MIN * * * * /bin/bash -c 'source $VENV_DIR/bin/activate && cd $SCRIPT_DIR && python common/ericai_token_check.py all' >> $SCRIPT_DIR/common/ericai_token.log 2>&1"

# Replace or add
if crontab -l 2>/dev/null | grep -q "ericai_token_check.py"; then
    crontab -l 2>/dev/null | grep -v "ericai_token_check.py" | { cat; echo "$JOB"; } | crontab -
    echo "✅ crontab updated"
else
    (crontab -l 2>/dev/null; echo "$JOB") | crontab -
    echo "✅ crontab added"
fi

# Clear old log and cooldown, add marker
echo "========== Setup at $(date '+%Y-%m-%d %H:%M:%S') ==========" > "$SCRIPT_DIR/common/ericai_token.log"
rm -f "$SCRIPT_DIR/common/.email_cooldown"

echo ""
echo "Current crontab:"
crontab -l | grep ericai_token_check
