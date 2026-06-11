#!/bin/bash
# 'bash startpf.sh' or 'bash startpf.sh test' to start promptflow service

PYTHON_EXEC=$(which python3 2>/dev/null || which python 2>/dev/null)
    if [ -z "$PYTHON_EXEC" ]; then
        echo "❌ Error: Python interpreter not found"
        exit 1
    fi

PYTHON_BIN_DIR=$(dirname "$PYTHON_EXEC")
echo "ℹ️ Python bin directory: $PYTHON_BIN_DIR"

PF_APP_NAME="pf flow serve --source . --port 8014"
PF_APP_CMD="pf flow serve --source . --port 8014 --host 0.0.0.0 --skip-open-browser"
SOLUGEN_ENV_FILE="$HOME/.config/solugen/env.conf"
mkdir -p "$HOME/.config/solugen"

handle_interrupt() {
    echo "==============================="
    echo "⚠️ Caught interrupt signal (Ctrl+C/Ctrl+Z), stopping..."
    cleanup
    exit 130
}

trap handle_interrupt SIGINT SIGTERM SIGTSTP SIGQUIT

cleanup() {
    echo "⚠️ Cleaning up..."
    stop_process_with_int
    if [ -f "$SOLUGEN_ENV_FILE" ]; then
        if rm -f "$SOLUGEN_ENV_FILE" 2>/dev/null; then
            echo "✅ Successfully deleted file: $SOLUGEN_ENV_FILE"
            echo "================================="
        else
            echo "❌ Failed to delete file: insufficient permissions or file is in use"
            echo "================================="
        fi
    else
        echo "ℹ️ File does not exist, no need to delete: $SOLUGEN_ENV_FILE"
        echo "================================="
    fi
}

stop_process_with_int() {
    if [ -z "$PF_APP_NAME" ] || [ -z "$PYTHON_BIN_DIR" ]; then
        echo "❌ Error: PF_APP_NAME or PYTHON_BIN_DIR is not set"
        return 1
    fi

    MATCH_PATTERN="$PYTHON_BIN_DIR.*$PF_APP_NAME"
    echo "================================="
    echo "⏳ Finding process matching pattern: '$MATCH_PATTERN'"

    PF_PIDS=$(pgrep -f "$MATCH_PATTERN" | grep -v $$)

    if [ -z "$PF_PIDS" ]; then
        echo "⚠️ No matching process found with pattern: '$MATCH_PATTERN'"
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

        echo "⏳ Sending SIGTERM to process $PID_WILL_KILL (graceful stop)"
        if kill -s SIGINT $PID_WILL_KILL 2>/dev/null; then
            echo "ℹ️ SIGTERM sent to $PID_WILL_KILL successfully"
            echo "✅ Graceful termination complete. Process were successfully killed"
        else
            echo "❗ Failed to send SIGTERM to $PID_WILL_KILL (graceful stop failed)"
            graceful_failed=1
        fi
    done

    sleep 3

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
            echo "✅ Force termination complete. All $kill_success process were successfully killed"
        else
            echo "⚠️ Force termination finished with issues. $kill_success process killed, $kill_failed process failed to kill"
        fi
    fi

    echo "✅ Process termination finished. See above for results"
    echo "⚠️ Verify with CMD: pgrep -f \"$MATCH_PATTERN\""
    echo "================================="
}

if [ "$1" = "stop" ]; then
    stop_process_with_int
    exit 0
fi

select_dev_env() {
    echo "======================================"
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
                echo "❌ Invalid input! Default 1 (Local) will be selected"
                env_value=1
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

    echo "⚠️ SOLUGEN_DEV_ENV has been set to: $SOLUGEN_DEV_ENV (permanently)"
    echo "======================================"
}

main() {
    stop_process_with_int

    echo "⏳ Deleting old pf.log file..."
    rm -f pf.log
    echo "ℹ️ Old pf.log deleted successfully"

    select_dev_env

    echo "⏳ Entering solu_agent directory and starting PF service..."
    cd ./solu_agent || {
        echo "❌ Error: Failed to enter ./solu_agent directory (path not exist)"
        exit 1
    }

    if [ "$1" = "test" ]; then
        echo "ℹ️ Running in test mode (foreground)"
        echo "ℹ️ Press Ctrl+\\ (backslash) to force quit if Ctrl+C doesn't work"
        $PF_APP_CMD || true
        cleanup
        exit 0
    else
        echo "ℹ️ Running in production mode (background)"
        nohup $PF_APP_CMD > ../pf.log 2>&1 &
        cd - > /dev/null
    fi

    sleep 10
    PF_NEW_PIDS=$(pgrep -f "$PF_APP_NAME" | grep -v $$)
    sleep 10
    if [ -n "$PF_NEW_PIDS" ]; then
        echo "======================================"
        echo "✅ PF service launched successfully!"
        echo "✅ Launched PF process ID(s): $PF_NEW_PIDS"
        echo "ℹ️ Log file path: $(realpath ../pf.log)"
        echo "--------------------------------------"
        echo "ℹ️ PF process details:"
        for pid in $PF_NEW_PIDS; do
            ps -fp "$pid"
            echo "--------------------------------------"
        done
        echo "======================================"
    else
        echo "======================================"
        echo "❌ Error: PF service failed to launch!"
        echo "ℹ️ Check log for details: $(realpath ../pf.log)"
        echo "======================================"
    fi

}

# 启动主流程
main "$1"