#!/bin/bash
USER="xe"
PASSWORD="xe123456"
LOG_DIR="logs"
CONTROL_PATH="/home/xe/rb/rep"
RB_WORKSPACE="/ssd0/realbox/rep"
MAX_RETRIES=50

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CONFIG_FILE=$1
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: config file $CONFIG_FILE is not found!"
    exit 1
fi

ABS_CONFIG_PATH=$(readlink -f "$CONFIG_FILE")
# echo "ABS_CONFIG_PATH: $ABS_CONFIG_PATH"
control_host=$(jq -r '.control_node.host' $CONFIG_FILE)
control_cmd=$(jq -r '.control_node.command' $CONFIG_FILE)
fusion_host=$(jq -r '.fusion_node.host' $CONFIG_FILE)
CXP=$(jq -r '.fusion_node.isac_x86_up' $CONFIG_FILE)
pp_server_dir=$(jq -r '.sensing_nodes[0].pp_server_dir' $CONFIG_FILE)
bb_sensing_dir=$(jq -r '.sensing_nodes[0].sensing_dir' $CONFIG_FILE)
bb_fusion_dir=$(jq -r '.fusion_node.fusion_dir' $CONFIG_FILE)
vb_dir=$(jq -r '.fusion_node.vb_dir' $CONFIG_FILE)
oam_dir=$(jq -r '.fusion_node.oam_dir' $CONFIG_FILE)
sf_dir=$(jq -r '.fusion_node.sf_dir' $CONFIG_FILE)

echo "*****************************************************************************************************"
echo "         [ Current Scenario ]: $(basename "$ABS_CONFIG_PATH")"
echo "         [ CXP Version      ]: $(basename "${CXP%.zip}")"
echo "*****************************************************************************************************"
mkdir -p "${SCRIPT_DIR}/$LOG_DIR"

ssh_exec() {
    host=$1
    cmd=$2
    log_name=${3:-$host}
    log_file="${SCRIPT_DIR}/$LOG_DIR/${log_name}.log"

    /usr/bin/expect << EOF > $log_file 2>&1
    set timeout 5
    # log_user 0
    spawn ssh $USER@$host
    expect {
        "yes/no" { send "yes\r"; exp_continue }
        "password:" { send "$PASSWORD\r" }
    }

    expect "$USER@*" { send "$cmd\r" }
    expect {
        "password" { send "$PASSWORD\r"; exp_continue }
        eof
    }
    expect eof
EOF
}

