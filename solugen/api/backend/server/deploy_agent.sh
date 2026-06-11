#!/bin/bash
# 统一部署 solu_agent 下 agent_xxx 的脚本
# 流程: 本地部署 → Knowledge 配置 → ACP 重启
#
# 用法:
#   bash deploy_agent.sh --list                      # 列出所有可部署的 agent
#   bash deploy_agent.sh <agent_name> [-- args]      # 部署指定 agent
#   bash deploy_agent.sh <agent_name> <script> [-- args]  # 指定脚本
#   bash deploy_agent.sh --all [-- args]             # 部署所有 agent
#
# 示例:
#   bash deploy_agent.sh mcg                         # 部署 agent_mcg
#   bash deploy_agent.sh mcg kirocli/deploy.sh -- -k # 指定脚本并传参
#   bash deploy_agent.sh trg -- -v                   # 部署 agent_trg
#   bash deploy_agent.sh vizcraft                    # 部署 agent_html_studio
#   bash deploy_agent.sh mia                         # 部署 agent_mia
#   bash deploy_agent.sh --all                       # 部署所有

set +e

SCRIPT_NAME="deploy_agent.sh"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
AGENT_BASE="$PROJECT_ROOT/solu_agent"
LOCAL_AGENT_DIR="$HOME/.kiro/agents"

EXTRA_ARGS=()

# ── 打印醒目的步骤横幅 ──
print_step() {
    local step="$1" title="$2"
    echo ""
    echo "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓"
    echo "┃  [$SCRIPT_NAME] 📌 Step $step: $title"
    echo "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
    echo ""
}

find_deploy_scripts() {
    find "$1" -maxdepth 2 -name 'deploy*.sh' ! -name 'deploy_agent.sh' -type f 2>/dev/null | sort
}

# ── 列出所有 agent ──
do_list() {
    echo "╔══════════════════════════════════════════════╗"
    echo "║  可部署的 Agent 列表                          ║"
    echo "╚══════════════════════════════════════════════╝"
    echo ""
    local found=0
    for dir in "$AGENT_BASE"/agent_*/; do
        [ ! -d "$dir" ] && continue
        local scripts
        scripts=$(find_deploy_scripts "$dir")
        [ -z "$scripts" ] && continue
        local name=$(basename "$dir" | sed 's/^agent_//')
        echo "  📦 $name"
        while IFS= read -r s; do
            echo "     └─ ${s#$dir}"
        done <<< "$scripts"
        echo ""
        found=$((found + 1))
    done
    [ $found -eq 0 ] && { echo "  ❌ 没有找到任何包含 deploy 脚本的 agent"; return 1; }
    return 0
}

# ── 执行单个 deploy 脚本 ──
run_script() {
    local script="$1"
    local script_dir=$(dirname "$script")
    echo "🚀 执行: $script"
    echo "   参数: ${EXTRA_ARGS[*]:-（无）}"
    echo "────────────────────────────────────────"
    cd "$script_dir"
    bash "$(basename "$script")" "${EXTRA_ARGS[@]}"
    local rc=$?
    echo "────────────────────────────────────────"
    [ $rc -eq 0 ] && echo "✅ 完成: $script" || echo "❌ 失败 (exit $rc): $script"
    return $rc
}

# ── Knowledge 配置 ──
configure_knowledge() {
    print_step "2/4" "Knowledge 配置"

    echo "🔧 配置本地 settings..."
    mkdir -p "$HOME/.kiro/settings"
    kiro-cli settings knowledge.maxFiles 200
    kiro-cli settings knowledge.chunkSize 1024
    kiro-cli settings knowledge.chunkOverlap 256
    kiro-cli settings knowledge.indexType Best
    kiro-cli settings chat.disableMarkdownRendering true
    kiro-cli settings chat.disableAutoCompaction false
    kiro-cli settings chat.enableContextUsageIndicator true
    kiro-cli settings knowledge.defaultIncludePatterns '["**/*.md", "**/*.json", "**/*.mos", "**/*.txt", "**/*.pdf"]'
    kiro-cli settings knowledge.defaultExcludePatterns '["**/node_modules/**", "**/.git/**", "**/build/**", "**/__pycache__/**"]'
    echo "✅ 配置完成"
}

# ── 重启本地 ACP 进程 ──
restart_acp() {
    print_step "3/4" "重启 ACP 进程"

    echo "🔄 杀掉旧 ACP 进程..."
    pkill -f "kiro-cli acp" 2>/dev/null && echo "  ✅ killed" || echo "  ℹ️  no acp process running"
    echo "  （下次请求时自动重建）"
}

