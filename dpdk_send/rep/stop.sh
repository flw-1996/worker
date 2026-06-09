#!/bin/bash

pids=$(pgrep -f "rep")
if [ -n "$pids" ]; then
    echo "Terminating running rep processes:"
    echo "$pids"
    kill $pids
    sleep 2
    kill -9 $pids 2>/dev/null
fi

zombie_ppids=$(ps -eo pid,ppid,stat,command | awk '/[r]ep/ && $3 ~ /Z/ {print $2}' | sort -u)
if [ -n "$zombie_ppids" ]; then
    echo "Terminating parents of zombie processes:"
    echo "$zombie_ppids"
    kill $zombie_ppids
    sleep 2
    kill -9 $zombie_ppids 2>/dev/null
fi

echo "All rep processes and their zombies have been terminated."