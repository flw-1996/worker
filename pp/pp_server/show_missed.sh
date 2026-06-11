#!/bin/bash
CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
source $CURRENT_DIR/common.sh

echo "------"
grep -e "Port 0,.*eth_stats.imissed" $APP_NAME.log | head -n 5
echo "" 
grep -e "Port 0,.*eth_stats.imissed" $APP_NAME.log | tail -n 5

echo "------"
grep -e "Port 1,.*eth_stats.imissed" $APP_NAME.log | head -n 5
echo "" 
grep -e "Port 1,.*eth_stats.imissed" $APP_NAME.log | tail -n 5

echo "------"
grep -e "Port 2,.*eth_stats.imissed" $APP_NAME.log | head -n 5
echo "" 
grep -e "Port 2,.*eth_stats.imissed" $APP_NAME.log | tail -n 5


# if [ $# -ne 2 ]; then
# 	echo "Usage  : $0 <log file> <port index>"
# 	exit 1
# fi
# 
# log_file=$1
# port_index=$2
# 
# grep -e "Port $port_index,.*eth_stats.imissed" $log_file
