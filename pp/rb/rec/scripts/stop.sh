#!/bin/bash

#set -x
source ./common.sh

if [ "$1" == "record" ]; then
	echo "Stopping record..."
	stop_all_processes_with_int $JCAS_RECORD_NAME
elif [ "$1" == "replay" ]; then
	echo "Stopping replay..."
	stop_all_processes_with_int $JCAS_REPLAY_NAME
	stop_all_processes_with_int tcpreplay
elif [ "$1" == "dump" ]; then
	echo "Stopping dump..."
	stop_all_processes_with_int tcpdump
	stop_all_processes_with_int jcasdump
elif [ "$1" == "f" ]; then
	echo "Stopping record and replay..."
	stop_all_processes $JCAS_RECORD_NAME
	stop_all_processes $JCAS_REPLAY_NAME
	stop_all_processes tcpreplay
else
	echo "Stopping record and replay..."
	stop_all_processes_with_int $JCAS_RECORD_NAME
	stop_all_processes_with_int $JCAS_REPLAY_NAME
	stop_all_processes_with_int jcasreplay
	stop_all_processes_with_int tcpreplay
	stop_all_processes replay
fi
#grep -e "DISTRAPP" realbox_rec.log

#set +x
