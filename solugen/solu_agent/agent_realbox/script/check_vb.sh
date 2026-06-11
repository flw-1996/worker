#!/bin/bash
USER="xe"
PASSWORD="xe123456"
LOG_DIR="logs"
RB_WORKSPACE="/ssd0/realbox/rep"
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

print_separator() {
    echo -e "${BLUE}==============================================================================================================================================${RESET}"
}

print_header() {
    echo -e "${BOLD}${YELLOW}$1${RESET}"
    print_separator
}

print_success() {
    echo -e "${GREEN}✓ $1${RESET}"
}

print_result() {
    printf "%-50s %b\n" "$1" "$2"
}

fusion_host=$(jq -r '.fusion_node.host' $CONFIG_FILE)
pp_server_dir=$(jq -r '.sensing_nodes[0].pp_server_dir' $CONFIG_FILE)
bb_sensing_dir=$(jq -r '.sensing_nodes[0].sensing_dir' $CONFIG_FILE)
bb_fusion_dir=$(jq -r '.fusion_node.fusion_dir' $CONFIG_FILE)
vb_dir=$(jq -r '.fusion_node.vb_dir' $CONFIG_FILE)

print_header "Check pp_server result"
while read -r node; do
    if echo "$node" | jq -e 'has("host")' &> /dev/null; then
        host=$(echo $node | jq -r '.host')
        (
        ethernet_missed=$(/usr/bin/expect << EOF
            # log_user 0
            spawn -noecho ssh $USER@$host "cd ${pp_server_dir} && ./show_missed.sh"
            expect {
                "yes/no" { send "yes\r"; exp_continue }
                "password:" { send "$PASSWORD\r"; exp_continue}
                eof
            }
            expect eof
            # set output $expect_out(buffer)
            # puts $output
EOF
        )
        ebcom_dropped=$(/usr/bin/expect << EOF
            # log_user 0
            spawn -noecho ssh $USER@$host "cd ${pp_server_dir} && ./show_ebcom_drop.sh"
            expect {
                "yes/no" { send "yes\r"; exp_continue }
                "password:" { send "$PASSWORD\r" }
                eof
            }
            expect eof
            # set output $expect_out(buffer)
            # puts $output
EOF
        )

        clean_ethernet_missed=$(echo "$ethernet_missed" | sed -r "s/\x1B\[([0-9]{1,2}(;[0-9]{1,2})?)?[mGK]//g")
        clean_ebcom_dropped=$(echo "$ebcom_dropped" | sed -r "s/\x1B\[([0-9]{1,2}(;[0-9]{1,2})?)?[mGK]//g")

        clean_ethernet_missed=$(echo "$clean_ethernet_missed" | grep -v "spawn" | grep -v "password")
        clean_ebcom_dropped=$(echo "$clean_ebcom_dropped" | grep -v "spawn" | grep -v "password")

        ebcom_head=$(echo "$clean_ebcom_dropped" | head -n 5)
        ebcom_tail=$(echo "$clean_ebcom_dropped" | tail -n 5)
        ebcom_summary="$ebcom_head\n...\n$ebcom_tail"

        echo -e "${BOLD}Node ${CYAN}$host${RESET}"
        echo -e "${BOLD}${GREEN}ethernet missed output:${RESET}"
        echo "$clean_ethernet_missed"
        print_separator
        echo -e "${BOLD}${GREEN}ebcom dropped output:${RESET}"
        echo -e "$ebcom_summary\n"
        )
    fi
done < <(jq -c '.sensing_nodes[]' $CONFIG_FILE)
wait


