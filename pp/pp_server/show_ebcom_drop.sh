#!/bin/bash
CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
source $CURRENT_DIR/common.sh
grep -e "ebcom_drop_num_total" $APP_NAME.log

