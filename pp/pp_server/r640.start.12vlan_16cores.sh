#!/bin/bash
CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
source $CURRENT_DIR/common.sh
source $CURRENT_DIR/utility.sh
echo "$APP_NAME run as primary"
nohup sudo $CURRENT_DIR/build/$APP_NAME -l 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 -- -p 1 > $APP_NAME.log 2>&1 &
#nohup sudo $CURRENT_DIR/build/$APP_NAME -l 0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30 --log-level user1,debug -- -p 1 > $APP_NAME.log 2>&1 &
#sudo $CURRENT_DIR/build/$APP_NAME -l 0,2,4,6,8,10,12,14,16,18,20,22,24,26,28,30 --log-level user1,debug -- -p 1
