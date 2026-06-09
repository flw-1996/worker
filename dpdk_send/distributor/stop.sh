#!/bin/bash

# 1. 终止所有正在运行的 distributor_app 进程
pids=$(pgrep -f "distributor_app")
if [ -n "$pids" ]; then
    echo "Terminating running distributor_app processes:"
    echo "$pids"
    kill $pids
    sleep 2
    # 强制终止未退出的进程
    kill -9 $pids 2>/dev/null
fi

# 2. 清理僵尸进程的父进程
zombie_ppids=$(ps -eo pid,ppid,stat,command | awk '/[d]istributor_app/ && $3 ~ /Z/ {print $2}' | sort -u)
if [ -n "$zombie_ppids" ]; then
    echo "Terminating parents of zombie processes:"
    echo "$zombie_ppids"
    kill $zombie_ppids
    sleep 2
    # 强制终止未退出的父进程
    kill -9 $zombie_ppids 2>/dev/null
fi

echo "All distributor_app processes and their zombies have been terminated."