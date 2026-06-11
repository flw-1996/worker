import {
  Attachments,
  Bubble,
  Sender,
  Suggestion,
  ThoughtChain,
  Welcome,
  useXAgent,
  useXChat,
} from "@ant-design/x";

import React, {
  useEffect,
  useState,
  useMemo,
  useRef,
  useCallback,
  useImperativeHandle,
  forwardRef,
} from "react";
import {
  Space,
  Input,
  Spin,
  Typography,
  Tag,
  Flex,
  Popover,
  Button,
  Modal,
  Upload,
  message,
  Divider,
  Dropdown,
  Progress,
} from "antd";
import * as Model from "./model";
import { useTranslation } from "react-i18next";
import { MultiPanelTile, Panel, Loading, MenuItem } from "@dsi/react-eds";
import AgentSelector from "./AgentSelector";
import LlmSelector from "./LlmSelector";
import HtmlStudio from "@/components/HtmlStudio";
import markdownit from "markdown-it";
import {
  searchChat,
  searchChatMcg,
  addSession,
  searchChatList,
  generateAssociatedQuestions,
  feedback,
  getBackendConfig,
  saveAbortedChat,
  updateChatAnswer,
  updateSessionTitle,
  promptChat,
  promptChatStream,
  kiroclChatStream,
} from "@/servers/api/bai";
import { assignIn, cloneDeep, uniqueId } from "lodash";
import useSyncCallback from "#/useSyncCallback";
import { useCommonStore } from "#/useCommonStore";
import { cancelRequest } from "@/servers/request";
import { notification } from "@/utils/func.js";
import { useStyles } from "./style.jsx";
import { RobotOutlined, FileTextOutlined, ExperimentOutlined } from '@ant-design/icons';

const { TextArea } = Input;
const md = markdownit({
  html: true,
  breaks: true,
});

md.renderer.rules.fence = function (tokens, idx, options, env, slf) {
  const token = tokens[idx];
  const info = token.info ? md.utils.unescapeAll(token.info).trim() : '';
  const langName = info.split(/\s+/g)[0];
  let content = token.content;
  
  const lines = content.split('\n');
  const hasMoshellStart = lines.some(line => line.trim() === '#MOSHELL_CODE_START');
  const isMoshell = langName === 'moshell' || hasMoshellStart;
  
  if (isMoshell) {
    let inMoshellBlock = langName === 'moshell';
    const highlightedLines = lines.map(line => {
      const trimmed = line.trim();
      if (trimmed === '#MOSHELL_CODE_START') {
        inMoshellBlock = true;
        return '<span style="color: var(--moshell-comment); font-style: italic;">' + md.utils.escapeHtml(line) + '</span>';
      }
      if (trimmed === '#MOSHELL_CODE_STOP') {
        inMoshellBlock = false;
        return '<span style="color: var(--moshell-comment); font-style: italic;">' + md.utils.escapeHtml(line) + '</span>';
      }
      if (!inMoshellBlock) {
        return md.utils.escapeHtml(line);
      }
      if (trimmed.startsWith('#')) {
        return '<span style="color: var(--moshell-comment); font-style: italic;">' + md.utils.escapeHtml(line) + '</span>';
      }
      if (trimmed.startsWith('for') || trimmed === 'done') {
        const escaped = md.utils.escapeHtml(line.replace(/&lt;/g, '<').replace(/&gt;/g, '>'));
        const withVars = escaped.replace(/\$(\w+)/g, '<span style="color: var(--moshell-variable);">$$$1</span>');
        return '<span style="color: var(--moshell-keyword);">' + withVars + '</span>';
      }
      if (trimmed.startsWith('func ') && trimmed.split(/\s+/).length === 2) {
        const parts = line.match(/(\s*)(func\s+)(\w+)/);
        if (parts) {
          return parts[1] + '<span style="color: var(--moshell-function); font-weight: 400;">func</span> <span style="color: var(--moshell-keyword);">' + md.utils.escapeHtml(parts[3]) + '</span>';
        }
      }
      return '<span style="color: var(--moshell-text);">' + md.utils.escapeHtml(line.replace(/&lt;/g, '<').replace(/&gt;/g, '>'))
        .replace(/&lt;([^&gt;]+)&gt;/g, '<span style="color: var(--moshell-placeholder);">&lt;$1&gt;</span>')
        .replace(/\$(\w+)/g, '<span style="color: var(--moshell-variable);">$$$1</span>')
        .replace(/\b(func|endfunc)\b/g, '<span style="color: var(--moshell-function); font-weight: 400;">$1</span>')
        .replace(/^(\s*)(else\s+if|if|else|fi)\b/g, '$1<span style="color: var(--moshell-control); font-weight: 400;">$2</span>')
        .replace(/\b(print)\b/g, '<span style="color: var(--moshell-print); font-weight: 400;">$1</span>') + '</span>';
    });
    const displayLabel = langName || 'moshell';
    return '<div class="code-block-wrapper"><div class="code-header"><span class="code-lang">' + displayLabel + '</span><button class="code-copy-btn"><i class="icon icon-copy"></i></button></div><pre><code class="language-moshell">' + highlightedLines.join('\n') + '</code></pre></div>\n';
  }
  
  // 主流语言使用 Prism 语法高亮
  const supportedLangs = ['javascript', 'js', 'python', 'py', 'java', 'cpp', 'c', 'csharp', 'cs', 'ruby', 'go', 'rust', 'swift', 'kotlin', 'typescript', 'ts', 'html', 'css', 'json', 'xml', 'yaml', 'yml', 'sql', 'powershell', 'perl', 'dockerfile', 'bash', 'shell', 'sh'];
  const normalizedLang = langName.toLowerCase();
  const usePrism = supportedLangs.includes(normalizedLang);
  const displayLang = langName || 'text';
  const prismLangMap = { html: 'markup', xml: 'markup', svg: 'markup', shell: 'bash', sh: 'bash' };
  
  if (usePrism) {
    const prismLang = prismLangMap[normalizedLang] || normalizedLang;
    let highlighted;
    try {
      const grammar = window.Prism && window.Prism.languages[prismLang];
      if (grammar) {
        highlighted = window.Prism.highlight(content, grammar, prismLang);
      } else {
        highlighted = md.utils.escapeHtml(content);
      }
    } catch (e) {
      highlighted = md.utils.escapeHtml(content);
    }
    return '<div class="code-block-wrapper"><div class="code-header"><span class="code-lang">' + displayLang + '</span><button class="code-copy-btn"><i class="icon icon-copy"></i></button></div><pre><code class="language-' + prismLang + '">' + highlighted + '</code></pre></div>\n';
  }
  
  return '<div class="code-block-wrapper"><div class="code-header"><span class="code-lang">' + displayLang + '</span><button class="code-copy-btn"><i class="icon icon-copy"></i></button></div><pre><code class="language-' + langName + '">' + md.utils.escapeHtml(content) + '</code></pre></div>\n';
}


