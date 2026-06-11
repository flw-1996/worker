#!/bin/bash
USER="xe"
PASSWORD="xe123456"
LOG_DIR="logs"
RB_WORKSPACE="~/zfuxliw/dpdk_send/rb/rep"
CONFIG_FILE=$1
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: config file $CONFIG_FILE is not found!"
    exit 1
fi

RED="\e[31m"
GREEN="\e[32m"
YELLOW="\e[33m"
BLUE="\e[34m"
BOLD="\e[1m"
UNDERLINE="\e[4m"
CYAN="\e[1;4;36m"
RESET="\e[0m"

ssh_exec() {
    host=$1
    cmd=$2
    log_name=${3:-$host}
    log_file="$LOG_DIR/${log_name}.log"

    /usr/bin/expect << EOF >> $log_file 2>&1

    set timeout 30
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

fusion_host=$(jq -r '.fusion_node.host' $CONFIG_FILE)
pp_server_dir=$(jq -r '.sensing_nodes[0].pp_server_dir' $CONFIG_FILE)
bb_sensing_dir=$(jq -r '.sensing_nodes[0].sensing_dir' $CONFIG_FILE)
bb_fusion_dir=$(jq -r '.fusion_node.fusion_dir' $CONFIG_FILE)
vb_dir=$(jq -r '.fusion_node.vb_dir' $CONFIG_FILE)

echo "============= Check sensing result ============="
while read -r node; do
    if echo "$node" | jq -e 'has("host")' &> /dev/null; then
        host=$(echo $node | jq -r '.host')
        (
        echo "$host"
        process_count=$(/usr/bin/expect << EOF
            # log_user 0
            spawn ssh $USER@$host "cd ${pp_server_dir} && ./check_snapshot.sh ${bb_sensing_dir}/sensing.log"
            expect {
                "yes/no" { send "yes\r"; exp_continue }
                "password:" { send "$PASSWORD\r" }
                eof
            }
            expect eof
EOF
        )
        echo "[OK] 节点 $host result $process_count"
        )
    fi
done < <(jq -c '.sensing_nodes[]' $CONFIG_FILE)
wait

echo "============= Check fusion result ============="
fusion_host=$(jq -r '.fusion_node.host' $CONFIG_FILE)
target=$(/usr/bin/expect << EOF
        log_user 0
        spawn ssh ${USER}@${fusion_host} "log_file=\\\$(ls -t ~/ISAC_x86_UP/CXP2010407_1-R1B63/ftcx_bbfusion-CXC2014826_1-R1B63/release/*.log 2>/dev/null | head -n 1); \[ -n \"\\\$log_file\" \] && grep -c \"Fusion received target report\" \"\\\$log_file\""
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

if [ -n "$target" ]; then
    echo -e "[OK] The number of ${BOLD}${GREEN}'Fusion received target report'${RESET} entries in the latest log in fusion_host: $fusion_host is: ${BOLD}${GREEN}$target${RESET}"
else
    echo "[ERROR] The number of logs that cannot be obtained from fusion_host: $fusion_host is unknown."
    exit 1
fi
wait

echo "============= Check vb result ============="
fusion_host=$(jq -r '.fusion_node.host' $CONFIG_FILE)
count=$(/usr/bin/expect << EOF
        log_user 0
        spawn ssh ${USER}@${fusion_host} "log_file=\\\$(ls -t /var/log/jcas/*.log 2>/dev/null | head -n 1); \[ -n \"\\\$log_file\" \] && grep -c \"got traj\" \"\\\$log_file\""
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

if [ -n "$count" ]; then
    echo -e "[OK] The number of ${BOLD}${GREEN}'got traj'${RESET} entries in the latest log in ${BOLD}${BLUE}fusion_host: $fusion_host${RESET} is: ${BOLD}${GREEN}$count${RESET}"
else
    echo "[ERROR] The number of logs that cannot be obtained from fusion_host: $fusion_host is unknown."
    exit 1
fi
# echo -e "==                                                 ==="
# echo -e "===                                               ===="
# echo -e "====                                             ====="
# echo -e "=====                                           ======"
# echo -e "======                                         ======="
# echo -e "=======                                       ========"
# echo -e "========                                     ========="
# echo -e "=========                                   =========="
# echo -e "==========                                 ==========="
# echo -e "===========                               ============"
echo -e "=============        ${CYAN}check over!${RESET}         ============="