#!/bin/bash
# Start vector store service script

# Set environment variables
export PYTHONPATH="${PYTHONPATH}:$(dirname $(dirname $(realpath $0)))"

# Default parameters
HOST="0.0.0.0"
PORT=8009
WORKERS=1
THREADS=1
DAEMON=true

# Parse command line arguments
while [ $# -gt 0 ]; do
    case $1 in
        --host)
            HOST="$2"
            shift 2
            ;;
        --port)
            PORT="$2"
            shift 2
            ;;
        --workers)
            WORKERS="$2"
            shift 2
            ;;
        --threads)
            THREADS="$2"
            shift 2
            ;;
        --daemon)
            DAEMON=true
            shift
            ;;
        -h|--help)
            echo "Usage: $0 [--host HOST] [--port PORT] [--workers WORKERS] [--threads THREADS] [--daemon]"
            echo "  --host     Service host address (default: 0.0.0.0)"
            echo "  --port     Service port (default: 8009)"
            echo "  --workers  Number of worker processes (default: 1)"
            echo "  --threads  Number of threads per worker (default: 1)"
            echo "  --daemon   Run in background mode"
            exit 0
            ;;
        *)
            echo "Unknown parameter: $1"
            exit 1
            ;;
    esac
done

# echo "Configuration:"
# echo "  Host: ${HOST}"
# echo "  Port: ${PORT}"
# echo "  Workers: ${WORKERS}"
# echo "  Threads: ${THREADS}"
echo "  Daemon mode: ${DAEMON}"

# Start service
if [ "$DAEMON" = "true" ]; then
    echo "Starting service in background mode..."
    nohup python3 -u start_vector_service.py --host ${HOST} --port ${PORT} --workers ${WORKERS} --threads ${THREADS} > vector_service.log 2>&1 &
    echo "Service started with PID: $!"
    echo "Log file: vector_service.log"
else
    echo "Starting service in foreground mode..."
    python3 start_vector_service.py --host ${HOST} --port ${PORT} --workers ${WORKERS} --threads ${THREADS}
fi