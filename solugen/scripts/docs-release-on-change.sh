#!/bin/bash
# Release docs on change: polls origin/main and triggers git pull on solugen website when solu_docs/_posts/ changes.
# Usage: ./scripts/docs-release-on-change.sh
# Cron:  */5 * * * * /repo/esg-release/solugen/scripts/docs-release-on-change.sh

REPO_DIR="/repo/esg-release/solugen"
MARKER="$REPO_DIR/.esg-last-released-commit"
LOCKFILE="/tmp/.esg_docs_release_on_change.lock"
SOLUGEN_URL="https://solugen.cnbj.gic.ericsson.se/solu/git/pull"
GIT_PULL_TOKEN="6d750150b5a21632"
LOG_DIR="/proj/lterbsdailytest/esgpilot/central/logs"

# Bootstrap: clone if repo doesn't exist
if [ ! -d "$REPO_DIR/.git" ]; then
    git clone https://gerrit.ericsson.se/Bumblebees/ai/solugen "$REPO_DIR" --quiet || exit 1
fi

# Skip if previous release still running
if [ -f "$LOCKFILE" ]; then
    pid=$(cat "$LOCKFILE" 2>/dev/null)
    if kill -0 "$pid" 2>/dev/null; then
        exit 0
    fi
    rm -f "$LOCKFILE"
fi

cd "$REPO_DIR" || exit 0
git fetch origin main --quiet 2>/dev/null || exit 0

LATEST=$(git rev-parse origin/main 2>/dev/null) || exit 0
LAST=$(cat "$MARKER" 2>/dev/null)

[ "$LATEST" = "$LAST" ] && exit 0

# Check if solu_docs/_posts/ has changes
DOCS_CHANGED=$(git diff --name-only "$LAST".."$LATEST" -- solu_docs/_posts/ 2>/dev/null)
if [ -z "$DOCS_CHANGED" ] && [ -n "$LAST" ]; then
    # No docs changes, but still update marker
    echo "$LATEST" > "$MARKER"
    exit 0
fi

# Extract author info
AUTHOR_EMAIL="$(git log -1 --format='%ae' origin/main)"
COMMIT_SUBJECT=$(git log -1 --format='%s' origin/main)
COMMIT_SHORT=$(git log -1 --format='%h' origin/main)

# Lock and trigger
echo $$ > "$LOCKFILE"

# Update local repo
git reset --hard origin/main --quiet 2>/dev/null

# Trigger git pull on solugen website
PULL_RESULT=$(curl -sS -X POST "$SOLUGEN_URL" \
    -H "Content-Type: application/json" \
    -d "{\"token\":\"$GIT_PULL_TOKEN\",\"repos\":[\"/workspace/ejiomaa/solugen\"]}" 2>&1)

STATUS=$?

# Log
mkdir -p "$LOG_DIR" 2>/dev/null
LOG_FILE="$LOG_DIR/docs-release-on-change_$(date +%Y%m%d_%H%M%S).log"
{
    echo "Date: $(date)"
    echo "Commit: $COMMIT_SHORT - $COMMIT_SUBJECT"
    echo "Author: $AUTHOR_EMAIL"
    echo "Docs changed:"
    echo "$DOCS_CHANGED"
    echo "Pull result: $PULL_RESULT"
    echo "Status: $STATUS"
} > "$LOG_FILE" 2>/dev/null

# Update marker and email author
if [ $STATUS -eq 0 ]; then
    echo "$LATEST" > "$MARKER"
    if [ -n "$AUTHOR_EMAIL" ]; then
        echo "Your docs change has been published to https://solugen.cnbj.gic.ericsson.se

Commit: $COMMIT_SHORT - $COMMIT_SUBJECT
Files: 
$DOCS_CHANGED" | mail -s "[eSoluGen] Docs updated: $COMMIT_SUBJECT" "$AUTHOR_EMAIL" 2>/dev/null
    fi
fi

rm -f "$LOCKFILE"
exit $STATUS
