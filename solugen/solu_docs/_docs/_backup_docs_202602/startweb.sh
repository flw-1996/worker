#!/bin/bash
#bash startweb.sh test 5001
#bash startweb.sh 5001
#bash startweb.sh

APP_NAME="python api/main.py"

stop_process() {
    PIDS=$(pgrep -f "$APP_NAME" | grep -v $$)
    [ -z "$PIDS" ] && return 0
    
    echo "⏳ Stopping: $PIDS"
    kill -s SIGINT $PIDS 2>/dev/null
    sleep 3
    
    PIDS=$(pgrep -f "$APP_NAME" | grep -v $$)
    [ -n "$PIDS" ] && kill -9 $PIDS 2>/dev/null && echo "⚠️ Force killed: $PIDS"
}

stop_process
rm -f coco.log solugen.log

if [ "$1" = "test" ]; then
    MODE="test"
    PORT="${2:-5000}"
elif [[ "$1" =~ ^[0-9]+$ ]]; then
    MODE="prod"
    PORT="$1"
else
    MODE="prod"
    PORT="5000"
fi

if [ "$MODE" = "test" ]; then
    echo "ℹ️ Running in test mode (foreground) on port $PORT"
    python api/main.py --port $PORT &
    sleep 1
    echo "✅ API service started successfully on port $PORT"
    wait
else
    echo "ℹ️ Running in production mode (background) on port $PORT"
    nohup python api/main.py --port $PORT > solugen.log 2>&1 &
    sleep 1
    echo "✅ Launched API process: $(pgrep -f "$APP_NAME" | grep -v $$) on port $PORT"
fi
