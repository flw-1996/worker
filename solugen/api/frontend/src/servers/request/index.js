import { getStorage, clearStorage } from "@/utils/storage";
import { TOKEN } from "@/utils/config";
import axios from "axios";
import AxiosRequest from "./request";
import { CreateNotification } from "@/components";
import { useDispatch } from "react-redux";
import { clearInfo } from "@/stores/user";
import Cookies from "js-cookie";

const CancelToken = axios.CancelToken;

// 生成环境所用的接口
const prefixUrl = import.meta.env.VITE_BASE_URL;
const baseURL = process.env.NODE_ENV !== "development" ? prefixUrl : "/api";
// console.log(baseURL);
/**
 * 异常处理
 * @param error - 错误信息
 * @param content - 自定义内容
 */
const handleError = (error, content) => {
  // console.error(content || error || "Server Error")
  const notification = CreateNotification({
    title: "Error",
    description: content || error || "Server Error",
    icon: "icon-fault",
    stripeColor: "red",
    timeout: 5000, // 5 seconds
  });
};
const handleNotiError = (error, content) => {
  const notification = CreateNotification({
    title: "Error",
    description: content || error || "Server Error",
    icon: "icon-fault",
    stripeColor: "red",
    timeout: 5000, // 5 seconds
  });
};
// 辅助函数
const addTokenToRequest = (config) => {
  const token = Cookies.get(TOKEN);
  // const userInfoStr = getStorage("userInfo");
  // const source = CancelToken.source();
  // config.cancelToken = source.token;
  // if (token || config.url.indexOf("/solu/auth/login") > -1) {
  //   // 校验登录态
  //   if (config.headers) {
  //     config.headers[TOKEN] = token;
  //   }
  // } else {
  //   console.error("token invaild")
  //   source.cancel("‌Login timeout‌");
  // }
  config.headers[TOKEN] = token;
  return config;
};

const handleRequestError = (error) => {
  // console.log(error)
  handleError("request timeout");
  return Promise.reject(error);
};

const handleResponse = (response) => {
  // 这里对导出不需要以下拦截条件
  if (
    response.config.responseType === "blob" ||
    response.config.responseType === "text"
  ) {
    return response;
  }

  const { data, request } = response;
  
  // 后端返回401，表示token无效或过期
  if (data?.code === 401) {
    handleUnauthorized();
    return Promise.reject(
      new Error("Token expired or unauthorized")
    );
  }

  if (isLoginTimeout(request)) {
    handleLoginTimeout();
    return Promise.reject(new Error("login timeout"));
  }
  
  if (data?.code !== 200) {
    return Promise.reject(new Error(data?.message));
  }

  return response;
};

const handleResponseError = (error) => {
  if (axios.isCancel(error)) {
    return Promise.reject(error);
  }
  handleError("network error");
  return Promise.reject(error);
};

const handleUnauthorized = () => {
  const dispatch = useDispatch();
  handleError("Insufficient permissions. Please log in again.");
  dispatch(clearInfo());
  redirectTo("/");
};

const handleLoginTimeout = () => {
  const dispatch = useDispatch();
  handleError("login timeout");
  dispatch(clearInfo());
  redirectTo("/login");
};

const isLoginTimeout = (request) => {
  return request?.responseURL?.includes("/web/needLogin");
};

const redirectTo = (path) => {
  setTimeout(() => {
    window.location.href = path;
  }, 1000);
};

/**
 * 取消请求
 * @param url - 链接
 */
export const cancelRequest = (url) => {
  return request.cancelRequest(url);
};

/** 取消全部请求 */
export const cancelAllRequest = () => {
  return request.cancelAllRequest();
};

// 请求配置
export const request = createRequest(baseURL);
/**
 * 创建请求
 * @param {string} url - 基础URL
 * @returns {AxiosRequest} 配置好的AxiosRequest实例
 */
function createRequest(url) {
  return new AxiosRequest({
    baseURL: url,
    timeout: 30 * 60 * 1000, // 30分钟
    interceptors: {
      requestInterceptors: addTokenToRequest,
      requestInterceptorsCatch: handleRequestError,
      responseInterceptors: handleResponse,
      responseInterceptorsCatch: handleResponseError,
    },
  });
}
