#!/bin/bash

set -e

# Configuration
VERBOSE=false
SKIP_KNOWLEDGE=true

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -k|--knowledge)
            SKIP_KNOWLEDGE=false
            shift
            ;;
        *)
            echo "Unknown option: $1"
            echo "Usage: $0 [-v|--verbose] [-k|--knowledge]"
            exit 1
            ;;
    esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

KIRO_AGENT_DIR="$HOME/.kiro/agents"

# 清理旧的 agent 文件
echo ""
echo "🗑️  清理旧 agent 文件..."
for name in mcg-agent mcg-coder; do
    rm -f "$KIRO_AGENT_DIR/${name}.json" && echo "   removed ${name}.json" 2>/dev/null
    rm -rf "$KIRO_AGENT_DIR/${name}_context" && echo "   removed ${name}_context/" 2>/dev/null
    rm -rf "$HOME/.kiro/knowledge_bases/${name}" && echo "   removed knowledge_bases/${name}/" 2>/dev/null
done

# 检查必要文件
REQUIRED_FILES="convert_templates_to_kirocli_format.py update_agent_mcg_to_kirocli.py update_agent_mcg_coder_to_kirocli.py setup_knowledge.sh"
if [ "$SKIP_KNOWLEDGE" = false ]; then
    REQUIRED_FILES="$REQUIRED_FILES update_agent_mcg_knowledge.py update_agent_mcg_coder_knowledge.py"
fi
for f in $REQUIRED_FILES; do
    [ ! -f "$f" ] && { echo "❌ 缺少文件: $SCRIPT_DIR/$f"; exit 1; }
done

NK_FLAG=""
[ "$SKIP_KNOWLEDGE" = true ] && NK_FLAG="-nk"

# ── STEP 0: Knowledge setup ──
if [ "$SKIP_KNOWLEDGE" = false ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════════════════════╗"
    echo "║  🔧 STEP 0: Setting up knowledge...                                        ║"
    echo "╚════════════════════════════════════════════════════════════════════════════╝"
    echo ""
    bash setup_knowledge.sh || { echo "Error: Knowledge setup failed"; exit 1; }
else
    echo ""
    echo "ℹ️  Skipping knowledge setup (use -k to enable)"
fi

# ── STEP 1: Convert templates (shared) ──
echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║  📋 STEP 1: Converting templates to formats...                             ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
python3 convert_templates_to_kirocli_format.py || { echo "Error: Template conversion failed"; exit 1; }

# ── STEP 2: Deploy mcg-agent ──
echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║  🚀 STEP 2: Deploying mcg-agent...                                        ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
python3 update_agent_mcg_to_kirocli.py $NK_FLAG || { echo "❌ STEP 2 FAIL: mcg-agent deployment failed"; exit 1; }
[ ! -f "mcg-agent.json" ] && { echo "❌ STEP 2 FAIL: mcg-agent.json not generated"; exit 1; }
python3 -c "import json; json.load(open('mcg-agent.json', encoding='utf-8'))" 2>/dev/null \
    || { echo "❌ STEP 2 FAIL: mcg-agent.json 不是合法 JSON"; exit 1; }
[ ! -f "$KIRO_AGENT_DIR/mcg-agent.json" ] && { echo "❌ STEP 2 FAIL: mcg-agent.json 未部署到 $KIRO_AGENT_DIR"; exit 1; }
echo "✅ STEP 2 PASS: mcg-agent deployed"

# ── STEP 3: Deploy mcg-coder ──
echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║  🚀 STEP 3: Deploying mcg-coder...                                        ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
python3 update_agent_mcg_coder_to_kirocli.py $NK_FLAG || { echo "❌ STEP 3 FAIL: mcg-coder deployment failed"; exit 1; }
[ ! -f "mcg-coder.json" ] && { echo "❌ STEP 3 FAIL: mcg-coder.json not generated"; exit 1; }
python3 -c "import json; json.load(open('mcg-coder.json', encoding='utf-8'))" 2>/dev/null \
    || { echo "❌ STEP 3 FAIL: mcg-coder.json 不是合法 JSON"; exit 1; }
[ ! -f "$KIRO_AGENT_DIR/mcg-coder.json" ] && { echo "❌ STEP 3 FAIL: mcg-coder.json 未部署到 $KIRO_AGENT_DIR"; exit 1; }
echo "✅ STEP 3 PASS: mcg-coder deployed"

# ── STEP 4: Update knowledge ──
if [ "$SKIP_KNOWLEDGE" = false ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════════════════════╗"
    echo "║  📚 STEP 4: Updating agent knowledge...                                   ║"
    echo "╚════════════════════════════════════════════════════════════════════════════╝"
    echo ""
    python3 update_agent_mcg_knowledge.py || { echo "Error: mcg-agent knowledge update failed"; exit 1; }
    python3 update_agent_mcg_coder_knowledge.py || { echo "Error: mcg-coder knowledge update failed"; exit 1; }
else
    echo ""
    echo "ℹ️  Skipping knowledge update (use -k to enable)"
fi

# ── STEP 5: Test ──
if [ "$VERBOSE" = true ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════════════════════╗"
    echo "║  🧪 STEP 5: Test Agent with Question                                      ║"
    echo "╚════════════════════════════════════════════════════════════════════════════╝"
    echo ""
    QUESTION="🚨🚨🚨 CRITICAL REMINDER: You MUST use Kiro Knowledge Base: How to configure BoCS1.1"
    echo "ℹ️  Asking: '$QUESTION'"
    if timeout 60 kiro-cli chat --agent mcg-agent --no-interactive "$QUESTION" > /tmp/agent_test_output.txt 2>&1; then
        echo ""; echo "=== RESPONSE ==="; cat /tmp/agent_test_output.txt
        echo "✅ Agent test completed successfully"
    else
        EXIT_CODE=$?
        [ $EXIT_CODE -eq 124 ] && echo "❌ Test timed out after 60 seconds" || { echo "⚠️  Return code: $EXIT_CODE"; cat /tmp/agent_test_output.txt; }
    fi
fi

echo ""
echo "╔════════════════════════════════════════════════════════════════════════════╗"
echo "║  ✨ Deployment completed!                                                  ║"
echo "╚════════════════════════════════════════════════════════════════════════════╝"
echo ""
echo "Manual test:"
echo "  kiro-cli chat --agent mcg-agent \"How to disable NR cell\""
echo "  kiro-cli chat --agent mcg-coder \"disable NR cell\""