const Search = forwardRef(({ agents, prompts, collapsed, showSystemPanel, siderVisible, onNavigateToTools }, ref) => {
  const { eid, username, group } = useCommonStore();
  const { t } = useTranslation();
  // ==================== Style ====================
  const { styles, cx, theme } = useStyles();

  // ==================== State ====================
  const [copyLoading, setCopyLoading] = useState({});
  const [messageContent, setMessageContent] = useState("");
  const senderRef = useRef(null);
  const [loading, setLoading] = useState(false);
  const [suggestions, setSuggestions] = useState([]);

  useEffect(() => {
    setSuggestions(
      agents.map((item) => {
        return {
          label: item.name,
          value: "@" + item.key_word,
          //value: "",
        };
      })
    );
  }, [agents]);
  const [showTrigger, setShowTrigger] = useState(false);
  const [atIndex, setAtIndex] = useState(-1);
  const [content, setContent] = useState("");
  const [openConversations, setOpenConversations] = useState(false);
  const [isLoadingHistory, setIsLoadingHistory] = useState(false);

  const [conversationsLoading, setConversationsLoading] = useState(false);
  const [conversationsItems, setConversationsItems] = useState([]);

  const [questionsDisabled, setQuestionsDisabled] = useState(false);
  const [sessionId, setSessionId] = useState(null);

  const [language, setLanguage] = useState("English");
  const [llm, setLlm] = useState("Auto");

  const [origin_data, setOrigin_data] = useState([]);
  const bubbleListRef = useRef(null);

  const [selectedTags, setSelectedTags] = React.useState([]);
  const [openRating, setOpenRating] = React.useState({});
  const [comment, setComment] = React.useState("");
  const [thumbRatings, setThumbRatings] = React.useState({});

  const [defaultAgent, setDefaultAgent] = useState("None");
  const [cagent, setCagent] = useState("None");
  const [selectedPrompt, setSelectedPrompt] = useState(null);
  const [isPromptMode, setIsPromptMode] = useState(false);
  const userScrolledUpRef = useRef(false);
  const [useMcgStream, setUseMcgStream] = useState(true);
  const [mkrMode, setMkrMode] = useState('Default');
  const [uploadModalVisible, setUploadModalVisible] = useState(false);
  const [fileList, setFileList] = useState([]);
  const [fileList2, setFileList2] = useState([]);
  const [uploadProgress, setUploadProgress] = useState(0);
  const abortControllerRef = useRef(null);
  const currentUserQuestionRef = useRef('');
  const memoryHistoryRef = useRef([]);
  const agentSelectorRef = useRef(null);
  const [showScrollButton, setShowScrollButton] = useState(false);
  const [senderKey, setSenderKey] = useState(0);

  
  useEffect(() => {
    const element = bubbleListRef.current?.nativeElement;
    if (!element) return;

    const handleWheel = (e) => {
      if (e.deltaY < 0) {
        userScrolledUpRef.current = true;
      }
    };

    const handleScroll = () => {
      const isNearBottom = element.scrollHeight - element.scrollTop - element.clientHeight < 10;
      if (isNearBottom) {
        userScrolledUpRef.current = false;
      }
      setShowScrollButton(!isNearBottom);
    };

    element.addEventListener('wheel', handleWheel);
    element.addEventListener('scroll', handleScroll);
    return () => {
      element.removeEventListener('wheel', handleWheel);
      element.removeEventListener('scroll', handleScroll);
    };
  }, [bubbleListRef.current]);
  
  useEffect(() => {
    if (!agents || agents.length === 0) {
      setDefaultAgent("None");
      setCagent("None");
      return;
    }
    // Wait for prompts to load before deciding default mode
    if (!prompts) return;
    try {
      const defaultAgentConfig = Model.agentMap.find(item => item.default);
      const defaultBackendName = defaultAgentConfig?.backend;
      const matchedAgent = agents.find(a => a.name === defaultBackendName);
      
      if (matchedAgent && defaultAgentConfig) {
        setDefaultAgent(defaultAgentConfig.frontend);
      } else {
        const firstAgentName = agents[0].name;
        const matchedItem = Model.agentMap.find(item => item.backend === firstAgentName);
        setDefaultAgent(matchedItem ? matchedItem.frontend : 'None');
      }

      const commonPrompt = prompts.find(p => p.name === 'Common');
      if (commonPrompt) {
        setSelectedPrompt(commonPrompt);
        setCagent('None');
        setIsPromptMode(true);
        setLlm(Model.getDefaultLlm('ericAI'));
      } else if (matchedAgent && defaultAgentConfig) {
        setCagent(defaultAgentConfig.frontend);
        setLlm(Model.getDefaultLlm(defaultAgentConfig.interface));
      } else {
        const firstAgentName = agents[0].name;
        const matchedItem = Model.agentMap.find(item => item.backend === firstAgentName);
        setCagent(matchedItem ? matchedItem.frontend : 'None');
        setLlm(matchedItem ? Model.getDefaultLlm(matchedItem.interface) : 'Auto');
      }
    } catch (error) {
      console.error("Processing agents occurred error:", error);
      setDefaultAgent("None");
      setCagent("None");
    }
  }, [agents, prompts]);

  useEffect(() => {
    const currentAgent = Model.agentMap.find(a => a.frontend === cagent);
    if (currentAgent) {
      setLlm(Model.getDefaultLlm(currentAgent.interface));
    }
  }, [cagent]);

  const setLlmRef = useRef(setLlm);
  setLlmRef.current = setLlm;

  const backendAgentName = useMemo(() => {
    if (cagent === "None") return null;
    const matchedAgent = Model.agentMap.find(item => item.frontend === cagent);
    return matchedAgent ? matchedAgent.backend : null;
  }, [cagent]);

  const handleChange = (tag, checked) => {
    const nextSelectedTags = checked ? [tag] : [];
    setSelectedTags(nextSelectedTags);
  };

  const hide = (key) => {
    setOpenRating((prev) => ({ ...prev, [key]: false }));
    setSelectedTags([]);
    setComment("");
  };

  const handleOpenChange = (key) => {
    // 根据thumbRatings状态设置selectedTags
    const rating = thumbRatings[key];
    if (rating) {
      if (rating === 'up') {
        setSelectedTags(['Excellent']);
      } else if (rating === 'down') {
        setSelectedTags(['Poor']);
      } else {
        // 直接使用rating值（Perfect, Good, Fair等）
        setSelectedTags([rating]);
      }
    } else {
      setSelectedTags([]);
    }
    
    setOpenRating((prev) => ({
      ...Object.fromEntries(Object.keys(prev).map((k) => [k, false])),
      [key]: true,
    }));
  };

  const handleSumbit = (key, id) => {
    sendFeedback(id, key);
    const selectedRating = selectedTags[0];
    if (selectedRating === 'Excellent') {
      setThumbRatings((prev) => ({ ...prev, [key]: 'up' }));
    } else if (selectedRating === 'Poor') {
      setThumbRatings((prev) => ({ ...prev, [key]: 'down' }));
    } else if (selectedRating) {
      setThumbRatings((prev) => ({ ...prev, [key]: selectedRating }));
    }
  };
  // ==================== Runtime ====================
  const [agent] = useXAgent({
    request: async (data) => { },
  });

  const { messages, setMessages } = useXChat({
    agent,
  });
  const onRequestFn = async (params) => {
    // Attach maxTokens based on selected LLM model
    params.maxTokens = Model.getMaxTokens(params.llm || llm);
    let sessionId = params.sessionId;
    if (!params.sessionId) {
      let res = await addSession({ eid });
      sessionId = res.data;
      setSessionId(sessionId);
    }
    setLoading(true);
    abortControllerRef.current = new AbortController();

    // Prompt chat mode - streaming
    if (params.isPromptMode && params.promptId) {
      const kirocli_models = ["claude-sonnet-4.5", "claude-sonnet-4", "claude-haiku-4.5", "claude-opus-4.5", "Auto"];
      const useStreaming = true; // Always use streaming for prompt chat
      
      if (useStreaming) {
        userScrolledUpRef.current = false;
        let responseStartTime = null;
        let fullAnswer = '';
        let lastUpdateTime = 0;
        const UPDATE_INTERVAL = 50; // Update UI every 50ms
        let pendingUpdate = null;
        let isFirstChunk = true;
        
        try {
          await promptChatStream({
            prompt_id: params.promptId,
            eid,
            question: params.message,
            llm: params.llm,
            chat_history: params.chatHistory || [],
            session_id: sessionId
          }, (chunk, fullText) => {
            // Set start time when first chunk arrives
            if (isFirstChunk) {
              responseStartTime = Date.now();
              isFirstChunk = false;
            }
            
            fullAnswer = fullText;
            const now = Date.now();
            
            // Throttle UI updates
            if (now - lastUpdateTime >= UPDATE_INTERVAL) {
              lastUpdateTime = now;
              setMessages((prev) => {
                const updatedMessages = [...prev];
                updatedMessages[prev.length - 1] = {
                  ...updatedMessages[prev.length - 1],
                  loading: false,
                  content: fullText,
                  typing: { step: 5, interval: 20 },
                  startTime: responseStartTime,
                };
                return updatedMessages;
              });
              
              if (!userScrolledUpRef.current) {
                bubbleListRef.current?.scrollTo({
                  key: 0,
                  offset: bubbleListRef.current?.nativeElement?.scrollHeight,
                });
              }
            } else {
              // Store pending update
              if (pendingUpdate) clearTimeout(pendingUpdate);
              pendingUpdate = setTimeout(() => {
                setMessages((prev) => {
                  const updatedMessages = [...prev];
                  updatedMessages[prev.length - 1] = {
                    ...updatedMessages[prev.length - 1],
                    loading: false,
                    content: fullAnswer,
                    typing: { step: 5, interval: 20 },
                    startTime: responseStartTime,
                  };
                  return updatedMessages;
                });
                
                if (!userScrolledUpRef.current) {
                  bubbleListRef.current?.scrollTo({
                    key: 0,
                    offset: bubbleListRef.current?.nativeElement?.scrollHeight,
                  });
                }
              }, UPDATE_INTERVAL);
            }
          }, abortControllerRef.current.signal);
          
          // Final update with complete content
          if (pendingUpdate) clearTimeout(pendingUpdate);
          setMessages((prev) => {
            const updatedMessages = [...prev];
            updatedMessages[prev.length - 1] = {
              ...updatedMessages[prev.length - 1],
              loading: false,
              content: fullAnswer,
              typing: false,
              startTime: responseStartTime,
            };
            return updatedMessages;
          });
          
          // Save to database after streaming completes (same as agent mode)
          const userQuestionToSave = currentUserQuestionRef.current;
          const promptTime = new Date(responseStartTime).toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
          const answerWithMeta = `<div class="answer-meta">✨ ${selectedPrompt.name} · ${promptTime}</div>\n${fullAnswer}`;
          
          saveAbortedChat({
            eid,
            sessionId,
            agent: selectedPrompt.name,
            chatHistory: [
              ...cloneDeep(origin_data).map((item) => ({
                question: item.question_context,
                answer: item.answer_context,
                id: item.id || null,
                status: item.status || 1,
                step_responses: item.step_responses,
              })),
              { question: userQuestionToSave, answer: answerWithMeta, status: 1, id: "" },
            ],
          }).then(() => {
            return searchChatList({ sessionId });
          }).then(res => {
            if (res && res.code === 200) {
              const originData = res.data?.origin_data || [];
              setOrigin_data(originData);
              
              const lastOriginMessage = originData[originData.length - 1];
              if (lastOriginMessage?.id) {
                setMessages((prev) => {
                  const updatedMessages = [...prev];
                  if (updatedMessages.length > 0) {
                    updatedMessages[updatedMessages.length - 1] = {
                      ...updatedMessages[updatedMessages.length - 1],
                      id: lastOriginMessage.id,
                    };
                  }
                  return updatedMessages;
                });
              }
            }
          }).catch(err => console.error('Failed to save chat:', err));
        } catch (err) {
          if (pendingUpdate) clearTimeout(pendingUpdate);
          
          if (err.name === 'AbortError') {
            let abortedAnswer = '';
            let promptName = selectedPrompt?.name || 'Prompt';
            let promptStartTime = Date.now();
            
            setMessages((prev) => {
              const updatedMessages = [...prev];
              if (updatedMessages.length > 0) {
                const lastMessage = updatedMessages[prev.length - 1];
                abortedAnswer = lastMessage.content || '';
                promptName = selectedPrompt?.name || 'Prompt';
                promptStartTime = lastMessage.startTime || Date.now();
                
                let cleanedAnswer = abortedAnswer;
                const codeBlockCount = (abortedAnswer.match(/```/g) || []).length;
                if (codeBlockCount % 2 !== 0) {
                  cleanedAnswer += '\n```';
                }
                
                const stopMessage = '\n\n---\n\n<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>';
                
                updatedMessages[prev.length - 1] = {
                  ...lastMessage,
                  loading: false,
                  content: cleanedAnswer + stopMessage,
                };
              }
              return updatedMessages;
            });
            
            const userQuestionToSave = currentUserQuestionRef.current;
            const promptTime = new Date(promptStartTime).toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
            
            let cleanedAnswerForSave = abortedAnswer;
            const codeBlockCount = (abortedAnswer.match(/```/g) || []).length;
            if (codeBlockCount % 2 !== 0) {
              cleanedAnswerForSave += '\n```';
            }
            
            const stopMessage = '\n\n---\n\n<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>';
            const answerWithMeta = `<div class="answer-meta">✨ ${promptName} · ${promptTime}</div>\n${cleanedAnswerForSave}${stopMessage}`;
            
            saveAbortedChat({
              eid,
              sessionId,
              agent: promptName,
              chatHistory: [
                ...cloneDeep(origin_data).map((item) => ({
                  question: item.question_context,
                  answer: item.answer_context,
                  id: item.id || null,
                  status: item.status || 1,
                  step_responses: item.step_responses,
                })),
                { question: userQuestionToSave, answer: answerWithMeta, status: 1, id: "" },
              ],
            }).then(() => {
              return searchChatList({ sessionId });
            }).then(res => {
              if (res && res.code === 200) {
                const originData = res.data?.origin_data || [];
                setOrigin_data(originData);
                
                const lastOriginMessage = originData[originData.length - 1];
                if (lastOriginMessage?.id) {
                  setMessages((prev) => {
                    const updatedMessages = [...prev];
                    if (updatedMessages.length > 0) {
                      updatedMessages[updatedMessages.length - 1] = {
                        ...updatedMessages[updatedMessages.length - 1],
                        id: lastOriginMessage.id,
                      };
                    }
                    return updatedMessages;
                  });
                }
              }
            }).catch(err => {});
          } else {
            setMessages((prev) => {
              const updatedMessages = [...prev];
              updatedMessages[prev.length - 1] = {
                ...updatedMessages[prev.length - 1],
                loading: false,
                content: 'Error: Failed to get response',
              };
              return updatedMessages;
            });
          }
        } finally {
          if (pendingUpdate) clearTimeout(pendingUpdate);
          setLoading(false);
          setQuestionsDisabled(false);
          setTimeout(() => {
            setMessages((prev) => {
              const updated = [...prev];
              if (updated.length > 0 && conversationsItems.length > 0) {
                updated[updated.length - 1] = {
                  ...updated[updated.length - 1],
                  relatedQuestions: conversationsItems
                };
              }
              return updated;
            });
          }, 100);
        }
        return;
      }
    }

    // Agent chat mode
    if (Model.shouldUseStream(cagent, backendAgentName, useMcgStream)) {
      try {
        await Model.handleAgentStream({
          params,
          sessionId,
          streamApi: searchChatMcg,
          listApi: searchChatList,
          setMessages,
          bubbleListRef,
          userScrolledUpRef,
          setOrigin_data,
          abortSignal: abortControllerRef.current.signal,
          updateChatAnswerApi: updateChatAnswer,
          updateSessionTitleApi: updateSessionTitle,
          onFinalContent: params._usesMemoryHistory ? (content) => {
            memoryHistoryRef.current = [
              ...memoryHistoryRef.current,
              { question: params._currentQuestion, answer: content }
            ];
          } : undefined
        });
      } catch (err) {
        if (err.name === 'AbortError') {
          let abortedAnswer = '';
          let aiAgent = cagent;
          let aiStartTime = Date.now();
          
          setMessages((prev) => {
            const updatedMessages = [...prev];
            if (updatedMessages.length > 0) {
              const lastMessage = updatedMessages[prev.length - 1];
              abortedAnswer = lastMessage.content || '';
              aiAgent = lastMessage.agent || cagent;
              aiStartTime = lastMessage.startTime || Date.now();
              // 关闭可能未完成的代码块或其他Markdown组件
              let cleanedAnswer = abortedAnswer;
              const codeBlockCount = (abortedAnswer.match(/```/g) || []).length;
              if (codeBlockCount % 2 !== 0) {
                cleanedAnswer += '\n```';
              }
              
              const stopMessage = '\n\n---\n\n<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>';
              
              updatedMessages[prev.length - 1] = {
                ...lastMessage,
                loading: false,
                content: cleanedAnswer + stopMessage,
              };
            }
            return updatedMessages;
          });
          
          const userQuestionToSave = currentUserQuestionRef.current;
          const aiTime = new Date(aiStartTime).toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
          
          // 关闭可能未完成的代码块
          let cleanedAnswerForSave = abortedAnswer;
          const codeBlockCount = (abortedAnswer.match(/```/g) || []).length;
          if (codeBlockCount % 2 !== 0) {
            cleanedAnswerForSave += '\n```';
          }
          
          const stopMessage = '\n\n---\n\n<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>';
          const answerWithMeta = `<div class="answer-meta">✨ ${aiAgent} · ${aiTime}</div>\n${cleanedAnswerForSave}${stopMessage}`;
          
          saveAbortedChat({
            eid,
            sessionId,
            agent: cagent,
            chatHistory: [
              ...cloneDeep(origin_data).map((item) => ({
                question: item.question_context,
                answer: item.answer_context,
                id: item.id || null,
                status: item.status || 1,
                step_responses: item.step_responses,
              })),
              { question: userQuestionToSave, answer: answerWithMeta, status: 1, id: "" },
            ],
          }).then(() => {
            return searchChatList({ sessionId });
          }).then(res => {
            if (res && res.code === 200) {
              const originData = res.data?.origin_data || [];
              setOrigin_data(originData);
              
              // 更新最后一条AI消息的id
              const lastOriginMessage = originData[originData.length - 1];
              if (lastOriginMessage?.id) {
                setMessages((prev) => {
                  const updatedMessages = [...prev];
                  if (updatedMessages.length > 0) {
                    updatedMessages[updatedMessages.length - 1] = {
                      ...updatedMessages[updatedMessages.length - 1],
                      id: lastOriginMessage.id,
                    };
                  }
                  return updatedMessages;
                });
              }
            }
          }).catch(err => {});
        } else {
          setMessages((prev) => {
            const updatedMessages = [...prev];
            updatedMessages[prev.length - 1] = {
              ...updatedMessages[prev.length - 1],
              loading: false,
              content: 'Error: Failed to get response',
            };
            return updatedMessages;
          });
        }
      } finally {
        setMessages((prev) => {
          const updated = [...prev];
          const lastIdx = updated.length - 1;
          if (lastIdx >= 0 && updated[lastIdx].role === 'ai' && updated[lastIdx].typing) {
            updated[lastIdx] = { ...updated[lastIdx], typing: false };
          }
          return updated;
        });
        setLoading(false);
        setQuestionsDisabled(false);
        abortControllerRef.current = null;
        setTimeout(() => {
          setMessages((prev) => {
            const updated = [...prev];
            if (updated.length > 0 && conversationsItems.length > 0) {
              updated[updated.length - 1] = {
                ...updated[updated.length - 1],
                relatedQuestions: conversationsItems
              };
            }
            return updated;
          });
        }, 100);
      }
    } else {
      // 非流式处理
      await searchChat(assignIn({}, params, { sessionId }))
        .then(async (res) => {
          const aiStartTime = Date.now();
          if (res.code == 200) {
            setMessages(
              res.data?.view_data.map((item, idx) => {
                return {
                  ...item,
                  loading: false,
                  typing:
                    idx === res.data?.view_data.length - 1
                      ? {
                        step: 5,
                        interval: 30,
                      }
                      : false,
                  _index: idx,
                  agent: item.role === 'ai' ? cagent : undefined,
                  startTime: item.role === 'ai' ? aiStartTime : undefined,
                };
              })
            );
            setOrigin_data(res.data?.origin_data);
            
            const originData = res.data?.origin_data || [];
            const lastOriginMessage = originData[originData.length - 1];
            if (lastOriginMessage && lastOriginMessage.id && lastOriginMessage.answer_context) {
              const timeStr = new Date(aiStartTime).toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
              const metaInfo = `<div class="answer-meta">✨ ${cagent} · ${timeStr}</div>\n`;
              const newContent = metaInfo + lastOriginMessage.answer_context;
              updateChatAnswer({
                chatId: lastOriginMessage.id,
                answer: newContent
              }).catch(err => console.error('Failed to update chat answer:', err));
              
              // 更新 session title - 使用最后一条用户问题
              const lastQuestion = originData[originData.length - 1]?.question_context || '';
              if (lastQuestion) {
                updateSessionTitle({
                  sessionId,
                  title: lastQuestion
                }).catch(err => console.error('Failed to update session title:', err));
              }
            }
          } else {
            setMessages((prev) => {
              const updatedMessages = [...prev];
              updatedMessages[prev.length - 1] = {
                ...updatedMessages[prev.length - 1],
                loading: false,
              };
              return updatedMessages;
            });
          }
        })
        .catch((err) => {
          setMessages((prev) => {
            const updatedMessages = [...prev];
            updatedMessages[prev.length - 1] = {
              ...updatedMessages[prev.length - 1],
              loading: false,
            };
            return updatedMessages;
          });
        })
        .finally(() => {
          setLoading(false);
          setQuestionsDisabled(false);
          bubbleListRef.current?.scrollTo({
            key: 0,
            offset: bubbleListRef.current?.nativeElement?.scrollHeight,
          });
          setTimeout(() => {
            setMessages((prev) => {
              const updated = [...prev];
              if (updated.length > 0 && conversationsItems.length > 0) {
                updated[updated.length - 1] = {
                  ...updated[updated.length - 1],
                  relatedQuestions: conversationsItems
                };
              }
              return updated;
            });
          }, 100);
        });
    }
  };

  // ==================== Event ====================

  const searchChatListFn = async (sessionId) => {
    try {
      setIsLoadingHistory(true);
      setMessages([]);
      setOrigin_data([]);
      
      await new Promise(resolve => setTimeout(resolve, 10));
      
      const res = await searchChatList({ sessionId });
      if (res.code === 200) {
        setOpenConversations(false);
        setSessionId(sessionId);
        setContent("");
        // Determine LLM type from last message's agent field
        const originData = res.data?.origin_data || [];
        const lastAgent = originData.length > 0 ? originData[originData.length - 1].agent : null;
        const matchedAgent = lastAgent ? Model.agentMap.find(a => a.backend === lastAgent) : null;

        if (matchedAgent) {
          setCagent(matchedAgent.frontend);
          setSelectedPrompt(null);
          setIsPromptMode(false);
          setLlm(Model.getDefaultLlm(matchedAgent.interface));
        } else {
          const matchedPrompt = lastAgent && prompts ? prompts.find(p => p.name === lastAgent) : null;
          setSelectedPrompt(matchedPrompt || prompts?.find(p => p.name === 'Common') || null);
          setCagent('None');
          setIsPromptMode(true);
          setLlm(Model.getDefaultLlm('ericAI'));
        }
        setMessages(
          res.data?.view_data.map((item, index) => ({
            ...item,
            typing: false,
            _index: index,
          }))
        );
        setOrigin_data(res.data?.origin_data);
        
        // 初始化thumbRatings状态
        const ratings = {};
        res.data?.view_data.forEach((item, index) => {
          if (item.role === 'ai' && item.key) {
            const originItem = res.data?.origin_data?.[Math.floor(index / 2)];
            if (originItem?.rating) {
              // 根据rating值设置状态
              if (originItem.rating === 'Excellent') {
                ratings[item.key] = 'up';
              } else if (originItem.rating === 'Poor') {
                ratings[item.key] = 'down';
              } else {
                ratings[item.key] = originItem.rating;
              }
            }
          }
        });
        setThumbRatings(ratings);
      }
    } catch (error) {
      console.error('Failed to load chat history:', error);
    } finally {
      setIsLoadingHistory(false);
    }
  };

  const sendFeedback = (id, key) => {
    feedback({
      chatId: id,
      rating: selectedTags[0],
      comment: comment,
    }).then((res) => {
      if (res.code == 200) {
        setOpenRating((prev) => ({
          ...prev,
          [key]: false,
        }));
        setSelectedTags([]);
        setComment("");
        notification.success("Feedback", "Submit successfully!");
      } else {
        notification.error("Feedback", "Fail to submit!");
      }
    });
  };
  const genAssociatedQuestions = (question) => {
    setOpenConversations(true);
    setConversationsLoading(true);
    setConversationsItems([]);
    setQuestionsDisabled(false);
    
    generateAssociatedQuestions({ question, agent: cagent, question_type: "Association" })
      .then((res) => {
        if (res.code === 200 && res.data) {
          setConversationsItems(res.data);
        } else {
          setConversationsItems([]);
        }
      })
      .finally(() => {
        setConversationsLoading(false);
      });
  };

  const getInspirationEnabled = () => false;

  const onSubmit = useCallback(
    (nextContent) => {
      if (!nextContent) return;
      
      const now = new Date();
      const timeStr = now.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
      const displayName = isPromptMode && selectedPrompt ? selectedPrompt.name : cagent;
      const finalNextContent = `✨ Ask ${displayName} · ${timeStr}\n${nextContent}`;
      setMessageContent(finalNextContent);
      currentUserQuestionRef.current = finalNextContent;
      setMessages((prev) => [
        ...prev,
        {
          content: finalNextContent,
          role: "local",
          key: uniqueId(),
          _index: prev.length,
        },
        {
          role: "ai",
          key: uniqueId(),
          loading: true,
          _index: prev.length + 2,
          agent: displayName,
        },
      ]);
      
      if (isPromptMode && selectedPrompt) {
        // Prompt chat mode - same as agent mode
        onRequestFn({
          message: nextContent,
          eid,
          llm,
          sessionId,
          promptId: selectedPrompt.id,
          isPromptMode: true,
          chatHistory: [
            ...cloneDeep(origin_data).map((item) => {
              return {
                question: item.question_context,
                answer: item.answer_context,
                id: item.id || null,
                status: item.status || 1,
                step_responses: item.step_responses,
              };
            }),
            { question: finalNextContent, answer: "", status: 1, id: "" },
          ],
        });
      } else {
        // Agent chat mode
        const agentConfig = Model.agentMap.find(a => a.frontend === cagent);
        const usesMemoryHistory = agentConfig?.supportsHistory === false;
        const baseHistory = usesMemoryHistory
          ? memoryHistoryRef.current.map(h => ({ question: h.question, answer: h.answer, id: null, status: 1, step_responses: [] }))
          : cloneDeep(origin_data).map((item) => ({
              question: item.question_context,
              answer: item.answer_context,
              id: item.id || null,
              status: item.status || 1,
              step_responses: item.step_responses,
            }));
        onRequestFn({
          message: nextContent,
          eid,
          llm,
          sessionId,
          agent: cagent,
          mkrMode: cagent === '@mkr' ? mkrMode : undefined,
          chatHistory: [...baseHistory, { question: finalNextContent, answer: "", status: 1, id: "" }],
          _usesMemoryHistory: usesMemoryHistory,
          _currentQuestion: finalNextContent,
        });
      }
      
      if (getInspirationEnabled()) genAssociatedQuestions(nextContent);
      
      setContent("");
      setSenderKey(k => k + 1);
      
      setTimeout(() => {
        bubbleListRef.current?.scrollTo({
          key: 0,
          offset: bubbleListRef.current?.nativeElement?.scrollHeight,
        });
      }, 100);
    },
    [eid, cagent, llm, sessionId, origin_data, isPromptMode, selectedPrompt, mkrMode]
  );

  const onReloadFn = useSyncCallback(() => {
    const params = {
      eid,
      language,
      llm,
      sessionId,
      chatHistory: [
        ...cloneDeep(origin_data).map((item) => {
          return {
            question: item.question_context,
            answer: item.answer_context,
            id: item.id || null,
            status: item.status,
            step_responses: item.step_responses,
          };
        }),
        { question: messageContent, answer: "", status: 1, id: "" },
      ],
    };
    onRequestFn(params);
    setContent("");
    setMessageContent("");
  });

  const onCancel = () => {
    if (abortControllerRef.current) {
      abortControllerRef.current.abort();
    }
    setLoading(false);
    cancelRequest("post^/bai/search/chat");
  };

  const onAddConversation = () => {
    setOpenConversations(false);
    setShowExtras(false);
    setExtrasResetKey(k => k + 1);
    memoryHistoryRef.current = [];
    addSession({ eid }).then((res) => {
      if (res.code === 200) {
        searchChatListFn(res.data);
      }
    });
  };

  // ==================== Nodes ====================
  const highlightTimeoutRef = useRef(null);
  const highlightRequestRef = useRef(0);
  
  useEffect(() => {
    const addCopyButtons = () => {
      document.querySelectorAll('.code-copy-btn:not(.initialized)').forEach(btn => {
        btn.classList.add('initialized');
        btn.onclick = () => {
          const wrapper = btn.closest('.code-block-wrapper');
          const code = wrapper?.querySelector('code');
          if (code) {
            navigator.clipboard.writeText(code.textContent).then(() => {
              btn.innerHTML = '<i class="icon icon-check" style="color: #52c41a;"></i>';
              setTimeout(() => btn.innerHTML = '<i class="icon icon-copy"></i>', 2000);
            });
          }
        };
      });
    };
    
    const highlightCode = () => {
      // Prism highlighting is now done synchronously in the fence renderer
    };
    
    addCopyButtons();
    highlightCode();
    
    return () => {
      if (highlightTimeoutRef.current) {
        clearTimeout(highlightTimeoutRef.current);
      }
    };
  }, [messages, loading]);

  const renderMarkdown = (content, step_responses, agent, startTime) => {
    let actualContent = content || '';
    // 检查content是否已包含agent和时间信息
    const metaRegex = /^<div class="answer-meta">✨\s*(.+?)\s*·\s*([\d:]+)<\/div>\n/;
    const match = actualContent.match(metaRegex);
    
    let displayAgent = agent;
    let displayTime = null;
    
    if (match) {
      // 从content中提取已保存的信息
      displayAgent = match[1];
      displayTime = match[2];
      actualContent = actualContent.replace(metaRegex, '');
    } else if (startTime) {
      // 格式化开始时间
      const date = new Date(startTime);
      displayTime = date.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
    }

    // 提取 #VIZCRAFT_START...#VIZCRAFT_STOP 数据块
    const htmlStudioMarker = /#VIZCRAFT_START\s*([\s\S]*?)\s*#VIZCRAFT_STOP/;
    const htmlStudioMatch = actualContent.match(htmlStudioMarker);
    let htmlStudioConfig = null;
    if (htmlStudioMatch) {
      try {
        htmlStudioConfig = JSON.parse(htmlStudioMatch[1].trim());
      } catch (e) {
        console.warn('HtmlStudio: failed to parse config', e);
      }
      actualContent = actualContent.replace(htmlStudioMarker, '').trim();
    }
    
    return (
      <Typography style={{}}>
        {/* Agent和时间信息 */}
        {displayAgent && displayTime && (
          <div className={cx(styles.answerMeta)}>
            <span className="sparkle">✨</span>
            <span className="agent">{displayAgent}</span>
            <span>·</span>
            <span className={cx(styles.answerTime)}>{displayTime}</span>
          </div>
        )}
        {/* 思维链 */}
        <ThoughtChain
          size="small"
          items={step_responses.map((item) => {
            return {
              title: item.title,
              content: (
                <div
                  dangerouslySetInnerHTML={{
                    __html: md.render(item.content),
                  }}
                  className={cx(styles.mdTable, "md-table")}
                />
              ),
            };
          })}
        />
        <div
          dangerouslySetInnerHTML={{ __html: md.render(actualContent) }}
          className={cx(styles.mdTable, "md-table")}
          style={{ width: "100%" }}
        />
        {/* HTML Studio 内嵌播放器 */}
        {htmlStudioConfig && <HtmlStudio config={htmlStudioConfig} />}
      </Typography>
    );
  };
  // 角色展示 组件
  const bubbleRoles = (bubble) => {
    const {
      content,
      key,
      role,
      id,
      _index = uniqueId(),
      loading = false,
      step_responses = [],
      agent,
      startTime,
    } = bubble;
    
    // 提取用户消息的header
    const getUserMessageHeader = () => {
      if (role === 'local') {
        const lines = content.split('\n');
        if (lines.length >= 1 && lines[0].includes('✨')) {
          const text = lines[0];
          const sparkle = text.charAt(0); // 获取小星星
          const parts = text.slice(1).split('·'); // 分割 Ask agent/prompt 和时间
          return (
            <div className={cx(styles.userMessageMeta)}>
              <span className={cx(styles.userMessageSparkle)}>{sparkle}</span>
              <span>{parts[0]}</span>
              {parts.length > 1 && (
                <>
                  <span>·</span>
                  <span className="time-text">{parts[1]}</span>
                </>
              )}
            </div>
          );
        }
      }
      return null;
    };
    
    const bubbleParams = {
      ai: {
        messageRender: (content) => {
          return renderMarkdown(content, step_responses, agent, startTime);
        },
        loadingRender: () => (
          <div className={cx(styles.thinkingLoader)}>
            <span className={cx(styles.sparkleIcon)}>✨</span>
            <span className={cx(styles.thinkingText)}>Thinking...</span>
          </div>
        ),
        placement: "start",
        typing: false,
        styles: {
          content: {
            //borderRadius: 16,
            //backgroundColor: "#F8F8FF",
          },
        },
        footer: (
          <>
            <Space>
            {/* 最后一条回答 显示 reload */}
            {false && _index === items.length - 1 && (
              <Button
                color="default"
                variant="text"
                size="small"
                icon={<i className="icon icon-reload"></i>}
                title={t("genAi.reload")}
                onClick={(e) => {
                  e.stopPropagation();
                  setMessageContent(messages[_index - 1].content);
                  setOrigin_data((prev) => {
                    const updatedData = prev.map((item, index) => {
                      if (id && item.id === id) {
                        // 根据 id 匹配
                        return {
                          ...item,
                          status: 0,
                        };
                      } else if (
                        id &&
                        index > prev.findIndex((i) => i.id === id)
                      ) {
                        return {
                          ...item,
                          status: 0,
                        };
                      }
                      return item; // 返回未修改的项
                    });
                    return updatedData;
                  });
                  setMessages((prev) => {
                    const updatedMessages = [...prev];
                    updatedMessages[_index] = {
                      loading: true,
                      role: "ai",
                      _index: _index,
                    };
                    return updatedMessages;
                  });
                  // 执行编辑，重新获取
                  onReloadFn();
                }}
              />
            )}

            <Button
              color="default"
              variant="text"
              size="small"
              icon={
                <i
                  className={`icon ${copyLoading[key] ? "icon-check" : "icon-copy"
                    }`}
                ></i>
              }
              title={t("genAi.copy")}
              onClick={() => {
                Model.copyToClipboard(content);
                setCopyLoading((prev) => ({ ...prev, [key]: true }));
                setTimeout(() => {
                  setCopyLoading((prev) => ({ ...prev, [key]: false }));
                }, 1000);
              }}
            />

            <Popover
              title={t("genAi.userRating")}
              trigger="click"
              open={openRating[key]}
              onOpenChange={() => handleOpenChange(key)}
              content={
                <div
                  style={{
                    width: "480px",
                    paddingBottom: "5px",
                    marginTop: "20px",
                  }}
                >
                  {Model.ratingLevels.map((tag) => (
                    <Tag.CheckableTag
                      className="custom-tag"
                      key={tag}
                      checked={selectedTags.includes(tag)}
                      onChange={(checked) => handleChange(tag, checked)}
                    >
                      <div style={{ padding: "4px 20px" }}>{tag}</div>
                    </Tag.CheckableTag>
                  ))}
                  <TextArea
                    showCount
                    maxLength={1000}
                    placeholder={t("genAi.comments")}
                    value={comment}
                    onChange={(e) => {
                      setComment(e.target.value);
                    }}
                    style={{
                      height: 120,
                      resize: "none",
                      marginTop: "20px",
                      marginBottom: "25px",
                    }}
                  />
                  <div
                    style={{
                      justifyContent: "flex-end",
                      display: "flex",
                      gap: "10px",
                    }}
                  >
                    <Button
                      type="primary"
                      disabled={!selectedTags.length > 0}
                      onClick={() => handleSumbit(key, id)}
                    >
                      {t("submit")}
                    </Button>
                    <Button onClick={() => hide(key)}>{t("cancel")}</Button>
                  </div>
                </div>
              }
            >
              <Button
                color="default"
                variant="text"
                size="small"
                icon={<i className="icon icon-message-smiley"></i>}
                title={t("genAi.rating")}
              />
            </Popover>

            <Button
              color="default"
              variant="text"
              size="small"
              title="Excellent"
              onClick={() => {
                if (!id) {
                  notification.warning("Feedback", "Cannot rate: message not saved yet");
                  return;
                }
                feedback({ chatId: id, rating: 'Excellent', comment: '' }).then((res) => {
                  if (res.code == 200) {
                    setThumbRatings((prev) => ({ ...prev, [key]: 'up' }));
                    notification.success("Feedback", "Rated as Excellent!");
                  }
                });
              }}
            >
              <i className={`icon icon-ai-positive-feedback ${thumbRatings[key] === 'up' ? 'thumb-rated' : ''}`}></i>
            </Button>

            <Button
              color="default"
              variant="text"
              size="small"
              title="Poor"
              onClick={() => {
                if (!id) {
                  notification.warning("Feedback", "Cannot rate: message not saved yet");
                  return;
                }
                feedback({ chatId: id, rating: 'Poor', comment: '' }).then((res) => {
                  if (res.code == 200) {
                    setThumbRatings((prev) => ({ ...prev, [key]: 'down' }));
                    notification.success("Feedback", "Rated as Poor!");
                  }
                });
              }}
            >
              <i className={`icon icon-ai-negative-feedback ${thumbRatings[key] === 'down' ? 'thumb-rated' : ''}`}></i>
            </Button>
            
            <span style={{ marginLeft: '12px', fontSize: '13px', color: '#8c8c8c', fontStyle: 'italic' }}>
              Your feedback helps us improve!
            </span>
          </Space>
          </>
        ),
      },
      local: {
        placement: "end",
        variant: "shadow",
        header: getUserMessageHeader(),
        footer: (
          <Space>
            <Button
              color="default"
              variant="text"
              size="small"
              icon={
                <i
                  className={`icon ${copyLoading[key] ? "icon-check" : "icon-copy"
                    }`}
                ></i>
              }
              title={t("genAi.copy")}
              onClick={() => {
                const lines = content.split('\n');
                const contentToCopy = lines.length > 1 ? lines.slice(1).join('\n') : content;
                navigator.clipboard.writeText(contentToCopy).then(() => {
                  setCopyLoading((prev) => ({ ...prev, [key]: true }));
                  setTimeout(() => {
                    setCopyLoading((prev) => ({ ...prev, [key]: false }));
                  }, 1000);
                }).catch(err => {
                  console.error('Failed to copy:', err);
                });
              }}
            />
          </Space>
        ),
        messageRender: (content) => {
          const lines = content.split('\n');
          if (lines.length === 0) return <span className={cx(styles.userInputMessage)}>{content}</span>;
          // 如果第一行包含 ✨，则只显示后面的内容
          if (lines.length >= 1 && lines[0].includes('✨')) {
            // 如果只有一行（只有元数据），不显示内容
            if (lines.length === 1) {
              return null;
            }
            return (
              <span className={cx(styles.userInputMessage)}>
                {lines.slice(1).join('\n')}
              </span>
            );
          }
          return (
            <span className={cx(styles.userInputMessage)}>
              {content}
            </span>
          );
        },
      },
      file: {
        placement: "end",
        variant: "borderless",
        messageRender: (items) => (
          <Flex vertical gap="middle">
            {items.map((item) => (
              <Attachments.FileCard key={item.uid} item={item} />
            ))}
          </Flex>
        ),
      },
    };
    return bubbleParams[role];
  };
  // 当前展示消息记录
  const items = messages.map((data) => {
    return data;
  });
  const handleUpload = async () => {
    if (fileList.length === 0) {
      message.warning('Please select a file');
      return;
    }

    if (Model.supportsMultiUpload(cagent)) {
      if (fileList2.length === 0) {
        message.warning('Please select the second file');
        return;
      }
      const formData = new FormData();
      formData.append('file1', fileList[0]);
      formData.append('file2', fileList2[0]);
      setUploadProgress(0);
      try {
        await new Promise((resolve, reject) => {
          const xhr = new XMLHttpRequest();
          xhr.upload.onprogress = (e) => {
            if (e.lengthComputable) {
              setUploadProgress(Math.round((e.loaded / e.total) * 100));
            }
          };
          xhr.onload = () => {
            if (xhr.status >= 200 && xhr.status < 300) {
              const result = JSON.parse(xhr.responseText);
              message.success(`Upload successful: ${result.files.map(f => f.filename).join(', ')}`);
              setUploadModalVisible(false);
              setFileList([]);
              setFileList2([]);
              setUploadProgress(0);
              onSubmit(result.files.map(f => f.filename).join(', '));
              resolve();
            } else {
              reject(new Error(`Upload failed: ${xhr.status}`));
            }
          };
          xhr.onerror = () => reject(new Error('Network error'));
          xhr.open('POST', '/solu/upload_dcgm');
          xhr.send(formData);
        });
      } catch (error) {
        setUploadProgress(0);
        message.error(error.message);
      }
      return;
    }

    const formData = new FormData();
    formData.append('file', fileList[0]);
    
    try {
      const response = await fetch('/solu/upload', {
        method: 'POST',
        body: formData,
      });
      
      if (response.ok) {
        const result = await response.json();
        message.success(`Upload successful: ${result.filename}`);
        setUploadModalVisible(false);
        setFileList([]);
        
        // 自动发送文件名
        onSubmit(result.filename);
      } else {
        const errorText = await response.text();
        console.error('Upload failed:', errorText);
        message.error(`Upload failed: ${response.status}`);
      }
    } catch (error) {
      console.error('Upload error:', error);
      message.error(`Upload error: ${error.message}`);
    }
  };

  const uploadProps = {
    fileList,
    beforeUpload: (file) => {
      setFileList([file]);
      return false;
    },
    onRemove: () => {
      setFileList([]);
    },
  };

  // sender 输入框操作组件
  const actionsNode = (_, info) => {
    const { SendButton, LoadingButton } = info.components;
    return (
      <>
        <div className="badge-actions">
          {cagent === '@mkr' && (
            <Dropdown
              menu={{
                items: [
                  { key: 'Default', label: 'Default' },
                  { key: 'testConfigInquiry', label: 'Test Config Inquiry' },
                ],
                selectedKeys: [mkrMode],
                onClick: ({ key, domEvent }) => { domEvent.stopPropagation(); setMkrMode(key); },
              }}
              trigger={['click']}
              classNames={{ popup: { root: "mkr-mode-dropdown" } }}
            >
              <Button
                className="mindInsight"
                icon={<i className="icon icon-settings"></i>}
                style={{ border: 'none', background: 'transparent', boxShadow: 'none' }}
              >
                {mkrMode === 'testConfigInquiry' ? 'Test Config Inquiry' : mkrMode}
              </Button>
            </Dropdown>
          )}
        </div>
        <Space size="small">
          <i 
            className={cx('icon icon-attach', styles.uploadIcon, !Model.supportsFileUpload(cagent) && 'disabled')} 
            onClick={() => {
              if (Model.supportsFileUpload(cagent)) {
                setUploadModalVisible(true);
              } else {
                message.warning('This agent does not support file upload');
              }
            }}
            title={Model.supportsFileUpload(cagent) ? "Upload file" : "Upload not supported"}
          />
          <Divider type="vertical" className={cx(styles.actionDivider)} />
          {loading ? (
            <LoadingButton type="primary" onClick={onCancel} />
          ) : (
            <SendButton
              type="primary"
              icon={<i className="icon icon-map-navigation"></i>}
              disabled={false}
            />
          )}
        </Space>
      </>
    );
  };

  // 消息初始占位符
  const activeName = isPromptMode && selectedPrompt ? selectedPrompt.name : (backendAgentName || cagent);
  const hasSelection = isPromptMode ? !!selectedPrompt : (cagent !== 'None');

  const placeholderNode = useMemo(() => (
    <Welcome
      variant="borderless"
      className={cx(styles.placeholder, "welcomeId", "placeholderId")}
      title={t("genAi.welcome", { username })}
      description={
        hasSelection
          ? <span>I am <span className={cx(styles.agentNameHighlight)}>{activeName}</span>, how can I help you today?</span>
          : t("genAi.welcomeDescription")
      }
    />
  ), [hasSelection, activeName, username]);

  const [showExtras, setShowExtras] = useState(false);

  const [extrasResetKey, setExtrasResetKey] = useState(0);

  useEffect(() => {
    if (items.length === 0 && !isLoadingHistory) {
      const timer = setTimeout(() => setShowExtras(true), 600);
      return () => clearTimeout(timer);
    }
  }, [items.length, isLoadingHistory, extrasResetKey]);

  // 快捷入口卡片（仅在空对话时显示）
  const quickEntryBar = items.length === 0 && !isLoadingHistory && showExtras && (
    <div className={cx(styles.quickEntryBar)}>
      <div className={cx(styles.quickEntryCard)} onClick={() => agentSelectorRef.current?.openAgentModal()}>
        <RobotOutlined className={cx(styles.quickEntryIcon)} style={{ color: '#976cf4' }} />
        <div className={cx(styles.quickEntryLabel)} style={{ color: '#976cf4' }}>Agent</div>
      </div>
      <div className={cx(styles.quickEntryCard)} onClick={() => agentSelectorRef.current?.openPromptModal()}>
        <FileTextOutlined className={cx(styles.quickEntryIcon)} style={{ color: '#23969a' }} />
        <div className={cx(styles.quickEntryLabel)} style={{ color: '#23969a' }}>Prompt</div>
      </div>
      <div className={cx(styles.quickEntryCard)} onClick={() => onNavigateToTools?.()}>
        <ExperimentOutlined className={cx(styles.quickEntryIcon)} style={{ color: '#E75FA0' }} />
        <div className={cx(styles.quickEntryLabel)} style={{ color: '#E75FA0' }}>Tool</div>
      </div>
    </div>
  );

  const sendChat = (question) => {
    if (questionsDisabled) {
      return;
    }
    
    setQuestionsDisabled(true);
    if (getInspirationEnabled()) genAssociatedQuestions(question);
    
    const now = new Date();
    const timeStr = now.toLocaleTimeString('en-US', { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
    const displayName = isPromptMode && selectedPrompt ? selectedPrompt.name : cagent;
    const finalNextContent = `✨ Ask ${displayName} · ${timeStr}\n${question}`;
    currentUserQuestionRef.current = finalNextContent;
    setMessages((prev) => [
      ...prev,
      {
        content: finalNextContent,
        role: "local",
        key: uniqueId(),
        _index: prev.length,
      },
      {
        role: "ai",
        key: uniqueId(),
        loading: true,
        _index: prev.length + 2,
        agent: displayName,
      },
    ]);
    
    if (isPromptMode && selectedPrompt) {
      onRequestFn({
        message: question,
        eid,
        llm,
        sessionId,
        promptId: selectedPrompt.id,
        isPromptMode: true,
        chatHistory: [
          ...cloneDeep(origin_data).map((item) => {
            return {
              question: item.question_context,
              answer: item.answer_context,
              id: item.id || null,
              status: item.status || 1,
              step_responses: item.step_responses,
            };
          }),
          { question: finalNextContent, answer: "", status: 1, id: "" },
        ],
      });
    } else {
      const agentConfig2 = Model.agentMap.find(a => a.frontend === cagent);
      const usesMemoryHistory2 = agentConfig2?.supportsHistory === false;
      const baseHistory2 = usesMemoryHistory2
        ? memoryHistoryRef.current.map(h => ({ question: h.question, answer: h.answer, id: null, status: 1, step_responses: [] }))
        : cloneDeep(origin_data).map((item) => ({
            question: item.question_context,
            answer: item.answer_context,
            id: item.id || null,
            status: item.status || 1,
            step_responses: item.step_responses,
          }));
      onRequestFn({
        message: question,
        eid,
        llm,
        sessionId,
        agent: cagent,
        mkrMode: cagent === '@mkr' ? mkrMode : undefined,
        chatHistory: [...baseHistory2, { question: finalNextContent, answer: "", status: 1, id: "" }],
        _usesMemoryHistory: usesMemoryHistory2,
        _currentQuestion: finalNextContent,
      });
    }
    
    setTimeout(() => {
      bubbleListRef.current?.scrollTo({
        key: 0,
        offset: bubbleListRef.current?.nativeElement?.scrollHeight,
      });
    }, 100);
  };

  useImperativeHandle(ref, () => ({
    handleJumpFromRecords: (sessionId) => {
      setSessionId(sessionId);
      searchChatListFn(sessionId);
    },
    addConversation: () => {
      onAddConversation();
    },
    chooseAgent: (agent) => {
      setContent("");
      const agentWithAt = agent.startsWith('@') ? agent : '@' + agent;
      memoryHistoryRef.current = [];
      addSession({ eid }).then((res) => {
        if (res.code === 200) {
          setSessionId(res.data);
          setMessages([]);
          setOrigin_data([]);
        }
      });
      setCagent(agentWithAt);
      setSelectedPrompt(null);
      setIsPromptMode(false);
    },
    choosePrompt: (prompt) => {
      setContent("");
      memoryHistoryRef.current = [];
      addSession({ eid }).then((res) => {
        if (res.code === 200) {
          setSessionId(res.data);
          setMessages([]);
          setOrigin_data([]);
        }
      });
      setSelectedPrompt(prompt);
      setCagent('None');
      setIsPromptMode(true);
      setLlm(Model.getDefaultLlm('ericAI'));
    },
    getLlmProps: () => ({
      llm,
      onLlmChange: setLlm,
      agentInterface: Model.getPromptOrAgentInterface(cagent, isPromptMode),
    }),
  }), [llm, cagent, isPromptMode]);

  // ==================== Render =================
  return (
    <>
      <Modal
        title="Upload File"
        open={uploadModalVisible}
        onOk={handleUpload}
        onCancel={() => {
          setUploadModalVisible(false);
          setFileList([]);
          setFileList2([]);
          setUploadProgress(0);
        }}
        okText="Upload"
        cancelText="Cancel"
        okButtonProps={{ className: cx(styles.uploadButton), disabled: uploadProgress > 0 && uploadProgress < 100 }}
      >
        {Model.supportsMultiUpload(cagent) ? (
          <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
            <div>
              <div style={{ marginBottom: 6, fontWeight: 500 }}>File 1 (DCGM package)</div>
              <Upload
                fileList={fileList}
                beforeUpload={(file) => { setFileList([file]); return false; }}
                onRemove={() => setFileList([])}
              >
                <Button icon={<i className='icon icon-upload'></i>}>Select File 1</Button>
              </Upload>
            </div>
            <div>
              <div style={{ marginBottom: 6, fontWeight: 500 }}>File 2 (DCGM package)</div>
              <Upload
                fileList={fileList2}
                beforeUpload={(file) => { setFileList2([file]); return false; }}
                onRemove={() => setFileList2([])}
              >
                <Button icon={<i className='icon icon-upload'></i>}>Select File 2</Button>
              </Upload>
            </div>
            {uploadProgress > 0 && (
              <Progress percent={uploadProgress} status={uploadProgress < 100 ? 'active' : 'success'} />
            )}
          </div>
        ) : (
          <Upload {...uploadProps}>
            <Button icon={<i className='icon icon-upload'></i>}>Select File</Button>
          </Upload>
        )}
      </Modal>
      <MultiPanelTile
      className={cx(styles.genAiPanel, "genAiPanelId")}
      title=""
      subtitle=""
      leftPanelWidth={0}
      leftPanelOpen={false}
      rightPanel={
        <Panel
          title={
            <>
              <i className="icon icon-ai-search"></i>
              <span style={{
                marginLeft: "10px",
                fontFamily: "'Inter', 'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif",
                fontWeight: "400"
              }}>
                {t("genAi.mindInsights")}
              </span>
            </>
          }
          onClose={() => {
            setOpenConversations(false);
          }}
        >
          <Spin spinning={conversationsLoading} indicator={<Loading className={cx(styles.loading, "loadingId")}/>}>
            <div className={cx(styles.mindmap, "mindmapId")}>
              {conversationsItems.map((item) => (
                <div key={item.title}>
                  <div
                    className={`mindmap-item mindmap-item-level1 ${questionsDisabled ? 'disabled' : ''}`}
                    onClick={() => sendChat(item.title)}
                    style={{ 
                      opacity: questionsDisabled ? 0.5 : 1,
                      cursor: questionsDisabled ? 'not-allowed' : 'pointer'
                    }}
                  >
                    <div className="mindmap-item-text" title={item.title}>
                      {" "}
                      {item.title}{" "}
                    </div>
                    <i className="mindmap-item-icon icon icon-message-contact-us"></i>
                  </div>
                  {item.content.map((item1) => (
                    <div
                      className={`mindmap-item mindmap-item-level2 ${questionsDisabled ? 'disabled' : ''}`}
                      key={item1.text}
                      onClick={() => sendChat(item1.text)}
                      style={{ 
                        opacity: questionsDisabled ? 0.5 : 1,
                        cursor: questionsDisabled ? 'not-allowed' : 'pointer'
                      }}
                    >
                      <div className="mindmap-item-text" title={item1.text}>
                        {item1.text}{" "}
                      </div>
                      <i className="mindmap-item-icon icon icon-message-contact-us"></i>
                    </div>
                  ))}
                </div>
              ))}
            </div>
          </Spin>
        </Panel>
      }
      rightPanelOpen={openConversations}
    >
      <div className={cx(styles.layout, "layoutId")}>
        <div style={{ display: 'none' }}>
          <AgentSelector
            ref={agentSelectorRef}
            agents={agents}
            prompts={prompts || []}
            selectedAgent={cagent}
            selectedPrompt={selectedPrompt}
            onAgentChange={(agent) => {
              setCagent(agent);
              setSelectedPrompt(null);
              setIsPromptMode(false);
              memoryHistoryRef.current = [];
            }}
            onPromptChange={(prompt) => {
              setSelectedPrompt(prompt);
              setCagent('None');
              setIsPromptMode(true);
              setLlm(Model.getDefaultLlm('ericAI'));
            }}
            backendAgentName={backendAgentName}
          />
        </div>
        <div style={{ position: 'absolute', top: -5, left: '50%', transform: 'translateX(-50%)', width: '63vw', zIndex: 10, display: 'flex', justifyContent: 'flex-start', paddingLeft: 8, pointerEvents: 'none', opacity: items.length > 0 || showExtras ? 1 : 0, transition: items.length === 0 && showExtras ? 'opacity 0.3s ease' : 'none' }} className={cx(styles.llmSelectorBar)}>
          <div style={{ pointerEvents: 'auto' }}>
            <LlmSelector
              agentInterface={Model.getPromptOrAgentInterface(cagent, isPromptMode)}
              selectedLlm={llm}
              onLlmChange={setLlm}
              borderless
            />
          </div>
        </div>
        <div
          className={cx(styles.chat, "chatId", items.length === 0 && "chat-empty")}
          style={{ margin: '0 auto' }}
        >
          {/* 🌟 消息列表 */}
          {!isLoadingHistory && (
            <>
              <Bubble.List
                items={
                  items.length > 0
                    ? items
                    : [
                      {
                        key: `placeholder-${activeName}`,
                        content: placeholderNode,
                        variant: "borderless",
                      },
                    ]
                }
                roles={bubbleRoles}
                className={cx(styles.messages, "messagesId")}
                ref={bubbleListRef}
              />
            </>
          )}
          {/* New Conversation */}
          {items.length > 0 && (
            <div className={cx(styles.newChatPrompts, "newChatPromptsId")} style={{ position: 'relative' }}>
              {/* Scroll to bottom button */}
              {showScrollButton && (
                <div
                  style={{
                    position: 'absolute',
                    bottom: 'calc(100% + 10px)',
                    left: '50%',
                    transform: 'translateX(-50%)',
                    zIndex: 1000,
                  }}
                >
                  <div
                    onClick={() => {
                      userScrolledUpRef.current = false;
                      bubbleListRef.current?.scrollTo({
                        key: 0,
                        offset: bubbleListRef.current?.nativeElement?.scrollHeight,
                      });
                    }}
                    onMouseEnter={(e) => {
                      e.currentTarget.classList.add('hovered');
                      const icon = e.currentTarget.querySelector('.icon');
                      if (icon) { icon.style.color = '#10b981'; icon.style.fontSize = '16px'; }
                    }}
                    onMouseLeave={(e) => {
                      e.currentTarget.classList.remove('hovered');
                      const icon = e.currentTarget.querySelector('.icon');
                      if (icon) { icon.style.color = '#878787'; icon.style.fontSize = '15px'; }
                    }}
                    style={{
                      width: '28px',
                      height: '28px',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      borderRadius: '50%',
                      cursor: 'pointer',
                      backgroundColor: 'transparent',
                      border: 'none',
                      boxShadow: '0 4px 12px rgba(0,0,0,0.15)',
                      position: 'relative',
                    }}
                    className={cx(styles.scrollToBottomBtn)}
                  >
                    <i className="icon icon-arrow-down" style={{ fontSize: '15px', color: '#878787', transition: 'transform 0.2s, color 0.2s' }}></i>
                  </div>
                </div>
              )}
              <Button
                icon={<i className="icon icon-ai-search"></i>}
                onClick={onAddConversation}
                disabled={loading}
              >
                {t("genAi.newConversation")}
              </Button>
            </div>
          )}

          {/* 🌟 输入框 */}
          {!isLoadingHistory && (
            <Suggestion
              items={suggestions}
              onSelect={(itemVal) => {
                setCagent(itemVal)
                setContent((prev) => {
                  // 从数组构建正则表达式
                  const agentRegex = new RegExp(`(${Model.agentPool.join('|')})(\\s|$)`, 'g');

                  const processedStr = prev
                    .slice(0, atIndex) + prev.slice(atIndex + 1)
                      .replace(agentRegex, "")
                      .trim();
                  return processedStr ? `${itemVal} ${processedStr}` : `${itemVal} `;
                });
              }}
            >
              {({ onTrigger, onKeyDown }) => {
                return (
                  <Sender
                    key={senderKey}
                    ref={senderRef}
                    value={content}
                    onSubmit={onSubmit}
                    onCancel={onCancel}
                    /* submitType="shiftEnter" */
                    placeholder={cagent === '@mkr' && mkrMode === 'testConfigInquiry' ? 'Please inquiry with solution package number e.g., SPxxxx or MRxxxx' : t("genAi.shiftEnterTip")}
                    onChange={(value) => {
                      // 输入时滚动到底部
                      bubbleListRef.current?.scrollTo({
                        key: 0,
                        offset:
                          bubbleListRef.current?.nativeElement?.scrollHeight,
                      });
                      // 保证@触发
                      if (showTrigger) {
                        onTrigger();
                      } else {
                        onTrigger(false);
                      }
                      setContent(value);
                    }}
                    onKeyDown={(e) => {
                      // 保证是点击@触发
                      if (e?.key === "@") {
                        setAtIndex(e.target?.selectionStart); // 更新状态为光标位置
                        setShowTrigger(true);
                      } else {
                        setShowTrigger(false);
                      }
                      onKeyDown(e);
                    }}
                    loading={loading}
                    className={cx(styles.sender, "senderId")}
                    actions={actionsNode}
                  />
                );
              }}
            </Suggestion>
          )}
          {quickEntryBar}

        </div>
      </div>
    </MultiPanelTile>
    </>
  );
});
export default Search;
