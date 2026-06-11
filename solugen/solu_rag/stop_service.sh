#!/bin/bash
# Stop vector store service script

PORT=${1:-8009}

echo "Stopping vector store service (port: $PORT)..."

# Find and kill processes by port
PID=$(lsof -ti :$PORT)

if [ -n "$PID" ]; then
    echo "Found process PID: $PID"
    kill -15 $PID
    sleep 2
    
    # Check if still running
    if kill -0 $PID 2>/dev/null; then
        echo "Force stopping process..."
        kill -9 $PID
    fi
    
    echo "✓ Service stopped"
else
    echo "No service found running on port $PORT"
fi

# Also kill by process name (for multi-worker scenarios)
PROCESS_PIDS=$(pgrep -f "start_vector_service.py")
if [ -n "$PROCESS_PIDS" ]; then
    echo "Found additional processes: $PROCESS_PIDS"
    for pid in $PROCESS_PIDS; do
        echo "Stopping process $pid..."
        kill -15 $pid
    done
    sleep 2
    
    # Force kill if still running
    for pid in $PROCESS_PIDS; do
        if kill -0 $pid 2>/dev/null; then
            echo "Force stopping process $pid..."
            kill -9 $pid
        fi
    done
fi

echo "✓ All vector store services stopped"