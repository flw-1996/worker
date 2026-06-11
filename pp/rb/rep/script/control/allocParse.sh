#!/bin/bash
USER="xe"
PASSWORD="xe123456"

CONFIG_FILE=$1
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: config file $CONFIG_FILE is not found!"
    exit 1
fi

CONTROL_IP=$(jq -r '.control_node.host' $CONFIG_FILE)
CONTROL_COMMAND=$(jq -r '.control_node.command' "$CONFIG_FILE")
CONTROL_FILE=$(echo "$CONTROL_COMMAND" | awk '{print $NF}') 

go build -o ./allocParse allocIndParse.go

ssh_exec() {
    host=$1
    cmd=$2

    /usr/bin/expect << EOF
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

all_port_files=()
#parse pcapng
while IFS= read -r node; do
    host=$(echo $node | jq -r '.host')
    readarray -t pcap_files < <(echo "$node" | jq -r '.pcap_files[]')
    if [ ${#pcap_files[@]} -ne 3 ]; then
        echo "Error: Node $host has ${#pcap_files[@]} pcap files, expected 3."
        exit 1
    fi
    (
        sudo ./allocParse ${pcap_files[0]} output_pcapng ebc0 ${host}_port0.txt &
        sudo ./allocParse ${pcap_files[1]} output_pcapng ebc0 ${host}_port1.txt &
        sudo ./allocParse ${pcap_files[2]} output_pcapng ebc0 ${host}_port2.txt &
        wait
    ) &
    all_port_files+=("${host}_port0.txt" "${host}_port1.txt" "${host}_port2.txt")
done < <(jq -c '.realbox_nodes[]' $CONFIG_FILE)
wait

python3 ./merge.py "$CONTROL_FILE" "${all_port_files[@]}"
wait
stty echo sane

REMOTE_REPO_PATH="/home/xe/rb/rep"
if sshpass -p "$PASSWORD" ssh "${USER}@${CONTROL_IP}"  "[ ! -d $REMOTE_REPO_PATH ]"; then
    echo "Copying ${CONTROL_FILE} to ${CONTROL_IP}..."
    echo "$REMOTE_REPO_PATH is not exist on ${CONTROL_IP}, make && scp $CONTROL_FILE"
else
    echo "$REMOTE_REPO_PATH is exist, continue..."
fi
sshpass -p "$PASSWORD" scp -o StrictHostKeyChecking=accept-new -r "$CONTROL_FILE" "${USER}@${CONTROL_IP}:$REMOTE_REPO_PATH/"

