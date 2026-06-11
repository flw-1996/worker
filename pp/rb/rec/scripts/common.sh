#!/bin/bash

JCAS_RECORD_NAME=realbox_rec
JCAS_REPLAY_NAME=jcasreplay
port0_path=./
port1_path=/dev/shm/
port2_path=/home/realbox_data/

sudo mkdir -p $port2_path
sudo chmod -R 777 $port2_path

stop_all_processes_with_int () {
    local APP_NAME=$1
    PIDS=$(pgrep $APP_NAME)
    while [ -n "$PIDS" ]; do
        echo "$PIDS"
        # Iterate over the list of process IDs
        for PID_WILL_KILL in $PIDS; do
            echo "Found process with ID: $PID_WILL_KILL"
            # You can perform any action on the process using its ID here
            #	sudo kill -9 $PID_WILL_KILL
            #	echo "Killed $APP_NAME"
            sudo kill -s SIGINT $PID_WILL_KILL
            echo "Closing $APP_NAME with SIGINT"
        done
        sleep 10
        PIDS=$(pgrep $APP_NAME)
    done
}

stop_all_processes () {
    local APP_NAME=$1
    PIDS=$(pgrep $APP_NAME)
    # Iterate over the list of process IDs
    for PID_WILL_KILL in $PIDS; do
        echo "Found process with ID: $PID_WILL_KILL"
        # You can perform any action on the process using its ID here
        #	sudo kill -9 $PID_WILL_KILL
        #	echo "Killed $APP_NAME"
        sudo kill -s SIGINT $PID_WILL_KILL
        echo "Closed $APP_NAME with SIGINT"
    done

    sleep 20

    PIDS=$(pgrep $APP_NAME)
    # Iterate over the list of process IDs
    for PID_WILL_KILL in $PIDS; do
        echo "Close failed, will kill with force!!!"
        echo "Found process with ID: $PID_WILL_KILL"
        # You can perform any action on the process using its ID here
        sudo kill -9 $PID_WILL_KILL
        echo "Killed $APP_NAME"
    done
}
