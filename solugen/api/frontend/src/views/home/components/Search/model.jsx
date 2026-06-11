import { createStyles } from "antd-style";
export const defaultConversationsItems = [
  {
    key: "0",
    label: "What is Gen AI ?",
  },
];


// Kiro CLI Agent LLM models (Xterm chat only)
export const xtermLlmList = [
  { label: "claude-opus-4.6", value: "claude-opus-4.6", maxTokens: 1000000 },
  { label: "claude-sonnet-4.6", value: "claude-sonnet-4.6", maxTokens: 1000000, default: true },
];

// Kiro CLI Agent LLM models
export const kiroclLlmList = [
  { label: "claude-sonnet-4.6", value: "claude-sonnet-4.6", maxTokens: 1000000, default: true },
  { label: "claude-sonnet-4.5", value: "claude-sonnet-4.5", maxTokens: 200000 },
  //{ label: "claude-sonnet-4", value: "claude-sonnet-4", maxTokens: 200000 },
  { label: "claude-haiku-4.5", value: "claude-haiku-4.5", maxTokens: 200000 },
  { label: "claude-opus-4.5", value: "claude-opus-4.5", maxTokens: 200000 },
  { label: "claude-opus-4.6", value: "claude-opus-4.6", maxTokens: 1000000 },
  //{ label: "DeepSeek 3.2", value: "deepseek-3.2", maxTokens: 128000 },
  { label: "MiniMax M2.5", value: "minimax-m2.5", maxTokens: 200000 },
  //{ label: "MiniMax M2.1", value: "minimax-m2.1", maxTokens: 200000 },
  { label: "Qwen3 Coder Next", value: "qwen3-coder-next", maxTokens: 256000 },
];

// EricAI Agent LLM models
export const ericAILlmList = [
  //{ label: "mistralai/Devstral-Small-2-24B-2512", value: "mistralai/Devstral-Small-2-24B-2512", maxTokens: 262144 },
  //{ label: "zai-org/GLM-4.7-Flash", value: "zai-org/GLM-4.7-Flash", maxTokens: 131072 },
  { label: "zai-org/GLM-5.1-FP8", value: "zai-org/GLM-5.1-FP8", maxTokens: 196608},
  //{ label: "deepseek-ai/DeepSeek-R1-Distill-Qwen-32B", value: "deepseek-ai/DeepSeek-R1-Distill-Qwen-32B", maxTokens: 32768 },
  { label: "deepseek-ai/DeepSeek-V3.2", value: "deepseek-ai/DeepSeek-V3.2", maxTokens: 128000 },
  //{ label: "Qwen/Qwen2.5-14B-Instruct-1M", value: "Qwen/Qwen2.5-14B-Instruct-1M", maxTokens: 1010000 },
  { label: "Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8", value: "Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8", maxTokens: 204800 },
  { label: "openai/gpt-oss-120b", value: "openai/gpt-oss-120b", maxTokens: 131072 },
  //{ label: "Qwen/Qwen2.5-32B-Instruct", value: "Qwen/Qwen2.5-32B-Instruct", maxTokens: 32768 },
  { label: "Qwen/Qwen3-32B", value: "Qwen/Qwen3-32B", maxTokens: 32768 },
  { label: "tag:coding", value: "tag:coding", maxTokens: 204800 },
  { label: "tag:coding+fast", value: "tag:coding+fast", maxTokens: 204800, default: true},
  //{ label: "tag:fast", value: "tag:fast", maxTokens: 131072 },
];

export const agentPool = ['@cat', '@capacity', '@capws', '@mum', '@ppt', '@3gpp', '@radio']
export const agentPoolExt = [
  '@cat',
  '@capacity',
  '@capws',
  '@mum',
  '@ppt',
  '@3gpp',
  '@radio',
]
export const agentDefault = "@mum"

export const ratingLevels = ['Perfect', 'Excellent','Good','Fair','Poor']

export const agentMap = [
    { frontend: "@mum", backend: 'Mum Agent', interface: 'ericAI'},
    { frontend: "@3gpp", backend: '3GPP Agent', interface: 'ericAI' },
    { frontend: "@mkr", backend: 'MKR Agent', interface: 'ericAI' },
    { frontend: "@trg", backend: 'TRG Agent', interface: 'kirocli', supportsUpload: true, supportsHistory: false },
    { frontend: "@mcg", backend: 'MCG Agent', interface: 'kirocli', default: true},
    { frontend: "@moshell-coder", backend: 'Moshell Coder', interface: 'kirocli', xtermOnly: true, dbKeyword: 'mcg-coder' },
    { frontend: "@mia", backend: 'MIA Agent', interface: 'kirocli'},
    { frontend: "@dcgm-analyzer", backend: 'DCGM Analyzer', interface: 'kirocli', supportsUpload: true, supportsMultiUpload: true},
  ];

