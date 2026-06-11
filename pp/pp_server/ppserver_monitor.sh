#!/bin/bash

# Configuration

PROCESS_NAME="pp_server"

LOG_FILE="pp_monitor.log"

JSON_FILE="/tmp/pp_heartbeat.json"

SLEEP_INTERVAL=10

# Initialize logging

setup_logging() {

  exec > >(tee -a "$LOG_FILE") 2>&1

  echo "$(date '+%Y-%m-%d %H:%M:%S') - INFO - Starting $PROCESS_NAME monitor"

}

# Check process status

get_process_status() {

  if pgrep -x "$PROCESS_NAME" >/dev/null; then

      echo 3  # IN_SERVICE

  else

      echo 4  # OUT_OF_SERVICE

  fi

}

# Write status to log

write_to_log() {

  local status=$1

  local status_text=$([ "$status" -eq 3 ] && echo "running" || echo "not running")

  local message="$(date '+%Y-%m-%d %H:%M:%S') - $PROCESS_NAME is $status_text"

  echo "$message" >> "$LOG_FILE"

  echo "$message"

}

# Initialize JSON file

initialize_json_file() {

  if [ ! -f "$JSON_FILE" ]; then

      cat > "$JSON_FILE" <<EOF

{

  "moduleType": 4,

  "ServiceState": 4,

  "currentSubStatus": null,

  "information": "Initial status: pp_server is not running"

}

EOF

      echo "$(date '+%Y-%m-%d %H:%M:%S') - Created new JSON file at $JSON_FILE"

  fi

}

# Update JSON file

update_json_file() {

  local status=$1

  local status_text=$([ "$status" -eq 3 ] && echo "running" || echo "not running")

  local temp_file="${JSON_FILE}.tmp"

  cat > "$temp_file" <<EOF

{

  "moduleType": 4,

  "serviceState": $status,

  "currentSubStatus": null,

  "information": "pp_server is $status_text",

  "lastUpdated": "$(date '+%Y-%m-%d %H:%M:%S')"

}

EOF

  mv -f "$temp_file" "$JSON_FILE"

  touch "$JSON_FILE"  # Update timestamp

}

# Main monitoring loop

main() {

  setup_logging

  initialize_json_file

  local previous_status=4

  update_json_file "$previous_status"

  while true; do

      local current_status=$(get_process_status)

      write_to_log "$current_status"

      update_json_file "$current_status"

      previous_status="$current_status"

      sleep "$SLEEP_INTERVAL"

  done

}

# Clean exit handler

cleanup() {

  echo "$(date '+%Y-%m-%d %H:%M:%S') - Monitoring stopped by user"

  exit 0

}

trap cleanup INT TERM

main

