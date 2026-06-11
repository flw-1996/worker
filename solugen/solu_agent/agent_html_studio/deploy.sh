#!/bin/bash
# 部署 vizcraft-agent 到本地 kiro-cli

set -e

AGENT_NAME="vizcraft-agent"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENT_FILE="$SCRIPT_DIR/${AGENT_NAME}.json"
KIRO_AGENT_DIR="$HOME/.kiro/agents"

cd "$SCRIPT_DIR"

# 检查 kiro-cli
command -v kiro-cli >/dev/null 2>&1 || { echo "❌ kiro-cli not found"; exit 1; }

# 检查必要文件
for f in sync_prompt.py PROMPT.md; do
    [ ! -f "$f" ] && { echo "❌ 缺少文件: $SCRIPT_DIR/$f"; exit 1; }
done

# 同步 PROMPT.md -> json
echo "🔄 Syncing PROMPT.md -> json..."
python3 sync_prompt.py || { echo "❌ sync_prompt.py failed"; exit 1; }

# 清理旧文件
echo "🗑️  清理旧文件..."
rm -f "$KIRO_AGENT_DIR/${AGENT_NAME}.json" "$KIRO_AGENT_DIR/PROMPT.md"
if [ -d "$HOME/.kiro/skills" ]; then
    count=$(ls -d "$HOME/.kiro/skills"/*/ 2>/dev/null | wc -l)
    rm -rf "$HOME/.kiro/skills"/*
    echo "   removed $count skills"
fi

# 部署: sanitize + validate + copy
mkdir -p "$KIRO_AGENT_DIR"
python3 -c "
import json, re
content = open('$AGENT_FILE', encoding='utf-8').read()
content = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', content)
json.loads(content)
open('$KIRO_AGENT_DIR/${AGENT_NAME}.json', 'w', encoding='utf-8').write(content)
" || { echo "❌ JSON validation failed"; exit 1; }
cp "$SCRIPT_DIR/PROMPT.md" "$KIRO_AGENT_DIR/PROMPT.md"

# kiro-cli settings
kiro-cli settings chat.enableContextUsageIndicator true 2>/dev/null || true
kiro-cli settings chat.enableThinking true 2>/dev/null || true

echo "✅ ${AGENT_NAME} 部署完成"
echo ""
echo "Manual test:"
echo "  kiro-cli chat --agent $AGENT_NAME \"generate a KPI dashboard\""