export const getDefaultLlm = (agentInterface) => {
  const llmList = agentInterface === 'kirocli' ? kiroclLlmList : ericAILlmList;
  const defaultLlm = llmList.find(item => item.default);
  return defaultLlm?.value || llmList[0]?.value;
};

export const getPromptOrAgentInterface = (cagent, isPromptMode) => {
  if (isPromptMode) return 'ericAI';
  return agentMap.find(a => a.frontend === cagent)?.interface;
};

// Lumina Studio LLM models
export const luminaLlmList = [
  kiroclLlmList.find(m => m.value === 'claude-sonnet-4.6'),
  kiroclLlmList.find(m => m.value === 'claude-sonnet-4.5'),
  kiroclLlmList.find(m => m.value === 'claude-opus-4.6'),
  kiroclLlmList.find(m => m.value === 'minimax-m2.5'),
].filter(Boolean);

export const getMaxTokens = (llm) => {
  const all = [...kiroclLlmList, ...ericAILlmList];
  return all.find(m => m.value === llm)?.maxTokens || 200000;
};

export const supportsFileUpload = (agentName) => {
  const agent = agentMap.find(a => a.frontend === agentName || a.backend === agentName);
  return agent?.supportsUpload === true;
};

export const supportsMultiUpload = (agentName) => {
  const agent = agentMap.find(a => a.frontend === agentName || a.backend === agentName);
  return agent?.supportsMultiUpload === true;
};

export const getLabel = key => agentMenu.find(item => item.key === key)?.label;

export const copyToClipboard = (text) => {
  const input = document.createElement("textarea");
  input.style.position = "fixed";
  input.style.opacity = "0";
  input.value = text;
  document.body.appendChild(input);
  input.select();
  document.execCommand("copy");
  document.body.removeChild(input);
}

export const shouldUseStream = (cagent, backendAgentName, useStream) => {
  const agent = agentMap.find(a => a.frontend === cagent || a.backend === backendAgentName);
  return agent?.interface === 'kirocli' && useStream;
}

