import { useEffect, useState } from "react";
import { useActivate, useUnactivate } from 'react-activation';
/**
 * 自定义钩子用于获取选择器选项数据
 * 该钩子负责执行数据获取操作，并管理相关状态
 * 
 * @param {Function} fetchFunction - 用于获取数据的函数，该函数应返回一个Promise
 * @param {Array} initialData - 初始数据数组，默认为空数组
 * @returns {Object} 包含数据、加载状态和错误信息的对象
 */
const useFetchSelectorOptions = (fetchFunction, initialData = []) => {
    // 状态管理：数据、加载状态、错误信息
    const [data, setData] = useState(initialData);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    const query = () => {
        // 执行数据获取操作
        fetchFunction()
            .then((res) => {
                // 根据响应结果更新数据或设置错误信息
                if (res.success) {
                    setData(res.result);
                } else {
                    setError("fetch failed");
                }
            })
            .catch((err) => {
                // 捕获到错误时设置错误信息
                setError(err.message);
            })
            .finally(() => {
                // 无论成功或失败，均设置加载状态为false
                setLoading(false);
            });
    };

    // 当fetchFunction变化时，自动重新获取数据
    useEffect(() => {
        query();
    }, [fetchFunction]);

    // 路由激活时重新获取数据
    useActivate(() => {
        query();
    });

    // 返回当前数据、加载状态和错误信息
    return { data, loading, error, query };
};

export default useFetchSelectorOptions;


