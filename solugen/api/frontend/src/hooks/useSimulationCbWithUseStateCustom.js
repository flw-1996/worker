import React, { useState, useRef, useEffect } from 'react'
// 使用自定义hook结合useState，模拟class组件的setState的第二个参数-回调函数
export const useSimulationCbWithUseStateCustom = (initState) => {
    const [num, setNum] = useState(initState)
    const cbRef = useRef(null)

    const setState = (state, cbFc) => {
        setNum(state)
        cbRef.current = cbFc
    }

    useEffect(() => {
        typeof cbRef.current === 'function' && cbRef.current(num)
        cbRef.current = null
    }, [num])

    return [num, setState]
}