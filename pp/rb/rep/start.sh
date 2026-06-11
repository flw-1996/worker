#!/bin/bash
# CORE_PATTERN=/proc/sys/kernel/core_pattern
# echo "core" > $CORE_PATTERN
# ulimit -c unlimited
INPUT_PCAPNG1=$1
INPUT_PCAPNG2=$2
INPUT_PCAPNG3=$3
IP_PORT=$4

cmd="./build/rep -l 1,3,5,7,9,11,13 -n 4  -- -p 7 -f $INPUT_PCAPNG1,$INPUT_PCAPNG2,$INPUT_PCAPNG3"
if [-n "$IP_PORT" ]; then
    cmd="$cmd -i $IP_PORT"
fi

eval $cmd
# ./build/rep -l 1,3,5,7,9,11,13 -n 4  -- -p 7 -f $INPUT_PCAPNG1
#./build/distributor_app -l 0-7,20-27 -n 4  -- -f /ssd0/realbox_data/field/binzhou/241111/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port0.pcapng -p 7
# ASAN_OPTIONS=detect_leaks=1 ./build/distributor_app -l 0-7,20-27 -n 4  -- -f /ssd0/realbox_data/field/binzhou/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC/2024-11-15-14-55-30_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC_port0.pcapng -p 7
# ./build/distributor_app -l 0-7,20-27 -n 4  -- -f /ssd0/realbox_data/field/binzhou/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC/2024-11-15-14-55-30_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC_port0.pcapng -p 7
# sudo pkill -9 distributor_app
# ASAN_OPTIONS=quarantine_size=1 ./build/distributor_app -l 0-7,20-27 -n 4  -- -p 7 -f $INPUT_PCAPNG
