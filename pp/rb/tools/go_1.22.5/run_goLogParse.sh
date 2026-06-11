#!/bin/bash

INPUT_PCAPNG=$1
OUTPUT_PCAPNG=$2
EBCOM=$3

go build -o ./goLogParse goLogParse.go
sudo ./goLogParse $INPUT_PCAPNG  $OUTPUT_PCAPNG $EBCOM