# ── 检查并创建必要目录 ──
ensure_dirs() {
    print_step "4/4" "检查工作目录"

    local dirs="/tmp/trg/input /tmp/trg/output /tmp/lumina_studio"
    echo "📁 确保目录存在: $dirs"
    mkdir -p $dirs 2>/dev/null || sudo mkdir -p $dirs
    echo "✅ 目录就绪"
}

# ── 部署后处理 ──
post_deploy() {
    configure_knowledge
    restart_acp
    ensure_dirs
}

# ── 批量部署 ──
do_all() {
    echo "╔══════════════════════════════════════════════╗"
    echo "║  批量部署所有 Agent                           ║"
    echo "╚══════════════════════════════════════════════╝"
    echo ""
    print_step "1/4" "本地部署"
    local total=0 ok=0 fail=0
    for dir in "$AGENT_BASE"/agent_*/; do
        [ ! -d "$dir" ] && continue
        local scripts
        scripts=$(find_deploy_scripts "$dir")
        [ -z "$scripts" ] && continue
        local name=$(basename "$dir" | sed 's/^agent_//')
        local first=$(echo "$scripts" | head -1)
        echo "━━━ $name ━━━"
        run_script "$first"
        [ $? -eq 0 ] && ok=$((ok + 1)) || fail=$((fail + 1))
        total=$((total + 1))
        echo ""
    done
    echo "📊 结果: 共 $total 个, 成功 $ok, 失败 $fail"
    post_deploy
}

# ── 单个 agent ──
do_agent() {
    local agent_name="$1"
    local script_rel="$2"
    local agent_dir="$AGENT_BASE/agent_$agent_name"

    if [ ! -d "$agent_dir" ]; then
        echo "❌ Agent 目录不存在: $agent_dir"
        echo "   用 --list 查看可用 agent"
        exit 1
    fi

    if [ -n "$script_rel" ]; then
        local target="$agent_dir/$script_rel"
        [ ! -f "$target" ] && { echo "❌ 脚本不存在: $target"; exit 1; }
        print_step "1/4" "本地部署"
        run_script "$target"
        post_deploy
        return
    fi

    local scripts
    scripts=$(find_deploy_scripts "$agent_dir")
    [ -z "$scripts" ] && { echo "❌ agent_$agent_name 下没有找到 deploy 脚本"; exit 1; }

    local count=$(echo "$scripts" | wc -l)
    if [ "$count" -eq 1 ]; then
        print_step "1/4" "本地部署"
        run_script "$scripts"
        post_deploy
        return
    fi

    echo "📦 agent_$agent_name 有 $count 个 deploy 脚本:"
    echo ""
    local i=1 arr=()
    while IFS= read -r s; do
        echo "  [$i] ${s#$agent_dir/}"
        arr+=("$s")
        i=$((i + 1))
    done <<< "$scripts"
    echo "  [0] 全部执行"
    echo ""
    read -p "请选择 [1]: " choice
    choice=${choice:-1}

    print_step "1/4" "本地部署"
    if [ "$choice" = "0" ]; then
        for s in "${arr[@]}"; do run_script "$s"; echo ""; done
    elif [ "$choice" -ge 1 ] 2>/dev/null && [ "$choice" -le "${#arr[@]}" ]; then
        run_script "${arr[$((choice - 1))]}"
    else
        echo "❌ 无效选择"; exit 1
    fi
    post_deploy
}

# ── 主入口 ──
case "${1:-}" in
    --list|-list|-l)
        do_list ;;
    --all|-all|-a)
        shift; EXTRA_ARGS=("$@"); do_all ;;
    --help|-help|-h|"")
        echo "用法:"
        echo "  bash deploy_agent.sh --list                      列出所有可部署 agent"
        echo "  bash deploy_agent.sh <agent> [script] [-- args]  部署指定 agent"
        echo "  bash deploy_agent.sh --all [-- args]             部署所有 agent"
        echo ""
        echo "流程: 本地部署 → Knowledge 配置 → ACP 重启 → 目录检查"
        echo ""
        echo "示例:"
        echo "  bash deploy_agent.sh mcg"
        echo "  bash deploy_agent.sh mcg kirocli/deploy.sh -- -k"
        echo "  bash deploy_agent.sh trg -- -v"
        echo "  bash deploy_agent.sh vizcraft"
        echo "  bash deploy_agent.sh mia"
        echo "  bash deploy_agent.sh --all"
        ;;
    *)
        AGENT="$1"; shift
        SCRIPT_PATH=""
        if [ -n "${1:-}" ] && [[ ! "$1" =~ ^- ]]; then
            SCRIPT_PATH="$1"; shift
        fi
        [ "${1:-}" = "--" ] && shift
        EXTRA_ARGS=("$@")
        do_agent "$AGENT" "$SCRIPT_PATH"
        ;;
esac
