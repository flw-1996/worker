import { request } from "@/servers/request";

/**
 * 获取消息
 * @param {*} params username
 * @param {*} params language
 * @param {*} params chatHistory:[[
    {
      "question": "who are you?",
      "answer": ""
   ]
 * @param {*} params sessionId
 * @param {*} params llm
 * @returns 
 */
export const searchChat = (params) => {
    return request.post(`/solu/search/chat`, params)
}

/**
 * 添加会话
 * @param {*} params username
 * @returns 
 */
export const addSession = (params) => {
    return request.post(`/solu/search/session/add`, params)
}

/**
 * 获取会话列表
 * @param {*} params username
 * @returns 
 */
export const searchSessionList = (params) => {
    return request.post(`/solu/search/session/list`, params)
}

/**
 * 根据会话id获取历史消息
 * @param {*} params sessionId
 * @returns 
 */
export const searchChatList = (params) => {
    return request.post(`/solu/search/chat/list`, params)
}

/**
 * 删除会话
 * @param {*} params sessionId
 * @returns 
 */
export const deleteSession = (params) => {
    return request.post(`/solu/search/session/delete`, params)
}

/**
 * 获取关联问题
 * @param {*} params question
 * @returns 
 */
export const generateAssociatedQuestions = (params) => {
    return request.post(`/solu/search/associated/questions`, params)
}


/**
 * 获取Agents列表
 * @returns 
 */
export const lstAgents = (params) => {
    return request.post(`/solu/search/agent/list`,params)
}

/**
 * 获取Agents列表(包含开发中)
 * @returns 
 */
export const lstAgentsDesign = (params) => {
    return request.post(`/solu/search/agent/list/design`,params)
}

/**
 * 获取Prompts列表
 * @param {*} params eid
 * @returns 
 */
export const lstPrompts = (params) => {
    return request.post(`/solu/search/prompt/list`, params)
}

/**
 * 添加Prompt
 * @param {*} params name, eid, public, prompt
 * @returns 
 */
export const addPrompt = (params) => {
    return request.post(`/solu/search/prompt/add`, params)
}

/**
 * 删除Prompt
 * @param {*} params id
 * @returns 
 */
export const deletePrompt = (params) => {
    return request.post(`/solu/search/prompt/delete`, params)
}

/**
 * 更新Prompt
 * @param {*} params id, name, description, public, prompt
 * @returns 
 */
export const updatePrompt = (params) => {
    return request.post(`/solu/search/prompt/update`, params)
}

/**
 * Approve Prompt
 * @param {*} params id, eid
 * @returns 
 */
export const approvePrompt = (params) => {
    return request.post(`/solu/search/prompt/approve`, params)
}

/**
 * Reject Prompt
 * @param {*} params id, eid
 * @returns 
 */
export const rejectPrompt = (params) => {
    return request.post(`/solu/search/prompt/reject`, params)
}

/**
 * 获取Agent统计信息
 * @returns 
 */
export const lstAgentUsage = () => {
    return request.post(`/solu/search/agent/usage/statistics`)
}

/**
 * feedback
 * @returns 
 */
export const feedback = (params) => {
    return request.post(`/solu/search/feedback`,params)
}

/**
 * 保存被中断的聊天记录
 * @returns 
 */
export const saveAbortedChat = (params) => {
    return request.post(`/solu/search/chat/save-aborted`, params)
}

/**
 * 更新聊天记录的answer内容（添加元数据）
 * @returns 
 */
export const updateChatAnswer = (params) => {
    return request.post(`/solu/search/chat/update-answer`, params)
}

/**
 * 更新 session 的 title
 * @param {*} params sessionId, title
 * @returns 
 */
export const updateSessionTitle = (params) => {
    return request.post(`/solu/search/session/update-title`, params)
}

/**
 * 获取用户feedback信息
 * @returns 
 */
export const getFeedbackGrade = (params) => {
    return request.post(`/solu/search/get/feedback/grade`,params)
}

/**
 * 获取visit信息
 * @returns 
 */
