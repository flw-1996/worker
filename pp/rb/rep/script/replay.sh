#!/bin/bash
USER="xx"
PASSWORD="xxxxxxxx"
LOG_DIR="logs"
WORKSPACE="/home/xe/rb/rep"
RB_WORKSPACE="/ssd0/realbox/rb/rep"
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
    set timeout 30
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


echo "=============== generate merge allocInd data =============="
cd "${SCRIPT_DIR}/control"
 ./allocParse.sh ${ABS_CONFIG_PATH}
cd "${SCRIPT_DIR}"


echo "============= Start control node [$control_host] ============="
# if check_remote_process $control_host "control" ; then
#     echo "[ERROR] control is already running on $control_host. Skipping this node."
#     exit 1
# fi
ssh_exec $control_host  "cd $WORKSPACE || { echo 'error path'; exit 1; }; \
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
ssh_exec $fusion_host "sudo pkill -f 'fusion' && sudo pkill -f 'vb_server' && sudo pkill -f 'vb_server_NoStub'"|| exit 1
sleep 1
ssh_exec $fusion_host "cd ${bb_fusion_dir} && ./start.sh"|| exit 1
check_remote_process $fusion_host "fusion" "cd ${bb_fusion_dir} && sudo ./start.sh"|| exit 1

ssh_exec $fusion_host "cd ${vb_dir} && nohup ./vb_server &"|| exit 1
check_remote_process $fusion_host "vb_server" "cd ${vb_dir} && nohup ./vb_server &"|| exit 1
)
wait
fi

echo "============= Start realbox nodes ============="
while read -r node; do
    host=$(echo $node | jq -r '.host')

    pcap_files=($(echo $node | jq -r '.pcap_files | join(" ")'))
    (
    ssh_exec $host "cd $RB_WORKSPACE && sudo ./stop.sh > /tmp/stop.log 2>&1"|| exit 1
    # ssh_exec $host "cd $RB_WORKSPACE && make clean && make"|| exit 1
    ssh_exec $host "cd $RB_WORKSPACE && nohup sudo ./start.sh ${pcap_files[0]} ${pcap_files[1]} ${pcap_files[2]} ${ABS_CONFIG_PATH} > start.log 2>&1"|| exit 1
    # sleep 5
    # check_remote_process $host "rep" "cd $RB_WORKSPACE && nohup sudo ./start.sh ${pcap_files[0]} ${pcap_files[1]} ${pcap_files[2]} ${ABS_CONFIG_PATH} > start.log 2>&1" || exit 1
    ) &
done < <(jq -c '.realbox_nodes[]' $CONFIG_FILE)
wait

echo "Cluster deployment is complete!"