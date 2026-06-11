# 1. Realbox data, CXP software version, and the merge deployment of sensing configuration
## run
./multi_server_sync.sh [server_config_file]
## example:
./multi_server_sync.sh config/server_config/three_pairs_server_config.json

## How to add server configuration files for different scenarios
### i. cxp cersion
modify version value, such as "CXP2010407_1-R1B37.zip"
"cxp_server": {
        "host": "10.163.233.31",
        "version": "CXP2010407_1-R1B37.zip"
    },

### ii. realbox_server && sensing_server
such: "10.163.233.30" and "10.163.233.28" form a pair

####################################################################################################

# 2. Replay realbox data 
./replay.sh [config_file]
## example:
./replay.sh ./config/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_25_03_28_config.json

## check bb sensing and vb log
./check_vb.sh ./config/zjgP14024_realbox_16_C32_10ms_250m_luoxuan_25_03_28_config.json

## stop
./stop.sh