export const getVisit = (params) => {
    return request.post(`/solu/search/get/visit`,params)
}

/**
 * 获取feedback detail信息
 * @returns 
 */
export const getFeedbackDetail = (params) => {
    return request.post(`/solu/search/get/feedback/detail`,params)
}

/**
 * 获取pending approval account
 * @returns 
 */
export const getAccountPending = (params) => {
    return request.post(`/solu/search/get/account/pending`,params)
}

/**
 * 获取all account
 * @returns 
 */
export const getAccountAll = (params) => {
    return request.post(`/solu/search/get/account/all`,params)
}

/**
 * 获取sso account (status=2)
 * @returns 
 */
export const getAccountSso = (params) => {
    return request.post(`/solu/search/get/account/sso`,params)
}

/**
 * Approve user by id
 * @returns 
 */
export const approveAccountById = (params) => {
    return request.post(`/solu/search/approve/account`,params)
}

/**
 * Delete user by id
 * @returns 
 */
export const deleteAccountById = (params) => {
    return request.post(`/solu/search/delete/account`,params)
}

export const getAgentCount = () => {
    return request.get(`/solu/search/get/agent/count`)
}

let cachedConfig = null;
export const getBackendConfig = async () => {
    if (cachedConfig) return cachedConfig;
    try {
        const res = await request.get('/solu/search/config');
        cachedConfig = {
            port: res.data.port || 5000
        };
        return cachedConfig;
    } catch {
        return { port: 5000 };
    }
};

/**
 * Kiro Agent stream chat
 * @param {*} params 
 * @param {*} params.llm - LLM model (optional, default: "claude-sonnet-4.5")
 *   Available models:
 *   - "Auto" | 1x credit | Models chosen by task for optimal usage and consistent quality
 *   - "claude-sonnet-4.5" | 1.3x credit | The latest Claude Sonnet model
 *   - "claude-sonnet-4" | 1.3x credit | Hybrid reasoning and coding for regular use
 *   - "claude-haiku-4.5" | 0.4x credit | The latest Claude Haiku model
 *   - "claude-opus-4.5" | 2.2x credit | The latest Claude Opus model
 * @param {*} onChunk - callback for each chunk
 * @param {*} abortSignal - AbortSignal to cancel the request
 * @returns 
 */
/**
 * Xterm ChatPanel dedicated stream chat — saves history via AgentMcg
 */
