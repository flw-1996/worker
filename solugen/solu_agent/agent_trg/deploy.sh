#!/bin/bash

set -e

# Configuration
AGENT_JSON_FILE="trg-agent.json"
AGENT_NAME="trg-agent"
VERBOSE=false

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [-v|--verbose]"
            exit 1
            ;;
    esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [ ! -f "install.sh" ]; then
    echo "Error: install.sh not found"
    exit 1
fi

echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║                                                                            ║"
echo "║  🔧 STEP 1: Running install.sh...                                          ║"
echo "║                                                                            ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
bash install.sh
if [ $? -ne 0 ]; then
    echo "Error: Installation failed"
    exit 1
fi

if [ "$VERBOSE" = true ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════════════════════╗"
    echo "║                                                                            ║"
    echo "║  🧪 STEP 2: Test Agent with Question                                      ║"
    echo "║                                                                            ║"
    echo "╚════════════════════════════════════════════════════════════════════════════╝"
    echo ""

    QUESTION="Hello"

    echo "ℹ️  Asking: '$QUESTION'"

    if timeout 60 kiro-cli chat --agent "$AGENT_NAME" --no-interactive "$QUESTION" > /tmp/agent_test_output.txt 2>&1; then
        echo ""
        echo "=========================================================="
        echo "RESPONSE:"
        echo "=========================================================="
        cat /tmp/agent_test_output.txt
        echo "✅ Agent test completed successfully"
    else
        EXIT_CODE=$?
        if [ $EXIT_CODE -eq 124 ]; then
            echo "❌ Test timed out after 60 seconds"
        else
            echo "⚠️  Agent test completed with return code: $EXIT_CODE"
            cat /tmp/agent_test_output.txt
        fi
    fi
fi

echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║                                                                            ║"
echo "║  ✨ STEP 3: MANUAL TEST                                                    ║"
echo "║                                                                            ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
echo "kiro-cli chat --agent $AGENT_NAME"
echo "=========================================================="

echo "Deployment completed successfully"
