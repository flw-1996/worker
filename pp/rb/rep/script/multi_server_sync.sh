#!/bin/bash

src_user="xx"
src_password="xxxxxxxx"
dest_user="xx"
dest_password="xxxxxxxx"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
BLUE='\033[0;34m'
NC='\033[0m'

log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

log_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

print_separator() {
    echo -e "${CYAN}\n======================================== $1 ========================================${NC}"
}

print_subseparator() {
    echo -e "${CYAN}\n──────────────────────────────────────── $1 ────────────────────────────────────────${NC}"
}

CONFIG_FILE=$1
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: config file $CONFIG_FILE is not found!"
    exit 1
fi
# servers=("10.163.233.30" "10.163.233.44" "10.163.233.54")
# sensing_servers=("10.163.233.28" "10.163.233.46" "10.163.233.56")
# fusion_server="10.163.233.31"
# cxp_server="10.163.233.31"
# src_server="10.163.201.146"
cxp_server=$(jq -r '.cxp_server.host' $CONFIG_FILE)
cxp_version=$(jq -r '.cxp_server.version' $CONFIG_FILE)
readarray -t servers < <(jq -r '.realbox_server[].host' $CONFIG_FILE)
readarray -t sensing_servers < <(jq -r '.sensing_server[].host' $CONFIG_FILE)
fusion_server=$(jq -r '.fusion_server.host' $CONFIG_FILE)
src_server=$(jq -r '.realbox_data_server.host' $CONFIG_FILE)
echo "server: ${servers[@]}"
echo "sensing_servers: ${sensing_servers[@]}"
echo "fusion_server: ${fusion_server}"
echo "cxp_server: ${cxp_server} version: $cxp_version"

