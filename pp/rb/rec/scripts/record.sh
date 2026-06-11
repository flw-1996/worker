#!/bin/bash
source ./common.sh

current_datetime=$(date +"%Y-%m-%d-%H-%M-%S")
formatted_date="$current_datetime"
scenario_name=$1
if [ -z "$scenario_name" ]; then
	echo "Error: No <scenario name> provided."
	echo "Usage: sudo ./record.sh <scenario name>"
	echo "Example: sudo ./record.sh P8888_R3_RT3_line1_1_4T4R"
	exit 1
fi
log_name="${formatted_date}_${scenario_name}.log"
pcapng_name="${formatted_date}_${scenario_name}"
echo "log name: $log_name"
echo "pcapng name: $pcapng_name"

length=${#pcapng_name}
if [ "$length" -gt 70 ]; then
	echo "Error: The pcapng name is longer than 70 characters."
	exit 1
fi

sudo ./build/$JCAS_RECORD_NAME -l 1,3,5,7,9,11,13 --log-level user1,debug --trace="mln.ether.mac.addr.fp" --trace-dir=. --trace-bufsz=1024M -- -p 7 -s -e $pcapng_name > $log_name 2>&1 &

