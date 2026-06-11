/**
 * @description 存储本地数据（参数与 setItem 一致）
 * @param {*} key 本地存储指定的key
 * @param {*} data 本地存储的数据
 */
export const setStorage = (key, data) => {
    try {
        localStorage.setItem(key, data)
    } catch (error) {
        console.error(error)
    }
}

/**
 * @description 获取本地存储数据（参数与 getItem 一致）
 * @param {*} key 本地存储指定的key
 */
export const getStorage = (key) => {
    try {
        const value = localStorage.getItem(key)
        if (value) {
            return value
        }
    } catch (error) {
        console.error(error)
    }
}

/**
 * @description 删除本地存储数据（参数与 removeItem 一致）
 * @param {*} key 本地存储指定的key
 */
export const removeStorage = (key) => {
    try {
        localStorage.removeItem(key)
    } catch (error) {
        console.error(error)
    }
}

/**
 * @description 清除本地存储所有数据（保留 xterm 终端恢复数据）
 */
export const clearStorage = () => {
    try {
        const preserve = {};
        for (let i = 0; i < localStorage.length; i++) {
            const key = localStorage.key(i);
            if (key === 'xterm_restore_sessions' || key === 'ssh_connections' || key.startsWith('xterm_content_') || key === 'lumina_pages' || key === 'lumina_sid') {
                preserve[key] = localStorage.getItem(key);
            }
        }
        localStorage.clear();
        Object.entries(preserve).forEach(([k, v]) => localStorage.setItem(k, v));
    } catch (error) {
        console.error(error)
    }
}

