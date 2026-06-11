#!/bin/bash

# INPUT_PCAPNG1=/ssd0/realbox_data/raco/3ports_1572scenarios/mln_pcapng_0_TB94aX.pcapng
# INPUT_PCAPNG2=/ssd0/realbox_data/raco/3ports_1572scenarios/mln_pcapng_1_HR2fLd.pcapng
# INPUT_PCAPNG3=/ssd0/realbox_data/raco/3ports_1572scenarios/mln_pcapng_2_GF8Lf9.pcapng
INPUT_PCAPNG1=$1
INPUT_PCAPNG2=$2
INPUT_PCAPNG3=$3
OUTPUT_PCAPNG=$4

go build -o ./goMergePcap goMergePcap.go
sudo ./goMergePcap $INPUT_PCAPNG1 $INPUT_PCAPNG2 $INPUT_PCAPNG3 $OUTPUT_PCAPNG 