export const handleAgentStream = async ({
  params,
  sessionId,
  streamApi,
  listApi,
  setMessages,
  bubbleListRef,
  userScrolledUpRef,
  setOrigin_data,
  abortSignal,
  updateChatAnswerApi,
  updateSessionTitleApi,
  onFinalContent
}) => {
  userScrolledUpRef.current = false;
  let responseStartTime = null;
  let responseAgent = null;
  let isFirstChunk = true;
  let finalContent = '';
  let scrollTimer = null;
  let lastRenderedContent = '';
  let rafId = null;
  let lastRafTime = 0;
  const RENDER_INTERVAL = 200;
  
  const scrollToBottom = () => {
    if (scrollTimer) clearTimeout(scrollTimer);
    scrollTimer = setTimeout(() => {
      requestAnimationFrame(() => {
        requestAnimationFrame(() => {
          bubbleListRef.current?.scrollTo({
            key: 0,
            offset: bubbleListRef.current?.nativeElement?.scrollHeight,
          });
        });
      });
    }, 100);
  };
  
  const updateUI = (content, disableTyping = false) => {
    if (content !== lastRenderedContent || disableTyping) {
      lastRenderedContent = content;
      // 提取 tool 状态标记，转为可见内容
      const toolRegex = /\n?<!-- TOOL:(tool_call|tool_call_update):(.+?) -->\n?/g;
      const seenTools = new Set();
      let match;
      while ((match = toolRegex.exec(content)) !== null) {
        if (match[1] === 'tool_call' && !seenTools.has(match[2])) {
          seenTools.add(match[2]);
        }
      }
      // 替换标记为可见的 tool 摘要块
      let displayContent = content.replace(toolRegex, '');
      if (seenTools.size > 0) {
        const toolBlock = '\n\n' + [...seenTools].map((t, i, arr) =>
          i === arr.length - 1 && !disableTyping ? `⚙️ \`${t}\`` : `✅ \`${t}\``
        ).join('\n') + '\n';
        displayContent = toolBlock + displayContent;
      }

      setMessages((prev) => {
        const updatedMessages = [...prev];
        const lastIdx = updatedMessages.length - 1;
        if (lastIdx >= 0 && updatedMessages[lastIdx].role === 'ai') {
          if (!responseAgent) {
            responseAgent = updatedMessages[lastIdx].agent;
          }
          updatedMessages[lastIdx] = {
            ...updatedMessages[lastIdx],
            content: displayContent,
            loading: false,
            startTime: responseStartTime,
            typing: disableTyping ? false : { step: 5, interval: 20 },
          };
        }
        return updatedMessages;
      });
      
      if (!userScrolledUpRef.current && !document.hidden) {
        scrollToBottom();
      }
    }
  };
  
  const handleVisibilityChange = () => {
    if (!document.hidden && finalContent && finalContent !== lastRenderedContent) {
      updateUI(finalContent, true);
    }
  };
  
  document.addEventListener('visibilitychange', handleVisibilityChange);
  
  // rAF 节流渲染：每帧检查，但限制最小间隔 RENDER_INTERVAL ms
  const scheduleRender = () => {
    if (rafId) return;
    rafId = requestAnimationFrame((now) => {
      rafId = null;
      if (!document.hidden && finalContent && finalContent !== lastRenderedContent) {
        if (now - lastRafTime >= RENDER_INTERVAL) {
          lastRafTime = now;
          updateUI(finalContent);
        } else {
          scheduleRender(); // 还没到间隔，下一帧再试
        }
      }
    });
  };

  try {
    await streamApi(Object.assign({}, params, { sessionId }), (chunk, fullText) => {
      if (isFirstChunk) {
        responseStartTime = Date.now();
        isFirstChunk = false;
      }
      finalContent = fullText;
      scheduleRender(); // 有新数据就调度渲染
    }, abortSignal);

    if (rafId) { cancelAnimationFrame(rafId); rafId = null; }
    // 清除 tool 标记，转为 ✅ 可见格式保存
    const toolSaveRegex = /\n?<!-- TOOL:(tool_call|tool_call_update):(.+?) -->\n?/g;
    const savedTools = new Set();
    let m;
    while ((m = toolSaveRegex.exec(finalContent)) !== null) {
      if (m[1] === 'tool_call' && !savedTools.has(m[2])) savedTools.add(m[2]);
    }
    let cleanContent = finalContent.replace(toolSaveRegex, '');
    if (savedTools.size > 0) {
      cleanContent = '\n' + [...savedTools].map(t => `✅ \`${t}\``).join('\n') + '\n' + cleanContent;
    }
    updateUI(finalContent, true);
    onFinalContent?.(cleanContent);
    
    if (scrollTimer) clearTimeout(scrollTimer);
    
    const res = await listApi({ sessionId });
    if (res.code === 200) {
      const originData = res.data?.origin_data || [];
      const lastOriginMessage = originData[originData.length - 1];
      
      if (lastOriginMessage && lastOriginMessage.id && responseStartTime && responseAgent && updateChatAnswerApi) {
        const date = new Date(responseStartTime);
        const timeStr = date.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
        const metaInfo = `<div class="answer-meta">✨ ${responseAgent} · ${timeStr}</div>\n`;
        const newContent = metaInfo + cleanContent;
        
        updateChatAnswerApi({
          chatId: lastOriginMessage.id,
          answer: newContent
        }).catch(err => console.error('Failed to update chat answer:', err));
        
        // 更新 session title - 使用最后一条用户问题
        if (updateSessionTitleApi) {
          const lastQuestion = originData[originData.length - 1]?.question_context || '';
          if (lastQuestion) {
            updateSessionTitleApi({
              sessionId,
              title: lastQuestion
            }).catch(err => console.error('Failed to update session title:', err));
          }
        }
        
        // 更新最后一条AI消息的id
        setMessages((prev) => {
          const updatedMessages = [...prev];
          const lastIdx = updatedMessages.length - 1;
          if (lastIdx >= 0 && updatedMessages[lastIdx].role === 'ai') {
            updatedMessages[lastIdx] = {
              ...updatedMessages[lastIdx],
              id: lastOriginMessage.id,
            };
          }
          return updatedMessages;
        });
      }
      
      setOrigin_data(originData);
    }
  } catch (err) {
    if (rafId) { cancelAnimationFrame(rafId); rafId = null; }
    if (scrollTimer) clearTimeout(scrollTimer);
    document.removeEventListener('visibilitychange', handleVisibilityChange);
    throw err;
  }
  
  document.removeEventListener('visibilitychange', handleVisibilityChange);
};
