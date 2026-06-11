#!/bin/bash

pids=$(pgrep -f "replay.sh")
if [ -n "$pids" ]; then
    echo "Terminating running replay.sh processes:"
    echo "$pids"
    kill $pids
    sleep 2
    kill -9 $pids 2>/dev/null
fi

zombie_ppids=$(ps -eo pid,ppid,stat,command | awk '/[d]eploy.sh/ && $3 ~ /Z/ {print $2}' | sort -u)
if [ -n "$zombie_ppids" ]; then
    echo "Terminating parents of zombie processes:"
    echo "$zombie_ppids"
    kill $zombie_ppids
    sleep 2
    kill -9 $zombie_ppids 2>/dev/null
fi

sudo pkill -9 -f "allocParse"
stty echo sane

echo "All replay.sh processes and their zombies have been terminated."