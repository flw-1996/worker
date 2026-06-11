#!/bin/bash
# 本地 kiro-cli 环境检查与配置
# 用法: bash setup_kirocli.sh
#
# 检查项: kiro-cli 安装/更新、moshell、登录状态、依赖

set +e

KIRO_BIN_DIR="$(dirname "$(which kiro-cli 2>/dev/null || echo /usr/local/bin/kiro-cli)")"
LOGIN_CMD="kiro-cli login --license pro --identity-provider https://d-9367077c28.awsapps.com/start --region eu-west-1 --use-device-flow"
MOSHELL_INSTALL_BASE="/usr/local"

echo "╔══════════════════════════════════════════════╗"
echo "║  Kiro-CLI 本地环境配置                        ║"
echo "╚══════════════════════════════════════════════╝"
echo ""

# ============================================================
# Step 1: 检查本机 kiro-cli
# ============================================================
echo "📋 Step 1: 检查 kiro-cli..."

if ! command -v kiro-cli &>/dev/null; then
    echo "  ❌ kiro-cli 未安装"
    exit 1
fi

echo "  ✅ kiro-cli 已安装: $(kiro-cli --version 2>/dev/null)"

echo "  ⏳ 检查更新..."
UPDATE_OUT=$(kiro-cli update 2>&1)
if echo "$UPDATE_OUT" | grep -qi "already.*latest\|up.to.date\|no update"; then
    echo "  ✅ 已是最新版本"
else
    echo "  ✅ 已更新: $(kiro-cli --version 2>/dev/null)"
fi
echo ""

# ============================================================
# Step 2: 检查/安装 moshell
# ============================================================
echo "📋 Step 2: 检查 moshell..."

find_moshell() {
    local p=$(which moshell 2>/dev/null)
    [ -n "$p" ] && { echo "$p"; return; }
    find /usr/local /opt "$HOME" -maxdepth 4 -name "moshell" -path "*/moshell/moshell" -type f 2>/dev/null | head -1
}

MOSHELL_BIN=$(find_moshell)

if [ -n "$MOSHELL_BIN" ]; then
    echo "  ✅ moshell 已安装: $MOSHELL_BIN"
else
    echo "  ⚠️  moshell 未安装"
    read -p "  请输入 moshell zip 下载链接（留空跳过）: " MOSHELL_URL
    if [ -n "$MOSHELL_URL" ]; then
        MOSHELL_ZIP_NAME=$(basename "$MOSHELL_URL")
        MOSHELL_DIR_NAME="${MOSHELL_ZIP_NAME%.zip}"
        MOSHELL_HOME="$MOSHELL_INSTALL_BASE/$MOSHELL_DIR_NAME"

        echo "  ⏳ 下载 moshell -> $MOSHELL_HOME ..."
        sudo mkdir -p "$MOSHELL_HOME"
        MOSHELL_ZIP="$MOSHELL_HOME/$MOSHELL_ZIP_NAME"
        if sudo wget --no-check-certificate --progress=bar:force -O "$MOSHELL_ZIP" "$MOSHELL_URL"; then
            echo "  ⏳ 解压并安装..."
            cd "$MOSHELL_HOME"
            sudo unzip -o "$MOSHELL_ZIP"
            INSTALL_SCRIPT=$(find "$MOSHELL_HOME" -maxdepth 1 -name "moshell_install" -type f | head -1)
            if [ -n "$INSTALL_SCRIPT" ]; then
                echo -e "0\n\t\ny\ny" | sudo bash "$INSTALL_SCRIPT"
            fi
            sudo rm -f "$MOSHELL_ZIP"
            MOSHELL_BIN=$(find "$MOSHELL_HOME" -name "moshell" -path "*/moshell/moshell" -type f | head -1)
            if [ -n "$MOSHELL_BIN" ]; then
                if grep -q "alias moshell=" /etc/bash.bashrc 2>/dev/null; then
                    sudo sed -i "s|alias moshell=.*|alias moshell='$MOSHELL_BIN'|" /etc/bash.bashrc
                else
                    echo "alias moshell='$MOSHELL_BIN'" | sudo tee -a /etc/bash.bashrc > /dev/null
                fi
                echo "  ✅ moshell 安装完成: $MOSHELL_BIN"
            else
                echo "  ❌ moshell 安装失败，请手动检查 $MOSHELL_HOME"
                exit 1
            fi
        else
            echo "  ❌ 下载失败"
            sudo rm -f "$MOSHELL_ZIP"
            exit 1
        fi
    else
        echo "  ℹ️  跳过 moshell 安装"
    fi
fi
echo ""

# ============================================================
# Step 3: 检查依赖
# ============================================================
echo "📋 Step 3: 检查依赖..."

# python3
if command -v python3 &>/dev/null; then
    echo "  python3 ✅ ($(python3 --version 2>&1))"
else
    echo "  python3 ❌ 请安装 python3"
fi

# httpx
if python3 -c "import httpx" 2>/dev/null; then
    echo "  httpx ✅"
else
    echo "  httpx ❌ (pip install httpx)"
fi

# pandoc
if command -v pandoc &>/dev/null; then
    echo "  pandoc ✅ ($(pandoc --version | head -1))"
else
    echo "  pandoc ⚠️  未安装（trg agent 需要）"
fi

# java
if command -v java &>/dev/null; then
    echo "  java ✅"
else
    echo "  java ⚠️  未安装（moshell 需要）"
fi
echo ""

# ============================================================
# Step 4: 检查登录状态
# ============================================================
echo "📋 Step 4: 检查 kiro-cli 登录状态..."

STATUS=$(kiro-cli whoami 2>&1)
if echo "$STATUS" | grep -q "Logged in"; then
    echo "  ✅ 已登录"
    echo "  $STATUS" | head -5
else
    echo "  ⚠️  未登录，启动登录流程..."
    $LOGIN_CMD
    STATUS=$(kiro-cli whoami 2>&1)
    if echo "$STATUS" | grep -q "Logged in"; then
        echo "  ✅ 登录成功"
    else
        echo "  ❌ 登录失败，请手动执行: $LOGIN_CMD"
    fi
fi
echo ""

# ============================================================
# Step 5: 确保工作目录
# ============================================================
echo "📋 Step 5: 确保工作目录..."
mkdir -p /tmp/trg/input /tmp/trg/output /tmp/lumina_studio /tmp/dcgm
echo "  ✅ 目录就绪"
echo ""

echo "╔══════════════════════════════════════════════╗"
echo "║  ✨ 环境检查完成                              ║"
echo "╚══════════════════════════════════════════════╝"