export const xtermChatStream = async (params, onChunk, abortSignal) => {
    const response = await fetch(`/solu/stream/xterm-chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...params, llm: params.llm || 'claude-opus-4.5' }),
        signal: abortSignal
    });
    if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let fullText = '';
    try {
        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value, { stream: true });
            fullText += chunk;
            if (onChunk) onChunk(chunk, fullText);
        }
    } finally {
        reader.releaseLock();
    }
    return { code: 200, data: fullText };
};

export const searchChatMcg = async (params, onChunk, abortSignal) => {
    const requestParams = {
        ...params,
        //model: params.model || "claude-sonnet-4.5"
        llm: params.llm || "claude-opus-4.5"
    };
    
    const response = await fetch(`/solu/stream/chat`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(requestParams),
        signal: abortSignal
    });
    
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let fullText = '';
    
    try {
        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            
            const chunk = decoder.decode(value, { stream: true });
            fullText += chunk;
            
            if (onChunk) {
                onChunk(chunk, fullText);
            }
        }
    } finally {
        reader.releaseLock();
    }
    
    return { code: 200, data: fullText };
}

// 请求缓存和防重复机制
const requestCache = new Map();
const pendingRequests = new Map();

/**
 * Prompt Chat - 使用 prompt 进行对话
 * @param {*} params 
 * @param {*} params.prompt_id - prompt ID
 * @param {*} params.eid - user eid
 * @param {*} params.question - user question
 * @param {*} params.llm - LLM model
 * @returns 
 */
export const promptChat = (params) => {
    return request.post(`/solu/search/prompt/chat`, params)
}

/**
 * Prompt Chat Stream - 使用 prompt 进行流式对话
 * @param {*} params 
 * @param {*} onChunk - callback for each chunk
 * @param {*} abortSignal - AbortSignal to cancel the request
 * @returns 
 */
export const promptChatStream = async (params, onChunk, abortSignal) => {
    const response = await fetch(`/solu/search/prompt/chat/stream`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(params),
        signal: abortSignal
    });
    
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    if (!response.body) {
        throw new Error('No response body');
    }
    
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let fullText = '';
    
    try {
        while (true) {
            const { done, value } = await reader.read();
            
            if (done) {
                break;
            }
            
            const chunk = decoder.decode(value, { stream: true });
            fullText += chunk;
            
            if (onChunk) {
                onChunk(chunk, fullText);
            }
        }
    } catch (error) {
        throw error;
    } finally {
        reader.releaseLock();
    }
    
    return { code: 200, data: fullText };
}

/**
 * Kirocli Chat Stream - kirocli 流式对话
 * @param {*} params 
 * @param {*} onChunk - callback for each chunk
 * @param {*} abortSignal - AbortSignal to cancel the request
 * @returns 
 */
export const kiroclChatStream = async (params, onChunk, abortSignal) => {
    const response = await fetch(`/solu/kirocli/chat`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ ...params, stream: true }),
        signal: abortSignal
    });
    
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let fullText = '';
    
    try {
        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            
            const chunk = decoder.decode(value, { stream: true });
            fullText += chunk;
            
            if (onChunk) {
                onChunk(chunk, fullText);
            }
        }
    } finally {
        reader.releaseLock();
    }
    
    return { code: 200, data: fullText };
}

/**
 * Agent Chat Stream - routes through KiroAgent for history saving
 * @param {string} agentName - agent name e.g. 'remotion'
 * @param {object} params - { eid, sessionId, chatHistory, llm }
 * @param {function} onChunk - callback(chunk, fullText)
 * @param {AbortSignal} abortSignal
 */
export const agentChatStream = async (agentName, params, onChunk, abortSignal) => {
    const response = await fetch(`/solu/agents/${agentName}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(params),
        signal: abortSignal
    });
    if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let fullText = '';
    try {
        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value, { stream: true });
            fullText += chunk;
            if (onChunk) onChunk(chunk, fullText);
        }
    } finally {
        reader.releaseLock();
    }
    return { code: 200, data: fullText };
}

/**
 * 获取markdown文件列表
 * @returns 
 */
export const getMarkdownFiles = () => {
    const cacheKey = 'markdown_files';
    
    if (requestCache.has(cacheKey)) {
        return Promise.resolve(requestCache.get(cacheKey));
    }
    
    if (pendingRequests.has(cacheKey)) {
        return pendingRequests.get(cacheKey);
    }
    
    const promise = request.get('/solu/markdown/files').then(result => {
        requestCache.set(cacheKey, result);
        pendingRequests.delete(cacheKey);
        setTimeout(() => requestCache.delete(cacheKey), 12 * 60 * 60 * 1000);
        return result;
    }).catch(error => {
        pendingRequests.delete(cacheKey);
        throw error;
    });
    
    pendingRequests.set(cacheKey, promise);
    return promise;
}

/**
 * 获取markdown文件内容
 * @param {*} params file - 文件路径
 * @returns 
 */
export const getMarkdownContent = (params) => {
    const cacheKey = `markdown_content_${params.file}`;
    
    if (requestCache.has(cacheKey)) {
        return Promise.resolve(requestCache.get(cacheKey));
    }
    
    if (pendingRequests.has(cacheKey)) {
        return pendingRequests.get(cacheKey);
    }

    const promise = request.get(`/solu/markdown/content?file=${encodeURIComponent(params.file)}`).then(result => {
        requestCache.set(cacheKey, result);
        pendingRequests.delete(cacheKey);
        setTimeout(() => requestCache.delete(cacheKey), 12 * 60 * 60 * 1000);
        return result;
    }).catch(error => {
        pendingRequests.delete(cacheKey);
        throw error;
    });
    
    pendingRequests.set(cacheKey, promise);
    return promise;
}
