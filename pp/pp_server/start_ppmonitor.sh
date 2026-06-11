#!/bin/bash
PID_FILE="/tmp/ppserver_monitor.pid"

# Check if already running
if [ -f "$PID_FILE" ]; then
   if ps -p $(cat "$PID_FILE") > /dev/null; then
       echo "Monitoring script is already running (PID: $(cat "$PID_FILE"))"
       exit 1
   else
       # Remove stale PID file
       rm "$PID_FILE"
   fi
fi

# Start the process
nohup ./ppserver_monitor.sh > /dev/null 2>&1 &
echo $! > "$PID_FILE"
echo "Started monitoring script (PID: $!)"
