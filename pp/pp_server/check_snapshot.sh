#!/bin/bash

if [ $# -ne 1 ]; then
  echo "usage: $0 <bbsensing log>"
  echo "Example: ./check_snapshot.sh ../../bb/bbSensing.log"
  exit 1
fi

sensing_log=$1
ag "Receiving first allocInd for one snapshot" $sensing_log | wc -l
ag "Hanging resource or dropping packet detected" $sensing_log | wc -l
ag "missingPercent" $sensing_log | wc -l
