#!/bin/bash
CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
source $CURRENT_DIR/common.sh
source $CURRENT_DIR/utility.sh
echo "$APP_NAME run as primary"
#sudo $CURRENT_DIR/build/$APP_NAME -l 0,2,4,6,8,10,12 --trace=.* --trace-dir=. --trace-bufsz=200M -- -p 1
#sudo $CURRENT_DIR/build/$APP_NAME -l 0,2,4,6,8,10,12 --log-level user1,debug --trace=mln --trace-dir=. --trace-bufsz=200M -- -p 1 > $APP_NAME.log 2>&1
sudo $CURRENT_DIR/build/$APP_NAME -l 0,2,4,6,8,10,12 --log-level user1,debug -- -p 1 > $APP_NAME.log 2>&1
#sudo ./build/$APP_NAME -l 0,2,4,6,8,10,12 --log-level user1,debug --trace=mln --trace-dir=. --trace-bufsz=200M -- -p 1