CXP_FILE=$cxp_version
CXP_VERSION=${cxp_version##*-}
CXP_VERSION=${CXP_VERSION%.zip}

CXP_SRC_DIR="/ssd0/ISAC_x86_UP_Daily/$CXP_FILE"
CXP_TARGET_DIR="/home/xe/ISAC_x86_UP"
UNZIP_CXP_FILE=$(basename "$cxp_version" .zip)
CXP_ZIP_PATH=$(printf "%q" "$CXP_TARGET_DIR/$CXP_FILE")
CXP_UNZIP_PATH=$(printf "%q" "$CXP_TARGET_DIR/$UNZIP_CXP_FILE")
log_info "CXP_FILE: $CXP_FILE UNZIP_CXP_FILE:$UNZIP_CXP_FILE CXP_ZIP_PATH:$CXP_ZIP_PATH CXP_UNZIP_PATH: $CXP_UNZIP_PATH"

if [ $# -ne 1 ]; then
    log_error "Usage: $0 config/server_config/three_pairs_server_config.json"
    exit 1
fi

src_path=$(jq -r '.realbox_data_server.file_path' $CONFIG_FILE)
target_dir=$(jq -r '.realbox_path.config_path' $CONFIG_FILE)
dest_base=$(jq -r '.realbox_path.data_path' $CONFIG_FILE)
clean_src_path=$(echo "$src_path" | sed 's#//\+#/#g')
if [[ ! "$clean_src_path" =~ /realbox_data/ ]]; then
    log_error "Error: must contain realbox_data dir"
    exit 1
fi
relative_path="${clean_src_path#*/realbox_data/}"
parent_dir=$(dirname "$relative_path")
IFS='/' read -ra path_levels <<< "$parent_dir"
unpack_dir=""
base_name=$(basename "$clean_src_path" .7z)

unpack_and_get_dir() {
    for server in "${servers[@]}"; do
        print_separator "PROCESSING: unpack and get realbox data from $src_server to $server"
        current_path="$dest_base"
        for level in "${path_levels[@]}"; do
            current_path="$current_path/$level"
            log_info "check current_path: $current_path"
            # sshpass -p "$dest_password" ssh "${dest_user}@${server}" \
            #     "[ -d '$current_path' ] || mkdir -p '$current_path'"
        done

        if sshpass -p "$dest_password" ssh "${dest_user}@${server}"  "[ ! -e $current_path/$(basename $clean_src_path) ]"; then
            log_info "Copying files from $src_server to $server..."
            # sshpass -p "$src_password" ssh "${src_user}@${src_server}" \
            #     "sshpass -p '$dest_password' scp -o StrictHostKeyChecking=accept-new -r '$clean_src_path' '${dest_user}@${server}:$current_path/'"
            log_success "$current_path/$(basename $clean_src_path) does not exist and scp completed!!!"

            if sshpass -p "$dest_password" ssh "${dest_user}@${server}"  "[ ! -e $current_path/$base_name ]"; then
                if [[ "$clean_src_path" == *.7z ]]; then
                    log_info "Extracting .7z files on $server..."
                    # sshpass -p "$dest_password" ssh "${dest_user}@${server}" \
                    #     "cd '$current_path' && 7z x -y '$(basename $clean_src_path)'"
                fi
            else
                log_warn "$current_path/$basename already exist, continue......"
            fi
        else
            log_warn "$current_path/$(basename $clean_src_path) already exist, continue......"
        fi

        unpack_dir="$current_path/$base_name"
        log_info "Completed processing for $server unpack_dir: $unpack_dir"
    done
}

copy_unzip_CXP() {
    for server in "${sensing_servers[@]}"; do
        print_separator "PROCESSING: scp && unzip CXP to sensing server $server"
        sshpass -p "$dest_password" ssh "${src_user}@${server}" "mkdir -p '$CXP_TARGET_DIR'"

        log_info "Copying $CXP_ZIP_PATH from $cxp_server to $server..."
        # sshpass -p "$src_password" ssh "${src_user}@${server}"  "[ ! -e $CXP_ZIP_PATH ]"
        # echo "test command: $?"
        if sshpass -p "$src_password" ssh "${src_user}@${server}"  "[ ! -e $CXP_ZIP_PATH ]"; then
            exit_code=$?
            case $exit_code in
                0) log_info "$CXP_ZIP_PATH does not exist.";;
                1) log_info "$CXP_ZIP_PATH exists, but it should not be here.";;
                *) log_error "Error, exit_code: $exit_code";;
            esac
            sshpass -p "$src_password" ssh "${src_user}@${cxp_server}" \
                "sshpass -p '$dest_password' scp -o StrictHostKeyChecking=accept-new -r '$CXP_SRC_DIR' '${src_user}@${server}:$CXP_TARGET_DIR/'"
            log_success "$CXP_TARGET_DIR/$CXP_FILE does not exist and scp completed!!!"
            # sshpass -p "$dest_password" ssh "${dest_user}@${server}" "ls -l $CXP_TARGET_DIR"
        else
            log_warn "$CXP_TARGET_DIR/$CXP_FILE already exist, continue......"
            # sshpass -p "$dest_password" ssh "${USER}@${server}" "ls -l $CXP_TARGET_DIR"
        fi

        if sshpass -p "$src_password" ssh "${src_user}@${server}"  "[ ! -e $CXP_TARGET_DIR/$UNZIP_CXP_FILE ]"; then
            if [[ "$CXP_SRC_DIR" == *.zip ]]; then
                log_info "Extracting .zip files on $server..."
                sshpass -p "$dest_password" ssh "${src_user}@${server}" \
                        "cd '$CXP_TARGET_DIR' && unzip -q '$CXP_TARGET_DIR/$CXP_FILE' && \
                        cd '$CXP_TARGET_DIR/$UNZIP_CXP_FILE' && \
                        find . -type f -name '*.tar' -exec tar -xf {} \; -delete"
                log_success "$CXP_TARGET_DIR/$CXP_FILE does not exists and decompression completed!!!"
            fi
        else
            log_warn "$CXP_TARGET_DIR/$UNZIP_CXP_FILE already exist, continue......"
        fi
    done
}

get_subdirs() {
    local unpack_dir="$1"
    find "$unpack_dir" -maxdepth 1 -type d -name "${base_name}_*" ! -path "$unpack_dir" -printf "%f\n" | sort | while read -r dir; do
        echo "$unpack_dir/$dir"
    done
}

