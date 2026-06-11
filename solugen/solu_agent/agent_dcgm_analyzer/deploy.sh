#!/bin/bash
# 部署 dcgm-analyzer-agent 到本地 kiro-cli

set -e

AGENT_NAME="dcgm-analyzer-agent"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENT_FILE="$SCRIPT_DIR/${AGENT_NAME}.json"
KIRO_AGENT_DIR="$HOME/.kiro/agents"
KIRO_AGENT_SUBDIR="$KIRO_AGENT_DIR/$AGENT_NAME"

cd "$SCRIPT_DIR"

# 检查 kiro-cli
command -v kiro-cli >/dev/null 2>&1 || { echo "❌ kiro-cli not found"; exit 1; }

# 检查必要文件
for f in dcgm-analyzer-agent.json PROMPT.md DCGM_REFERENCE.md; do
    [ ! -f "$f" ] && { echo "❌ 缺少文件: $SCRIPT_DIR/$f"; exit 1; }
done

# 清理旧文件
echo "🗑️  清理旧文件..."
rm -f "$KIRO_AGENT_DIR/${AGENT_NAME}.json"
rm -rf "$KIRO_AGENT_SUBDIR"

# 部署 agent -> ~/.kiro/agents/
mkdir -p "$KIRO_AGENT_SUBDIR"
python3 -c "
import json, re
deploy_dir = '$KIRO_AGENT_SUBDIR'
obj = json.load(open('$AGENT_FILE', encoding='utf-8'))
obj['prompt'] = f'file://{deploy_dir}/PROMPT.md'
obj['resources'] = [f'file://{deploy_dir}/DCGM_REFERENCE.md']
obj['toolsSettings'] = {
    'fs_read': {'allowedPaths': [f'{deploy_dir}/**/*.md', f'{deploy_dir}/**/*.json', f'{deploy_dir}/**/*.txt']},
    'grep':    {'allowedPaths': [f'{deploy_dir}/**/*.md', f'{deploy_dir}/**/*.json', f'{deploy_dir}/**/*.txt']}
}
content = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', json.dumps(obj, ensure_ascii=False, indent=2))
open('$KIRO_AGENT_DIR/${AGENT_NAME}.json', 'w', encoding='utf-8').write(content)
" || { echo "❌ JSON generation failed"; exit 1; }

cp "$SCRIPT_DIR/PROMPT.md" "$KIRO_AGENT_SUBDIR/PROMPT.md"
cp "$SCRIPT_DIR/DCGM_REFERENCE.md" "$KIRO_AGENT_SUBDIR/DCGM_REFERENCE.md"

kiro-cli settings chat.enableContextUsageIndicator true 2>/dev/null || true
kiro-cli settings chat.enableThinking true 2>/dev/null || true

echo "✅ ${AGENT_NAME} 部署完成"
echo ""
echo "Manual test:"
echo "  kiro-cli chat --agent $AGENT_NAME \"列出所有 GPU\""
