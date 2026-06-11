import json
import sys

def checkType(in1, in2, type, flag):
    if (flag == True):
        return (isinstance(in1, type)) and (isinstance(in2, type))
    else:
        return (not isinstance(in1, type)) and (not isinstance(in2, type))
def updateList(list1, list2):
    len1 = len(list1)
    len2 = len(list2)
    print("[CONFIG] bbsensing len1: ",len1, " field len2: ",len2)
    if (len1 < len2):
        list1.extend(list2[len1:len2])
        len1 = len2
    for i in range(min(len1, len2)):
        if checkType(list1[i], list2[i], dict, True):
            updateDict(list1[i], list2[i])
        elif checkType(list1[i], list2[i], list, True):
            updateList(list1[i], list2[i])
def updateDict(dict1, dict2):
    for key in dict1:
        if key in dict2:
            # print("key: ",key)
            if checkType(dict1[key], dict2[key], dict, True):
                updateDict(dict1[key], dict2[key])
            elif checkType(dict1[key], dict2[key], list, True):
                updateList(dict1[key], dict2[key])
            elif checkType(dict1[key], dict2[key], dict, False) and \
                checkType(dict1[key], dict2[key], list, False):
                dict1[key] = dict2[key]

def updateConfigJson(bbConfigFileDir, baseDir, fusion_server, sensing_server):
    with open(baseDir + 'aasInfo.json') as sensingCfgFile:
        sensingCfg = json.load(sensingCfgFile)

    with open(bbConfigFileDir + 'aasInfo.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)

    updateDict(bbSensingCfg, sensingCfg)

    with open(bbConfigFileDir + 'aasInfo.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)
    # sensingCfg['configType'] = 0
    # aasInfoJson = json.dumps(sensingCfg, indent = 4)

    # localCellParam
    with open(bbConfigFileDir + 'localCellParam.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)
    with open(baseDir + 'localCellParam.json') as sensingCfgFile:
        sensingCfg = json.load(sensingCfgFile)
    updateDict(bbSensingCfg, sensingCfg)
    # bbSensingCfg['configType'] = 1
    with open(bbConfigFileDir + 'localCellParam.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)

    #connectionConfig
    with open(bbConfigFileDir + 'connectionConfig.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)
        bbSensingCfg['fusionServer']['ip'] = fusion_server
        bbSensingCfg['sensingClient']['ip'] = sensing_server
    with open(bbConfigFileDir + 'connectionConfig.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)
    print("INFO","%s",bbSensingCfg)

    with open(bbConfigFileDir + 'losInfo.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)
    with open(baseDir + 'losInfo.json') as sensingCfgFile:
        sensingCfg = json.load(sensingCfgFile)
    updateDict(bbSensingCfg, sensingCfg)
    with open(bbConfigFileDir + 'losInfo.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)

    with open(bbConfigFileDir + 'globalParam.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)
    with open(baseDir + 'globalParam.json') as sensingCfgFile:
        sensingCfg = json.load(sensingCfgFile)
    updateDict(bbSensingCfg, sensingCfg)
    with open(bbConfigFileDir + 'globalParam.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)

    # with open(bbConfigFileDir + 'nlosInfo.json') as sensingCfgFile:
    #     bbSensingCfg = json.load(sensingCfgFile)
    # with open(baseDir + 'nlosInfo.json') as sensingCfgFile:
    #     sensingCfg = json.load(sensingCfgFile)
    # updateDict(bbSensingCfg, sensingCfg)
    # bbSensingCfg['configType'] = 3
    # nlosInfoJson = json.dumps(bbSensingCfg, indent = 4)

    with open(bbConfigFileDir + 'sceneParam.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)
    with open(baseDir + 'sceneParam.json') as sensingCfgFile:
        sensingCfg = json.load(sensingCfgFile)
    updateDict(bbSensingCfg, sensingCfg)
    with open(bbConfigFileDir + 'sceneParam.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)
    # bbSensingCfg['configType'] = 4
    # sceneParamJson = json.dumps(bbSensingCfg, indent = 4)

    # Compare the parameters in sensingParam.json
    with open(bbConfigFileDir + 'sensingParam.json') as sensingCfgFile:
        bbSensingCfg = json.load(sensingCfgFile)
    with open(baseDir + 'sensingParam.json') as sensingCfgFile:
        sensingCfg = json.load(sensingCfgFile)
    updateDict(bbSensingCfg, sensingCfg)
    # bbSensingCfg['configType'] = 5
    with open(bbConfigFileDir + 'sensingParam.json', 'w') as f:
        json.dump(bbSensingCfg, f, indent = 4)
    # sensingParamJson = json.dumps(bbSensingCfg, indent = 4)

    # print("INFO","%s",sensingParamJson)

def main():
    if len(sys.argv) != 5:
        print("Usage: python3 compare.py <bbConfig_file> <base_file> <fusion_server> <sensing_server>")
        sys.exit(1)

    bbConfig_file, base_file, fusion_server, sensing_server = sys.argv[1:5]
    updateConfigJson(bbConfig_file, base_file, fusion_server, sensing_server)

if __name__ == "__main__":
    main()