generate_rb_config() {
    local base_name="$1"
    local subdirs=("${@:2}")
    pp_server=""
    bbsensing=""
    bbfusion=""
    vb=""

    declare -A server_dirs
    server_count=${#servers[@]}
    echo -e "\n*************************** server_count: $server_count  {subdirs size}: ${!subdirs[@]} **********************************\n"
    for ((i=0; i < $server_count; i++)); do
        server="${servers[$i]}"
        print_separator "PROCESSING SERVER Merge configFiles in $server"
        sensing_server="${sensing_servers[$i]}"
        config_files="${subdirs[$i]}/configFiles"
        # echo "config_files: $config_files"
        print_subseparator "STEP 1/2 - SYNCING CONFIG FILES"

        pp_server=$(sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" \
                    "find '$CXP_UNZIP_PATH' -maxdepth 3 -type d -path '$CXP_UNZIP_PATH/ftcx_pp-*/pp_server/release' -print 2>/dev/null")
        bbfusion=$(sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" \
                    "find '$CXP_UNZIP_PATH' -maxdepth 2 -type d -path '$CXP_UNZIP_PATH/ftcx_bbfusion-*/release' -print 2>/dev/null")
        vb=$(sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" \
                    "find '$CXP_UNZIP_PATH' -maxdepth 2 -type d -path '$CXP_UNZIP_PATH/ftcx_vb-*/release' -print 2>/dev/null")
        bbsensing=$(sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" \
                    "find '$CXP_UNZIP_PATH' -maxdepth 2 -type d -path '$CXP_UNZIP_PATH/ftcx_bbsensing-*/release' -print 2>/dev/null")
        # sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" \
        #     "rm -rf '$bbsensing/config_files_field'"
        # sshpass -p "$dest_password" ssh "${dest_user}@${server}" \
        #     "sshpass -p '$dest_password' rsync -a --delete '$config_files/' '${dest_user}@${sensing_server}:$bbsensing/config_files_field'"
        # log_success "scp $server:$config_files to  $sensing_server:$bbsensing/config_files_field"

        # print_subseparator "STEP 2/2 - CONFIG MERGING"
        # if sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" "[ -e $bbsensing ]"; then
        #     sshpass -p "$dest_password" scp -o StrictHostKeyChecking=accept-new -r "compare.py" "${dest_user}@${sensing_server}:$bbsensing/"
        #     # if sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" "[ ! -e $bbsensing/compare.py ]"; then
        #     #     log_info "compare.py does not exist and scp completed!!!"
        #     # fi
        #     sshpass -p "$dest_password" ssh "${dest_user}@${sensing_server}" "python3 $bbsensing/compare.py '$bbsensing/configFiles/' '$bbsensing/config_files_field/' '$fusion_server' '$sensing_server'"
        #     log_success "Successfully merged the $config_files in $sensing_server !!! pp_server:$pp_server"
        # else
        #     log_error "$bbsensing/config_files_field/ is not exist in $sensing_server, skip..."
        # fi
    done

    realbox_nodes=$(
        for ((i=0; i < $server_count; i++)); do
            ip="${servers[$i]}"
            dir_path="${subdirs[$i]}"

            pcap_files=$(find "$dir_path" -type f -name "*.pcapng" | sort)
            pcap_json=$(echo "$pcap_files" | jq -R . | jq -s .)

            jq -n \
                --arg host "$ip" \
                --argjson pcap_files "$pcap_json" \
                '{host: $host, pcap_files: $pcap_files}'
        done | jq -s .
    )

    sensing_nodes=$(
        {
            jq -n \
                    --arg pp_server_dir "$pp_server" \
                    --arg sensing_dir "$bbsensing" \
                    '{pp_server_dir: $pp_server_dir, sensing_dir: $sensing_dir}'
            for ((i=0; i < $server_count; i++)); do
                ip="${sensing_servers[$i]}"
                jq -n \
                    --arg host "$ip" \
                    '{host: $host}'
            done
         } | jq -s .
    )
    jq -n \
        --arg BB_FUSION "$bbfusion" \
        --arg FUSION_SERVER "$fusion_server" \
        --arg VB "$vb" \
        --arg CXP_FILE "$CXP_FILE" \
        --arg control_ip "10.163.233.56" \
        --argjson realbox_nodes "$realbox_nodes" \
        --argjson sensing_nodes "$sensing_nodes" \
        '
        {
            "control_node": {
                "host": $control_ip,
                "port": 5555,
                "command": "nohup ./build/control \($control_ip)_control.txt"
            },
            "realbox_nodes": $realbox_nodes,
            "sensing_nodes": $sensing_nodes,
            "fusion_node": {
                "host": $FUSION_SERVER,
                "isac_x86_up": $CXP_FILE,
                "fusion_dir": $BB_FUSION,
                "vb_dir": $VB
            }
        }' > "${target_dir}/${base_name}_${CXP_VERSION}.json"
}

main() {
    copy_unzip_CXP
    unpack_and_get_dir "$clean_src_path"

    subdirs=()
    while IFS= read -r dir; do
        subdirs+=("$dir")
        log_info "subdirs: $dir"
    done < <(get_subdirs "$unpack_dir")

    generate_rb_config "$base_name" "${subdirs[@]}"
}

main
log_success "All operations completed!"