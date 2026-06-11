export default {
  //  axios 基础url地址
  baseOauthURL: process.env.NODE_ENV === 'development' ? 'http://localhost:9000' : window.location.origin,
  baseMonitorURL: window.location.origin,
  baseMitigationURL: process.env.NODE_ENV === 'development' ? 'http://localhost:9001' : window.location.origin,
  // 操作正常返回的code
  successCode: [200, 0],
  // 超时时间
  requestTimeout: 180 * 1000,
  // 请求content_type类型,根据后端配置定义
  contentType: 'application/json;charset=UTF-8',
  // 登录失效code
  invalidCode: -1,
  tokenKey: 'accessToken',
};