print_header "Check sensing result"
while read -r node; do
    if echo "$node" | jq -e 'has("host")' &> /dev/null; then
        host=$(echo $node | jq -r '.host')
        (
        results=$(/usr/bin/expect << EOF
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
        numbers=($(echo "$results" | tail -n 3 | sed -e 's/[^0-9]*//g'))
        snapshot_count=${numbers[0]}
        hanging_count=${numbers[1]}
        # missing_percent=${numbers[2]}
        missing_display=0

        echo -e "${BOLD}Node ${CYAN}$host${RESET}${BOLD} results:${RESET}"
        print_result "The number of the first allocInd package in each received snapshot:" "${GREEN}$snapshot_count${RESET}"
        print_result "The number of hanging resource or dropping packet:" "${RED}$hanging_count${RESET}"

        if [ "$snapshot_count" -ne 0 ]; then
            packet_loss_percent=$(echo "scale=2; $hanging_count * 100 / $snapshot_count" | bc)
            missing_display="${packet_loss_percent}% (${hanging_count}/${snapshot_count})"
        else
            missing_display="N/A (0 snapshot)"
        fi
        print_result "Missing percentage:" "${YELLOW}$missing_display${RESET}"
        echo ""
        )
    fi
done < <(jq -c '.sensing_nodes[]' $CONFIG_FILE)
wait

print_header "Check fusion result"
fusion_host=$(jq -r '.fusion_node.host' $CONFIG_FILE)
target=$(/usr/bin/expect << EOF
        log_user 0
        spawn ssh ${USER}@${fusion_host} "log_file=\\\$(ls -t ${bb_fusion_dir}/*.log 2>/dev/null | head -n 1); \[ -n \"\\\$log_file\" \] && grep -c \"Fusion received target report\" \"\\\$log_file\""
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
    print_success "Fusion received target report count: ${BOLD}${GREEN}$target${RESET}"
else
    echo -e "${RED}[ERROR] Failed to get log count from fusion_host: $fusion_host${RESET}"
    exit 1
fi
wait

print_header "\nCheck vb result"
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
    print_success "VB got traj count: ${BOLD}${GREEN}$count${RESET}"
else
    echo -e "${RED}[ERROR] Failed to get log count from fusion_host: $fusion_host${RESET}"
    exit 1
fi

print_header "\nCheck Realbox control log result"
control_host=$(jq -r '.control_node.host' $CONFIG_FILE)
rep_dir=$(jq -r '.control_node.rep_dir' $CONFIG_FILE)
control_log=$(/usr/bin/expect << EOF
        # log_user 0
        spawn -noecho ssh $USER@$control_host "cd ${rep_dir} && cat control.log | head -n 100"
        expect {
            "yes/no" { send "yes\r"; exp_continue }
            "password:" { send "$PASSWORD\r"; exp_continue}
            eof
        }
        expect eof
        # set output $expect_out(buffer)
        # puts $output
EOF
    )
clean_control_log=$(echo "$control_log" | grep -v "spawn" | grep -v "password")
echo "$clean_control_log"

print_header "\n Copy the pp_server and sensing logs from each server"
while read -r node; do
    if echo "$node" | jq -e 'has("host")' &> /dev/null; then
        host=$(echo $node | jq -r '.host')
        (
            sshpass -p "$PASSWORD" scp -o StrictHostKeyChecking=accept-new -r "${USER}@${host}:${pp_server_dir}/pp_server.log" "../${host}_pp_server.log"
            sshpass -p "$PASSWORD" scp -o StrictHostKeyChecking=accept-new -r "${USER}@${host}:${bb_sensing_dir}/sensing.log" "../${host}_sensing.log"
        )
    fi
done < <(jq -c '.sensing_nodes[]' $CONFIG_FILE)
wait

while read -r node; do
    if echo "$node" | jq -e 'has("host")' &> /dev/null; then
        host=$(echo $node | jq -r '.host')
        (
            sshpass -p "$PASSWORD" scp -o StrictHostKeyChecking=accept-new -r "${USER}@${host}:${RB_WORKSPACE}/start.log" "../${host}_start.log"
        )
    fi
done < <(jq -c '.realbox_nodes[]' $CONFIG_FILE)
wait
echo -e "\n${BOLD}${CYAN}📍 View trajectory at: https://solugen.cnbj.gic.ericsson.se/isac/vf/#/${RESET}"
# print_separator
