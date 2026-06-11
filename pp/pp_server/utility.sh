#!/bin/bash

stop_all_processes () {
    echo $0, Stoping $1
    PIDS=$(pgrep $1)
    # Iterate over the list of process IDs
    for PID_WILL_KILL in $PIDS; do
        echo "Found process with ID: $PID_WILL_KILL"
        # You can perform any action on the process using its ID here
        #	sudo kill -9 $PID_WILL_KILL
        #	echo "Killed $1"
        sudo kill -s SIGINT $PID_WILL_KILL
        echo "Closed $1 with SIGINT"
    done

    sleep 10

    PIDS=$(pgrep $1)
    # Iterate over the list of process IDs
    for PID_WILL_KILL in $PIDS; do
        echo "Close failed, will kill with force!!!"
        echo "Found process with ID: $PID_WILL_KILL"
        # You can perform any action on the process using its ID here
        sudo kill -9 $PID_WILL_KILL
        echo "Killed $1"
    done
}


stop_all_processes_with_int () {
    local APP_NAME=$1
    PIDS=$(pgrep $APP_NAME)
    while [ -n "$PIDS" ]; do
        echo "$PIDS"
        # Iterate over the list of process IDs
        for PID_WILL_KILL in $PIDS; do
            echo "Found process with ID: $PID_WILL_KILL"
            # You can perform any action on the process using its ID here
            #   sudo kill -9 $PID_WILL_KILL
            #   echo "Killed $APP_NAME"
            sudo kill -s SIGINT $PID_WILL_KILL
            echo "Closing $APP_NAME with SIGINT"
        done
        sleep 10
        PIDS=$(pgrep $APP_NAME)
    done
}

