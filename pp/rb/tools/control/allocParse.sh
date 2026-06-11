#!/bin/bash
CONTROL_IP=$1
IP1=$2
IP2=$3
IP3=$4

INPUT_PCAPNG1='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_JY/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_JY_port0.pcapng'
INPUT_PCAPNG2='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_JY/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_JY_port1.pcapng'
INPUT_PCAPNG3='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_JY/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_JY_port2.pcapng'
INPUT_PCAPNG4='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_HT/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_HT_port0.pcapng'
INPUT_PCAPNG5='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_HT/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_HT_port1.pcapng'
INPUT_PCAPNG6='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_HT/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_HT_port2.pcapng'
INPUT_PCAPNG7='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_WSA/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_WSA_port0.pcapng'
INPUT_PCAPNG8='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_WSA/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_WSA_port1.pcapng'
INPUT_PCAPNG9='/ssd0/realbox_data/field/zhangjiagang/25_03_28/zjgP14024_realbox_16_C32_10ms_250m_luoxuan/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_WSA/03-26_zjgP14024_realbox_16_C32_10ms_250m_luoxuan_WSA_port2.pcapng'

go build -o ./allocParse allocIndParse.go
# sudo ./allocParse $INPUT_PCAPNG  $OUTPUT_PCAPNG $EBCOM
sudo ./allocParse ${INPUT_PCAPNG1} output_pcapng ebc0 ${IP1}_port0.txt &
sudo ./allocParse ${INPUT_PCAPNG2} output_pcapng ebc0 ${IP1}_port1.txt &
sudo ./allocParse ${INPUT_PCAPNG3} output_pcapng ebc0 ${IP1}_port2.txt &

# python3 ./merge.py ${CONTROL_IP}_control.txt ${IP1_port}0.txt ${IP1_port}1.txt ${IP1_port}2.txt

sudo ./allocParse ${INPUT_PCAPNG4} output_pcapng ebc0 ${IP2}_port0.txt &
sudo ./allocParse ${INPUT_PCAPNG5} output_pcapng ebc0 ${IP2}_port1.txt &
sudo ./allocParse ${INPUT_PCAPNG6} output_pcapng ebc0 ${IP2}_port2.txt &

sudo ./allocParse ${INPUT_PCAPNG7} output_pcapng ebc0 ${IP3}_port0.txt &
sudo ./allocParse ${INPUT_PCAPNG8} output_pcapng ebc0 ${IP3}_port1.txt &
sudo ./allocParse ${INPUT_PCAPNG9} output_pcapng ebc0 ${IP3}_port2.txt &
wait

python3 ./merge.py ${CONTROL_IP}_control.txt ${IP1}_port0.txt ${IP1}_port1.txt ${IP1}_port2.txt \
                                             ${IP2}_port0.txt ${IP2}_port1.txt ${IP2}_port2.txt \
                                             ${IP3}_port0.txt ${IP3}_port1.txt ${IP3}_port2.txt
