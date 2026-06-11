import { Notification } from "@eds/vanilla";

//解析脚本字符串
export  function parseScriptStr(scriptStr) {
  const regex =
    /^(\w+)\s+((?:[^,]+=[^,\s]+)(?:,[^,]+=[^,\s]+)*)\s*(?:([^,\s]+)(?:\s+([^,\s]+))?)?$/;

  const match = scriptStr.match(regex);
  let scriptObj = {};
  if (match) {
    const [fullMatch, command, keyValuePairs, param, paramVal] = match;
    scriptObj.command = command;
    let moPairs = [];
    keyValuePairs.split(",").forEach((keyPair) => {
      const key = keyPair.split("=")[0];
      const value = keyPair.split("=")[1];
      // 正则表达式匹配大括号内的内容
      const bracketContentPattern = /\{([^}]+)\}/;
      const bracketContentMatch = bracketContentPattern.exec(value);
      if (bracketContentMatch) {
        // 正则表达式匹配大括号外的内容
        const outerContentPattern = /^(.*?)\{[^}]*\}(.*?)$/;
        const outerContentMatch = outerContentPattern.exec(value);
        const beforeBracket = outerContentMatch ? outerContentMatch[1] : null;
        const afterBracket = outerContentMatch ? outerContentMatch[2] : null;
        moPairs.push({
          isConcat: true,
          key,
          value: bracketContentMatch[1],
          beforeBracket: beforeBracket,
          afterBracket: afterBracket,
        });
      } else {
        moPairs.push({
          isConcat: false,
          key,
          value,
          beforeBracket: "",
          afterBracket: "",
        });
      }
    });
    scriptObj.moPairs = moPairs;
    scriptObj.param = {
      key: param,
      value: paramVal,
    };
  }
  return scriptObj;
}

//通知
export  const  notification = {
    success:(title,description)=>{
        new Notification({
            title,
            description,
            icon: 'icon-success',
            stripeColor: 'green',
            timeout: 4000,
        }).init();
    },
    error:(title,description)=>{
        new Notification({
            title,
            description,
            icon: 'icon-failed',
            stripeColor: 'red',
            timeout: 4000,
        }).init();
    },
    info:(title,description)=>{
        new Notification({
            title,
            description,
            icon: 'icon-warning-circle',
            stripeColor: 'blue',
            timeout: 4000,
        }).init();
    },
    warning:(title,description)=>{
        new Notification({
            title,
            description,
            icon: 'icon-warning-circle',
            stripeColor: 'orange',
            timeout: 4000,
        }).init();
    }
}

//分组函数
export const groupBy = (array, key) => {
  return array.reduce((result, item) => {
    const groupKey = item[key];
    if (!result[groupKey]) {
      result[groupKey] = [];
    }
    result[groupKey].push(item);
    return result;
  }, {});
};

//多选逻辑
export const processMutiplySelect = (select, allselect, newdata)=> {
  var len = select.length,
      glen = allselect.length,
      seleAll = 0,
      arr = [];
  for (var i = 0; i < len; i++) { 
      if ( select[i] == 'allSelect' && len < glen) {
          seleAll = 1;
          break;
      } else {
          seleAll = 0;
      }
  }

  //全不选
  if ( seleAll == 0 && len == glen ) {
      newdata = [];
  }

  //全选
  if ( seleAll == 1 ) {
    newdata = [];
    for (var j = 0; j < glen; j++) {
      if (allselect[j]['value'] != "allSelect") {
        newdata.push(allselect[j]['value']);
      }
      
    }
  }

  if ( seleAll == 1 && len == glen-1 ) {
      for (var i = 0; i < newdata.length; i++) {
          if( newdata[i] != 'allSelect' ) {
              arr.push(newdata[i]);
          }
      }
      newdata = arr;
  }
  return newdata;
}
