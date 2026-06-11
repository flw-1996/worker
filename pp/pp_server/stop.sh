#!/bin/bash

# Get the directory of the current script
CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

source $CURRENT_DIR/common.sh
source $CURRENT_DIR/utility.sh
stop_all_processes_with_int $APP_NAME
