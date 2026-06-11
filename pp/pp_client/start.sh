#!/bin/bash
CURRENT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
echo $CURRENT_DIR
APP=pp_client
echo "$APP run as secondary"
sudo $CURRENT_DIR/build/$APP  -l 14,16 -n 4 --proc-type=secondary > $APP.log 2>&1
#sudo ./build/$APP  -l 14,16 -n 4 --proc-type=secondary
