import { useEffect, useRef } from 'react';
import { useActivate, useUnactivate } from 'react-activation';

const useInterval = (callback, delay) => {
    const savedCallback = useRef();
    const intervalId = useRef(null);

    // 更新最新的回调函数
    useEffect(() => {
        savedCallback.current = callback;
    }, [callback]);

    // 设置和清除定时任务
    const startInterval = () => {
        if (delay !== null) {
            intervalId.current = setInterval(() => {
                savedCallback.current();
            }, delay);
        }
    };

    const stopInterval = () => {
        if (intervalId.current) {
            clearInterval(intervalId.current);
            intervalId.current = null;
        }
    };


    useActivate(() => {
        console.log("useActivate")
        startInterval();
    });

    // 使用 useUnactivate 来处理组件失去激活状态的情况
    useUnactivate(() => {
        console.log("useUnactivate")
        stopInterval();
    });

    useEffect(() => {
        startInterval();

        return () => {
            stopInterval();
        };
    }, [delay]);


};

export default useInterval;
