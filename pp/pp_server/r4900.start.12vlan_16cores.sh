#!/bin/bash
export ASAN_OPTIONS="abort_on_error=1:disable_coredump=0"
CORE_PATTERN=/proc/sys/kernel/core_pattern
echo "core" > $CORE_PATTERN
ulimit -c unlimited

CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
source $CURRENT_DIR/common.sh
source $CURRENT_DIR/utility.sh
echo "$APP_NAME run as primary"
#$CURRENT_DIR/build/$APP_NAME -l 0-7,20-27 --log-level user1:debug  --trace="mln.mbuf.vlan" --base-virtaddr=0x7e1000000000 --trace-dir=. --trace-bufsz=64M -- -p 7 > $APP_NAME.log 2>&1
#new assemble method: -n
$CURRENT_DIR/build/$APP_NAME -l 0-7,20-27 --log-level user1:debug  --trace="mln.mbuf.vlan" --base-virtaddr=0x7e1000000000 --trace-dir=. --trace-bufsz=64M -- -p 7 -n > $APP_NAME.log 2>&1
