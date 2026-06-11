#!/bin/bash
#nohup ./r4900.start.sh &
nohup ./r4900.start.12vlan_16cores.sh &
sleep 1
nohup ./start_ppmonitor.sh&
sleep 1
#nohup ./r740.start.sh &
