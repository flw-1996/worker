#!/bin/bash
APP=pp_client
PIDS=$(pgrep $APP)

# Iterate over the list of process IDs
for PID_WILL_KILL in $PIDS; do
    echo "Found process with ID: $PID_WILL_KILL"
    # You can perform any action on the process using its ID here
	sudo kill -9 $PID_WILL_KILL
	echo "Killed $APP"
#	sudo kill -s SIGINT $PID_WILL_KILL
#	echo "Closed $APP with SIGINT"
done

#if [ $PID_WILL_KILL -ne 0 ] ; then
#	sudo kill -9 $PID_WILL_KILL
#	echo "Killed $APP"
##	sudo kill -s SIGINT $PID_WILL_KILL
##	echo "Closed $APP with SIGINT"
#else
#	echo "$APP does not exist!"
#fi
