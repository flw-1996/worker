/**
 * 检测是否有按钮权限
 * @param value - 检测值
 * @param permTypes - 按钮权限
 */
export const checkPermType = (value, permTypes) => {
    if (!permTypes || permTypes.length === 0) return false;
    return permTypes.includes(value);
};