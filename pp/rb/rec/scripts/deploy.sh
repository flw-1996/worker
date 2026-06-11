#!/bin/bash

module add sshpass
USER="xe"
PASSWORD="xe123456"
LOG_DIR="logs"
rm -rf $LOG_DIR
mkdir -p $LOG_DIR
MAX_RETRIES=50
RETRY_INTERVAL=10
TARGET_DIR="~/record"

DEFAULT_VERSION="v24.11.08"
DEFAULT_CFG="./record.cfg"

if [ -z "$1" ]; then
	CONFIG_FILE=$DEFAULT_CFG
else
	CONFIG_FILE=$1
fi

if [ -z "$2" ]; then
    RELEASE_TAR="xe@10.163.233.46:/ssd0/realbox_data/zjungon/$DEFAULT_VERSION/"
else
    RELEASE_TAR="xe@10.163.233.46:/ssd0/realbox_data/zjungon/$2/"
fi

echo "Cfg file: $CONFIG_FILE"
echo "Record release: $RELEASE_TAR"

ssh_exec() {
    host=$1
    cmd=$2
    log_name=${3:-$host}
    log_file="$LOG_DIR/${log_name}.log"

    /usr/bin/expect << EOF >> $log_file 2>&1
    set timeout 30
    # log_user 0
    spawn ssh $USER@$host
    expect {
        "yes/no" { send "yes\r"; exp_continue }
        "password:" { send "$PASSWORD\r" }
    }

    expect "$USER@*" { send "$cmd\r" }
    expect {
        "$USER@*" { send "exit 1\r" }
        "password" { send "$PASSWORD\r"; exp_continue }
        eof
    }

    expect eof
    catch wait result
    set exit_status [lindex $result 3]
    exit $exit_status
EOF
}

check_remote_process() {
    local host=$1
    local pattern=$2
    local restart=$3
    local retries=0

    while [ $retries -lt $MAX_RETRIES ]; do
        process_count=$(/usr/bin/expect << EOF
        # set timeout 15
        log_user 0
        spawn ssh $USER@$host "pgrep -fc '$pattern'"
        expect {
            "yes/no" { send "yes\r"; exp_continue }
            "password:" { send "$PASSWORD\r" }
            eof
        }
        expect -re {(\d+)} {
            puts \$expect_out(1,string)
            exit 0
        } default {
            exit 1
        }
        expect eof
EOF
        )
        if [ "$process_count" -ge 1 ]; then
            echo "[OK] node $host process $pattern has been started."
            return 0
        fi
        echo "[RESTART] node $host process $pattern is not ready."
        ssh_exec $host "$restart"
        ((retries++))
    done
    echo "[ERROR] node $host startup $pattern failed."
    exit 1
}

echo "============= Start record nodes ============="
while read -r node; do
    host=$(echo $node | jq -r '.host')
    echo $host
    echo "Create $TARGET_DIR on server $host"
    ssh_exec $host "sudo rm -rf $TARGET_DIR && mkdir -p $TARGET_DIR"

    echo "Clean up...."
    ssh_exec $host "sudo pkill -f 'pp_server' && sudo pkill -f 'sensing' && sudo pkill -f 'realbox_rec'"

    echo "Download target to local"
    sshpass -p "xe123456" scp -r $RELEASE_TAR ./

    echo "Upload target to server $host"
    sshpass -p "xe123456" scp -r $(basename $RELEASE_TAR) $USER@$host:$TARGET_DIR

    tmp_dir=$(basename $RELEASE_TAR)
    rm -rf ./$tmp_dir

    echo "Stop record on server $host."
    ssh_exec $host "cd $TARGET_DIR/$tmp_dir && sudo ./stop.sh"

    echo "Starting record."
    ssh_exec $host "cd $TARGET_DIR/$tmp_dir && sudo ./record.sh record"

    check_remote_process $host "realbox_rec"

done < <(jq -c '.record_nodes[]' $CONFIG_FILE)
wait

echo "Cluster deployment is complete!"