check_remote_process() {
    local host=$1
    local pattern=$2
    local restart=$3
    local retries=0

    while [ $retries -lt $MAX_RETRIES ]; do
        process_count=$(/usr/bin/expect << EOF
        set timeout 5
        log_user 0
        spawn ssh $USER@$host "pgrep -xc '$pattern'"
        expect {
            "yes/no" { send "yes\r"; exp_continue }
            "password:" { send "$PASSWORD\r" }
            eof
        }
        expect -re {(\d+)} {
            puts \$expect_out(0,string)
            exit 0
        } default {
            exit 1
        }
        expect eof
EOF
        )
       # echo "process_count:  $process_count"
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

check_replay_completion() {
    local host=$control_host
    filename=$(echo "$control_cmd" | awk '{print $3}')
    local control_file_path="${CONTROL_PATH}/${filename}"
    local replay_log_path="${CONTROL_PATH}/control.log"

    # echo "control_file_path: {$control_file_path}"
    # echo "replay_log_path: {$replay_log_path}"
    # echo "host: {$host}"

    control_last_line=$(/usr/bin/expect << EOF
    set timeout 5
    # log_user 0
    spawn ssh $USER@$host "grep -v '^$' '$control_file_path' | tail -n 1"
    expect {
        "yes/no" { send "yes\r"; exp_continue }
        "password:" { send "$PASSWORD\r" }
        eof
    }
    expect eof
EOF
    )

    replay_last_line=$(/usr/bin/expect << EOF
    set timeout 5
    # log_user 0
    spawn ssh $USER@$host "grep -v '^$' $replay_log_path | tail -n 1"
    expect {
        "yes/no" { send "yes\r"; exp_continue }
        "password:" { send "$PASSWORD\r" }
        eof
    }
    expect eof
EOF
    )
    # echo "control_last_line: {$control_last_line}"
    # echo "replay_last_line: {$replay_last_line}"
    control_last_line=$(echo "$control_last_line" | grep -v 'spawn' | grep -v 'password' | tr -d '\r' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
    # echo "Control last line: '$control_last_line'"
    replay_last_line=$(echo "$replay_last_line" | grep -v 'spawn' | grep -v 'password' | tr -d '\r' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
    # echo "Replay last line: '$replay_last_line'"

    control_info=$(echo "$control_last_line" | grep -oE 'IP:[0-9.]+,[^,]+,[^,]+,[^,]+')
    replay_info=$(echo "$replay_last_line" | grep -oE 'Sent to [0-9.]+:[0-9]+: SFN: [0-9]+, DuTimeStamp: [0-9:. -]+')

    # echo "control_info: {$control_info}"
    # echo "replay_info: {$replay_info}"

    control_normalized=$(echo "$control_info" | sed -E 's/IP:([0-9.]+),Port:([0-9]+),SFN:([0-9]+),DuTimestamp:([0-9:. -]+)/\1:\2 SFN:\3 DuTimeStamp:\4/')
    replay_normalized=$(echo "$replay_info" | sed -E 's/Sent to ([0-9.]+):([0-9]+): SFN: ([0-9]+), DuTimeStamp: ([0-9:. -]+)/\1:\2 SFN:\3 DuTimeStamp:\4/')

    # echo "control_normalized: {$control_normalized}"
    # echo "replay_normalized: {$replay_normalized}"

    if [ "$control_normalized" = "$replay_normalized" ]; then
        return 0
    else
        return 1
    fi
}

# echo "==== remove [$fusion_host] vb log file ===="
# /usr/bin/expect << EOF
#         # log_user 0
#         spawn ssh ${USER}@${fusion_host} "log_file=\\\$(ls -t /var/log/jcas/*.log 2>/dev/null | head -n 1); \[ -n \"\\\$log_file\" \] && rm -rf \"\\\$log_file\""
#         expect {
#             "yes/no" { send "yes\r"; exp_continue }
#             "password:" { send "$PASSWORD\r" }
#             eof
#         }
#         expect eof
# EOF
echo "==== Start VB node [$fusion_host] ===="
(
    ssh_exec $fusion_host "sudo pkill -f 'vb_server' && sudo pkill -f 'vb_server_NoStub'"|| exit 1
    ssh_exec $fusion_host "cd ${vb_dir} &&nohup ./vb_server_NoStub &"|| exit 1
    check_remote_process $fusion_host "vb_server_NoStu" "cd ${vb_dir} &&nohup ./vb_server_NoStub &"|| exit 1
    # ssh_exec $fusion_host "cd ${vb_dir} && nohup ./vb_server &"|| exit 1
    # sleep 2
    # check_remote_process $fusion_host "vb_server" "cd ${vb_dir} && nohup ./vb_server &"|| exit 1
)

# echo "=============== generate merge allocInd data =============="
# cd "${SCRIPT_DIR}/control"
#  ./allocParse.sh ${ABS_CONFIG_PATH}
# cd "${SCRIPT_DIR}"

if true; then
echo "============= Start control node [$control_host] ============="
# if check_remote_process $control_host "control" ; then
#     echo "[ERROR] control is already running on $control_host. Skipping this node."
#     exit 1
# fi
ssh_exec $control_host  "cd $CONTROL_PATH || { echo 'error path'; exit 1; }; \
    sudo pkill -f 'control' && $control_cmd" "control_${control_host}" ||exit 1

if true; then
echo "============ Start sensing nodes ============================="
while read -r node; do
    if echo "$node" | jq -e 'has("host")' &> /dev/null; then
        host=$(echo $node | jq -r '.host')
        (
        echo "$host"

        # if check_remote_process $host "pp_server"; then
        #     echo "[ERROR] pp_server is already running on $host. Skipping this node."
        #     exit 1
        # fi

        # if check_remote_process $host "sensing"; then
        #     echo "[ERROR] sensing is already running on $host. Skipping this node."
        #     exit 1
        # fi

        ssh_exec $host "sudo pkill -f 'pp_server' && sudo pkill -f 'sensing'"
        ssh_exec $host "cd ${pp_server_dir} && sudo ./start.sh"
        # sleep 5
        check_remote_process $host "pp_server" "cd ${pp_server_dir} && sudo ./start.sh"|| exit 1

        echo "bb_sensing_dir: $bb_sensing_dir"
        ssh_exec $host "cd ${bb_sensing_dir} && sudo ./start.sh"
        # sleep 5
        check_remote_process $host "sensing" "cd ${bb_sensing_dir} && sudo ./start.sh"|| exit 1
        ) &
    fi
done < <(jq -c '.sensing_nodes[]' $CONFIG_FILE)
wait

echo "==== Start fusion node [$fusion_host] ===="
(
ssh_exec $fusion_host "sudo pkill -f 'fusion'"|| exit 1

ssh_exec $fusion_host "cd ${bb_fusion_dir} && ./start.sh"|| exit 1
check_remote_process $fusion_host "fusion" "cd ${bb_fusion_dir} && sudo ./start.sh"|| exit 1

# ssh_exec $fusion_host "cd ${vb_dir} && nohup ./vb_server_NoStub &"|| exit 1
# check_remote_process $fusion_host "vb_server_NoStu" "cd ${vb_dir} && nohup ./vb_server_NoStu &"|| exit 1

# ssh_exec $fusion_host "cd ${oam_dir} && nohup ./vb_server &"|| exit 1
# check_remote_process $fusion_host "vb_server" "cd ${vb_dir} && nohup ./vb_server &"|| exit 1

# ssh_exec $fusion_host "cd ${sf_dir} && ./stopstubs-afstub-only.sh && ./stop.sh"|| exit 1
# ssh_exec $fusion_host "cd ${sf_dir} && ./startstubs-afstub-only.sh && ./start.sh && curl --noproxy '*' http://localhost:5011/starttask"|| exit 1
# sleep 5
# ssh_exec $fusion_host "cd ${sf_dir} && curl --noproxy '*' http://localhost:5011/starttask"|| exit 1
)
# wait
fi
fi
echo "============= Start realbox nodes ============="
while read -r node; do
    host=$(echo $node | jq -r '.host')
    pcap_files=($(echo $node | jq -r '.pcap_files | join(" ")'))
    (
    ssh_exec $host "cd $RB_WORKSPACE && sudo ./stop.sh > /tmp/stop.log 2>&1"|| exit 1
    sleep 1
    # ssh_exec $host "cd $RB_WORKSPACE && make clean && make"|| exit 1
    echo "host: $host starts to replay ..."
    ssh_exec $host "cd $RB_WORKSPACE && nohup sudo ./start.sh ${pcap_files[0]} ${pcap_files[1]} ${pcap_files[2]} ${control_host}:5555 > start.log 2>&1"|| exit 1
    # sleep 5
    # check_remote_process $host "rep" "" || exit 1
    # check_remote_process $host "rep" "cd $RB_WORKSPACE && nohup sudo ./start.sh ${pcap_files[0]} ${pcap_files[1]} ${pcap_files[2]} ${control_host}:5555 > start.log 2>&1" || exit 1
    ) &
done < <(jq -c '.realbox_nodes[]' $CONFIG_FILE)
# wait

REPLAY_CHECK_INTERVAL=10

echo "============= Waiting for replay to complete ============="
# start_time=$(date +%s)
# timeout=$((start_time + REPLAY_CHECK_TIMEOUT))

while :; do
    # current_time=$(date +%s)
    # if [ $current_time -ge $timeout ]; then
    #     echo "Timeout waiting for replay to complete"
    #     exit 1
    # fi

    if check_replay_completion; then
        echo "Replay completed successfully!"
        break
    else
        echo "Replay is ongoing..."
        sleep $REPLAY_CHECK_INTERVAL
    fi
done
echo "Cluster deployment is complete!"
