import axios from 'axios';

class AxiosRequest {
  // axios 实例
  instance;
  // 拦截器对象
  interceptorsObj;
  // 存放取消请求控制器Map
  abortControllerMap;

  constructor(config) {
    this.instance = axios.create(config);
    // 初始化存放取消请求控制器Map
    this.abortControllerMap = new Map();
    this.interceptorsObj = config.interceptors;
    // 拦截器执行顺序 接口请求 -> 实例请求 -> 全局请求 -> 实例响应 -> 全局响应 -> 接口响应
    this.instance.interceptors.request.use(
      (res) => {
        const controller = new AbortController();
        let url = res.method || '';
        res.signal = controller.signal;

        if (res.url) url += `^${res.url}`;

        // 如果存在参数
        if (res.params) {
          for (const key in res.params) {
            url += `&${key}=${res.params[key]}`;
          }
        }

        // 如果存在post数据
        if (res.data && res.data?.[0] === '{' && res.data?.[res.data?.length - 1] === '}') {
          const obj = JSON.parse(res.data);
          for (const key in obj) {
            url += `#${key}=${obj[key]}`;
          }
        }

        // // 如果存在则删除该请求
        // if (this.abortControllerMap.get(url)) {
        //   console.warn('cancel repeated request:', url);
        //   this.cancelRequest(url);
        // } else {
        this.abortControllerMap.set(url, controller);
        // }

        return res;
      },
      (err) => err,
    );

    // 使用实例拦截器
    this.instance.interceptors.request.use(
      this.interceptorsObj?.requestInterceptors,
      this.interceptorsObj?.requestInterceptorsCatch,
    );
    this.instance.interceptors.response.use(
      this.interceptorsObj?.responseInterceptors,
      this.interceptorsObj?.responseInterceptorsCatch,
    );
    // 全局响应拦截器保证最后执行
    this.instance.interceptors.response.use(
      // 因为我们接口的数据都在res.data下，所以我们直接返回res.data
      (res) => {
        // 这里对导出不需要以下拦截条件
        if (res.config.responseType === 'blob') {
          return res;
        }
        const url = res.config.url || '';
        this.abortControllerMap.delete(url);
        return res.data;
      },
      (err) => err,
    );
  }
  /**
   * 取消全部请求
   */
  cancelAllRequest() {
    for (const [, controller] of this.abortControllerMap) {
      controller.abort();
    }
    this.abortControllerMap.clear();
  }
  /**
   * 取消指定的请求
   * @param url - 待取消的请求URL
   */
  cancelRequest(url) {
    const urlList = Array.isArray(url) ? url : [url];
    for (const _url of urlList) {
      this.abortControllerMap.get(_url)?.abort();
      this.abortControllerMap.delete(_url);
    }
  }
  /**
 * 发送请求并返回文本内容
 * @param {string} url - 请求链接
 * @param {Object} data - 请求参数
 * @param {Object} config - 额外配置
 * @returns {Promise<string>} 返回文本内容
 */
  getText(url, data, config = {}) {
    return this.instance({
      method: 'post',
      url,
      data,
      responseType: 'text',
      ...config
    });
  }
  /**
   * get请求  
   * @param url - 链接
   * @param params - 参数
   */
  get(url, params, config = {}) {
    return this.instance({
      method: 'get',
      url,
      params,
      ...config
    });
  }
  /**
   * post请求
   * @param url - 链接
   * @param data - 参数
   */
  post(url, data, config = {}) {
    return this.instance({
      method: 'post',
      url,
      data,
      ...config
    });
  }
  /**
  * post 表单请求
  * @param url - 链接
  * @param data - 参数
  */
  postForm(url, data, isFullPath = true) {
    const transformRequest = [(data) => {
      return Object.entries(data)
        .map(([key, value]) => `${encodeURIComponent(key)}=${encodeURIComponent(value)}`)
        .join('&');
    }];

    return this.instance({
      method: 'post',
      url: isFullPath ? url : this.instance.defaults.baseURL + url,
      data,
      transformRequest,
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    });
  }
  /**
   * put请求
   * @param url - 链接
   * @param data - 参数
   */
  put(url, data, config = {}) {
    return this.instance({
      method: 'put',
      url,
      data,
      ...config
    });
  }
  /**
   * delete请求
   * @param url - 链接
   * @param params - 参数
   */
  delete(url, params, config = {}) {
    return this.instance({
      method: 'delete',
      url,
      params,
      ...config
    });
  }

  /**
   * 下载文件
   * @param url - 文件链接
   * @param data - 请求参数
   */
  downloadFile(url, data) {
    try {
      this.instance({
        method: 'post',
        url,
        data,
        headers: {
          'Content-Type': 'application/json',
        },
        responseType: 'blob',
      }).then(response => {

        // console.log(response);

        // 创建一个 Blob 对象，它表示不可变的原始数据块
        const link_href = window.URL.createObjectURL(new Blob([response.data]));

        // 创建一个 a 标签并模拟点击来下载文件
        const link = document.createElement('a');
        link.href = link_href;

        // 尝试从响应头中获取文件名，否则使用默认文件名
        const contentDisposition = response.headers['content-disposition'];
        const filename = contentDisposition ? decodeURI(contentDisposition.split(';')[1].split('filename=')[1]) : 'download';

        link.setAttribute('download', filename);
        document.body.appendChild(link);
        link.click();

        // 清理
        window.URL.revokeObjectURL(link_href);
        document.body.removeChild(link);
      })

    } catch (error) {
      console.error('download failed:', error);
      throw error;
    }
  }

  /**
 * 下载文件（使用 GET 请求）
 * @param url - 文件链接
 * @param params - 请求参数（查询字符串）
 */
  downloadFileWithGet(url, params) {
    try {
      this.instance({
        method: 'get',
        url,
        params, // 添加 params 参数
        headers: {
          'Content-Type': 'application/json',
        },
        responseType: 'blob',
      }).then(response => {

        // 创建一个 Blob 对象，它表示不可变的原始数据块
        const link_href = window.URL.createObjectURL(new Blob([response.data]));

        // 创建一个 a 标签并模拟点击来下载文件
        const link = document.createElement('a');
        link.href = link_href;

        // 尝试从响应头中获取文件名，否则使用默认文件名
        const contentDisposition = response.headers['content-disposition'];
        const filename = contentDisposition ? decodeURI(contentDisposition.split(';')[1].split('filename=')[1]) : 'download';

        link.setAttribute('download', filename);
        document.body.appendChild(link);
        link.click();

        // 清理
        window.URL.revokeObjectURL(link_href);
        document.body.removeChild(link);
      })
    } catch (error) {
      console.error('download failed:', error);
      throw error;
    }
  }

}

export default AxiosRequest;