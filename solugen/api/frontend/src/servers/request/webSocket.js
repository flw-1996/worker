/**
 * 封装一个WebSocket请求
 * @param {string} url 请求地址
 * @param {object} data 请求参数
 * @param {function} callbacks 回调函数
 * @returns {WebSocket} WebSocket实例
 */
function createWebSocket(url, data, callbacks = {}) {
    const { success, complete, message, error } = callbacks;
    const socket = new WebSocket(url);

    socket.onopen = function () {
        // 连接成功时调用成功回调
        if (success) {
            success();
        }
        // 发送请求数据
        socket.send(JSON.stringify(data));
    };

    socket.onmessage = function (event) {
        // 接收到消息时调用消息回调
        if (message) {
            message(event.data);
        }
    };

    socket.onerror = function (err) {
        // 发生错误时调用错误回调
        if (error) {
            error(err);
        }
    };

    socket.onclose = function () {
        // 连接关闭时调用完成回调
        if (complete) {
            complete();
        }
    };

     // 提供发送消息功能
     function sendMessage(data) {
        if (socket.readyState === WebSocket.OPEN) {
            socket.send(JSON.stringify(data));
        } else {
            console.error('WebSocket未连接，无法发送消息');
        }
    }

    // 提供销毁功能
    function closeWebSocket() {
        if (socket.readyState === WebSocket.OPEN) {
            socket.close();
        }
    }

    return { socket, sendMessage, closeWebSocket }; // 返回WebSocket实例和销毁函数
}

// // 示例用法 - 只接收消息
// const wsInstance = createWebSocket(
//     'ws://example.com/socket', // WebSocket服务器地址
//     { type: 'greeting', content: 'Hello, WebSocket!' }, // 发送的数据
//     {
//         message: (msg) => console.log('收到消息:', msg) // 只处理消息回调
//     }
// );

// // 发送多次消息示例
// wsInstance.sendMessage({ type: 'follow-up', content: 'How are you?' });
// wsInstance.sendMessage({ type: 'farewell', content: 'Goodbye!' });

// // 页面关闭时调用销毁功能
// window.addEventListener('beforeunload', () => {
//     wsInstance.closeWebSocket(); // 关闭WebSocket连接
// });