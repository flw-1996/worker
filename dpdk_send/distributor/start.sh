#!/bin/bash
#CORE_PATTERN=/proc/sys/kernel/core_pattern
#echo "core" > $CORE_PATTERN
#ulimit -c unlimited
INPUT_PCAPNG=$1

#./build/distributor_app -l 0-7,20-27 -n 4  -- -f /ssd0/realbox_data/field/binzhou/241111/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port0.pcapng -p 7
# ASAN_OPTIONS=detect_leaks=1 ./build/distributor_app -l 0-7,20-27 -n 4  -- -f /ssd0/realbox_data/field/binzhou/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC/2024-11-15-14-55-30_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC_port0.pcapng -p 7
# ./build/distributor_app -l 0-7,20-27 -n 4  -- -f /ssd0/realbox_data/field/binzhou/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m/case1_1_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC/2024-11-15-14-55-30_bz_R1A183_cfg1_R1A28_cluster456_jizi_h_200m_JZBSC_port0.pcapng -p 7
# sudo pkill -9 distributor_app
# ./build/distributor_app --log-level=pmd.*,8 -l 0-7,20-27 -n 4  -- -p 7 -f $INPUT_PCAPNG
./build/distributor_app -l 0-7,20-27 -n 4  -- -p 7 -f $INPUT_PCAPNG