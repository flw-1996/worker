#!/bin/bash
# 'bash startcli.sh' to start promptflow interaction mode
rm -f coco.log

PYTHON_EXEC=$(which python3 2>/dev/null || which python 2>/dev/null)
    if [ -z "$PYTHON_EXEC" ]; then
        echo "❌ Error: Python interpreter not found"
        exit 1
    fi

PYTHON_BIN_DIR=$(dirname "$PYTHON_EXEC")
echo "ℹ️ Python bin directory: $PYTHON_BIN_DIR"

PF_APP_NAME="promptflow._cli._pf._service"

cleanup() {
    echo ""
    echo "⚠️ Cleaning up..."
    stop_process_with_int
    [ -f "$SOLUGEN_ENV_FILE" ] && rm -f "$SOLUGEN_ENV_FILE" 2>/dev/null && echo "✅ Deleted: $SOLUGEN_ENV_FILE"
    echo "================================="
}

handle_interrupt() {
    cleanup
    exit 130
}

trap handle_interrupt SIGINT SIGTERM SIGQUIT

stop_process_with_int() {
    if [ -z "$PF_APP_NAME" ] || [ -z "$PYTHON_BIN_DIR" ]; then
        echo "❌ Error: PF_APP_NAME or PYTHON_BIN_DIR is not set"
        return 1
    fi

    MATCH_PATTERN="$PYTHON_BIN_DIR.*$PF_APP_NAME"
    echo "================================="
    echo "⏳ Finding processes matching pattern: '$MATCH_PATTERN'"

    PF_PIDS=$(pgrep -f "$MATCH_PATTERN" | grep -v $$)

    if [ -z "$PF_PIDS" ]; then
        echo "⚠️ No matching processes found with pattern: '$MATCH_PATTERN'"
        echo "================================="
        return 0
    fi

    echo "⚠️ Found matching process IDs: $PF_PIDS"
    local graceful_failed=0

    for PID_WILL_KILL in $PF_PIDS; do
        if ! ps -p $PID_WILL_KILL > /dev/null; then
            echo "ℹ️ Process $PID_WILL_KILL does not exist, skipping"
            continue
        fi

        echo "⏳ Sending SIGINT to process $PID_WILL_KILL (graceful stop)"
        if kill -s SIGINT $PID_WILL_KILL 2>/dev/null; then
            echo "ℹ️ SIGINT sent to $PID_WILL_KILL successfully"
            echo "✅ Graceful termination complete. Process were successfully killed"
        else
            echo "❗ Failed to send SIGINT to $PID_WILL_KILL (graceful stop failed)"
            graceful_failed=1
        fi
    done

    sleep 5

    PF_PIDS=$(pgrep -f "$MATCH_PATTERN" | grep -v $$)

    if [ -n "$PF_PIDS" ] || [ $graceful_failed -eq 1 ]; then
        echo "⚠️ Process requiring force termination: $PF_PIDS"
        local kill_success=0
        local kill_failed=0
        
        for PID_WILL_KILL in $PF_PIDS; do
            echo "⏳ Sending SIGKILL to process $PID_WILL_KILL (force termination)"
            if kill -s SIGKILL $PID_WILL_KILL 2>/dev/null; then
                sleep 0.5
                local retry=0
                local is_dead=0
                while [ $retry -lt 3 ]; do
                    if ! ps -p $PID_WILL_KILL > /dev/null 2>&1; then
                        is_dead=1
                        break
                    fi
                    sleep 0.3
                    ((retry++))
                done
                
                if [ $is_dead -eq 1 ]; then
                    echo "✅ Successfully killed process $PID_WILL_KILL with SIGKILL"
                    ((kill_success++))
                else
                    echo "❌ Failed to kill process $PID_WILL_KILL (still running after 3 checks)"
                    ((kill_failed++))
                fi
            else
                echo "❌ Failed to send SIGKILL to process $PID_WILL_KILL (invalid PID or permission issue)"
                ((kill_failed++))
            fi
        done
        
        if [ $kill_failed -eq 0 ]; then
            echo "✅ Force termination complete. All $kill_success process were successfully killed."
        else
            echo "⚠️ Force termination finished with issues. $kill_success process killed, $kill_failed process failed to kill."
        fi
    fi

    echo "✅ Process termination finished. See above for results."
    echo "⚠️ Verify with CMD: pgrep -f \"$MATCH_PATTERN\""
    echo "================================="
}

if [ "$1" = "stop" ]; then
    stop_process_with_int
    exit 0
fi

PF_APP_CMD="pf flow test --flow solu_agent/cli_flow.dag.yaml --interactive"
SOLUGEN_ENV_FILE="$HOME/.config/solugen/env.conf"
mkdir -p "$HOME/.config/solugen"

# 命令行交互选择环境 + 导出环境变量
select_dev_env() {
    while true; do
        read -p "✨ Please select the development environment (0: LAB Server, 1: Local PC): " env_choice
        
        case $env_choice in
            0)
                echo "✅ LAB Development environment selected"
                env_value=0
                break
                ;;
            1)
                echo "✅ Local Laptop Development environment selected"
                env_value=1
                break
                ;;
            *)
                echo "❌ Invalid input! Default 0 (Lab) will be selected."
                env_value=0
                break
                ;;
        esac
    done

    echo "export SOLUGEN_DEV_ENV=$env_value" > "$SOLUGEN_ENV_FILE"
    if [ -e "$SOLUGEN_ENV_FILE" ]; then
        file_info=$(stat -c "%A %U %G %s %y %n" "$SOLUGEN_ENV_FILE" 2>/dev/null || ls -l "$SOLUGEN_ENV_FILE")
        echo "⚠️ $file_info"
    else
        echo "❌ ls: cannot access '$SOLUGEN_ENV_FILE': No such file or directory"
    fi
    chmod +x "$SOLUGEN_ENV_FILE" 2>/dev/null
    source "$SOLUGEN_ENV_FILE"

    echo "✅ SOLUGEN_DEV_ENV has been set to: $SOLUGEN_DEV_ENV (permanently)"
    echo "================================="
}

main() {
    stop_process_with_int

    select_dev_env

    echo "⏳ Starting PF interaction service..."

    $PF_APP_CMD

}

# 启动主流程
main
