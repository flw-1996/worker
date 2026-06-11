import { useState, useRef, useEffect, useCallback } from 'react';
import { UserOutlined, RobotOutlined, DeleteOutlined, CodeOutlined, MessageOutlined } from '@ant-design/icons';
import { Modal, Input, Select } from 'antd';
import { useTranslation } from 'react-i18next';
import { useCommonStore } from '#/useCommonStore';
import { luminaLlmList } from '@/views/home/components/Search/model';
import useStyles from './style';

// ── PlantUML encode (deflate-free, uses text encoding) ──
const plantumlEncode = (text) => {
  const chars = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_';
  const encode6bit = (d) => {
    let r = '';
    for (let i = 0; i < d.length; i += 3) {
      const b0 = d[i], b1 = d[i + 1] ?? 0, b2 = d[i + 2] ?? 0;
      r += chars[b0 >> 2];
      r += chars[((b0 & 3) << 4) | (b1 >> 4)];
      r += chars[((b1 & 0xf) << 2) | (b2 >> 6)];
      r += chars[b2 & 0x3f];
    }
    return r;
  };
  try {
    const data = new TextEncoder().encode(text);
    // Use DecompressionStream's inverse if available, else raw encode
    const deflated = deflateRaw(data);
    return encode6bit(deflated);
  } catch { return null; }
};

// Minimal deflate raw (store-only for reliability without pako)
function deflateRaw(data) {
  // Use pako-like raw deflate via compression stream if available
  // Fallback: use ~hex encoding which plantuml.com also supports
  // Actually, use the simpler hex encoding path
  const result = [];
  let i = 0;
  while (i < data.length) {
    const blockSize = Math.min(65535, data.length - i);
    const isFinal = (i + blockSize >= data.length) ? 1 : 0;
    result.push(isFinal);
    result.push(blockSize & 0xff, (blockSize >> 8) & 0xff);
    result.push((~blockSize) & 0xff, ((~blockSize) >> 8) & 0xff);
    for (let j = 0; j < blockSize; j++) result.push(data[i + j]);
    i += blockSize;
  }
  return new Uint8Array(result);
}

const getPlantUMLUrl = (code) => {
  const encoded = plantumlEncode(code);
  return encoded ? `https://www.plantuml.com/plantuml/png/${encoded}` : null;
};

// ── Markdown renderer ──
function renderMarkdown(text, t) {
  text = text.trimStart();
  const blocks = [];
  text = text.replace(/```(\w*)\n?([\s\S]*?)```/g, (_, lang, code) => {
    const esc = code.replace(/</g, '&lt;').replace(/>/g, '&gt;');
    const label = lang ? lang.toUpperCase() : 'CODE';
    blocks.push(`<div class="code-block"><div class="code-header"><span>${label}</span><button class="copy-code-btn" data-action="copy"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg></button></div><pre><code>${esc}</code></pre></div>`);
    return `\x00BLOCK${blocks.length - 1}\x00`;
  });
  text = text
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/\n{2,}/g, '<br><br>')
    .replace(/\n/g, '<br>');
  text = text.replace(/\x00BLOCK(\d+)\x00/g, (_, i) => blocks[i]);
  return text;
}

export default function PlantUMLPage({ visible }) {
  const { styles, cx } = useStyles();
  const { eid } = useCommonStore();
  const { t } = useTranslation();

  if (eid?.toLowerCase() !== 'eeeeeee') {
    return (
      <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%', width: '100%', flexDirection: 'column', gap: 16 }}>
        <span style={{ color: '#f85149', fontSize: 18, fontWeight: 500 }}>⛔ Permission Denied</span>
        <span style={{ color: '#8b949e', fontSize: 14 }}>Your account does not have access to this feature.</span>
      </div>
    );
  }

  const [messages, setMessages] = useState(() => { try { return JSON.parse(localStorage.getItem('plantuml_messages')) || []; } catch { return []; } });
  const [chatHistory, setChatHistory] = useState(() => { try { return JSON.parse(localStorage.getItem('plantuml_chatHistory')) || []; } catch { return []; } });
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [code, setCode] = useState(() => localStorage.getItem('plantuml_code') || '');
  const [diagramUrl, setDiagramUrl] = useState(() => localStorage.getItem('plantuml_diagramUrl') || null);
  const [status, setStatus] = useState({ text: t('genAi.plantumlPage.ready'), type: '' });
  const [renderDone, setRenderDone] = useState(false);
  const [copyDone, setCopyDone] = useState(false);
  const [codeCollapsed, setCodeCollapsed] = useState(false);
  const [chatWidth, setChatWidth] = useState(420);
  const [editorMode, setEditorMode] = useState(false);
  const [llm, setLlm] = useState('claude-sonnet-4.6');

  const messagesRef = useRef(null);
  const inputRef = useRef(null);
  const resizeRef = useRef(null);
  const chatPanelRef = useRef(null);
  const abortRef = useRef(null);

  const scrollToBottom = useCallback(() => {
    if (messagesRef.current) messagesRef.current.scrollTop = messagesRef.current.scrollHeight;
  }, []);

  useEffect(() => { try { localStorage.setItem('plantuml_messages', JSON.stringify(messages)); } catch {} }, [messages]);
  useEffect(() => { try { localStorage.setItem('plantuml_chatHistory', JSON.stringify(chatHistory)); } catch {} }, [chatHistory]);
  useEffect(() => { try { localStorage.setItem('plantuml_code', code); } catch {} }, [code]);
  useEffect(() => { try { localStorage.setItem('plantuml_diagramUrl', diagramUrl || ''); } catch {} }, [diagramUrl]);

  // ── Resize ──
  useEffect(() => {
    let isResizing = false;
    const handle = resizeRef.current;
    if (!handle) return;
    const onDown = (e) => { isResizing = true; handle.classList.add('active'); document.body.style.cursor = 'col-resize'; document.body.style.userSelect = 'none'; e.preventDefault(); };
    const onMove = (e) => { if (!isResizing) return; const w = Math.min(Math.max(e.clientX - (chatPanelRef.current?.getBoundingClientRect().left || 0), window.innerWidth * 0.3), window.innerWidth * 0.5); setChatWidth(w); };
    const onUp = () => { if (isResizing) { isResizing = false; handle.classList.remove('active'); document.body.style.cursor = ''; document.body.style.userSelect = ''; } };
    handle.addEventListener('mousedown', onDown);
    document.addEventListener('mousemove', onMove);
    document.addEventListener('mouseup', onUp);
    return () => { handle.removeEventListener('mousedown', onDown); document.removeEventListener('mousemove', onMove); document.removeEventListener('mouseup', onUp); };
  }, []);

  // ── Render diagram ──
  const renderDiagram = useCallback((plantCode) => {
    const c = (plantCode || code).trim();
    if (!c) return;
    setStatus({ text: t('genAi.plantumlPage.rendering'), type: '' });
    const url = getPlantUMLUrl(c);
    if (!url) { setStatus({ text: t('genAi.plantumlPage.encodeFail'), type: 'err' }); return; }
    const img = new Image();
    img.onload = () => { setDiagramUrl(url); setStatus({ text: t('genAi.plantumlPage.renderOk'), type: 'ok' }); };
    img.onerror = () => setStatus({ text: t('genAi.plantumlPage.renderFail'), type: 'err' });
    img.src = url;
  }, [code, t]);

  // ── Send message ──
  const sendMessage = useCallback(async () => {
    const text = input.trim();
    if (!text || loading) return;
    setInput('');
    setLoading(true);

    const userMsg = { role: 'user', content: text };
    const aiMsg = { role: 'ai', content: '', loading: true };
    setMessages(prev => [...prev, userMsg, aiMsg]);
    setChatHistory(prev => [...prev, { role: 'user', content: text, question: text, status: 1 }]);

    try {
      const history = [...chatHistory, { role: 'user', content: text, question: text, status: 1 }];
      const res = await fetch('/solu/stream/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ eid: eid || 'plantuml-web', agent: '@plantuml', chatHistory: history.slice(-20), sessionId: null, llm }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const reader = res.body.getReader();
      const decoder = new TextDecoder();
      let fullText = '';
      while (true) {
        const { done, value } = await reader.read();
        if (done) break;
        fullText += decoder.decode(value, { stream: true });
        setMessages(prev => { const u = [...prev]; u[u.length - 1] = { role: 'ai', content: fullText, loading: false }; return u; });
      }
      setChatHistory(prev => [...prev, { role: 'assistant', content: fullText, answer: fullText, status: 1 }]);
      if (!fullText.trim() || (/TIMEOUT/.test(fullText) && !/@startuml/.test(fullText))) {
        setMessages(prev => { const u = [...prev]; u[u.length - 1] = { role: 'ai', content: `⏱️ ${tp('timeout')}`, loading: false }; return u; });
      } else {
        const extracted = fullText.match(/@start\w+[\s\S]*?@end\w+/);
        if (extracted) {
          let currentCode = extracted[0];
          setCode(currentCode);
          renderDiagram(currentCode);
          // Auto-validate loop: keep checking and fixing until no error (max 3 attempts)
          let fixHistory = [...chatHistory, { role: 'assistant', content: fullText, answer: fullText, status: 1 }];
          for (let attempt = 0; attempt < 5; attempt++) {
            try {
              const encoded = plantumlEncode(currentCode);
              const checkRes = await fetch(`https://www.plantuml.com/plantuml/txt/${encoded}`);
              const checkText = await checkRes.text();
              if (!checkText || !(/Syntax Error/i.test(checkText) || /\[From string \(line/i.test(checkText) || /Error/i.test(checkText))) break;
              const fixMsg = `The PlantUML code has a syntax error (attempt ${attempt + 1}). Validation output:\n${checkText}\n\nCode:\n\`\`\`\n${currentCode}\n\`\`\`\n\nPlease fix the syntax error and output corrected PlantUML code.`;
              fixHistory = [...fixHistory, { role: 'user', content: fixMsg, question: fixMsg, status: 1 }];
              setMessages(prev => [...prev, { role: 'ai', content: '', loading: true }]);
              const fixRes = await fetch('/solu/stream/chat', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ eid: eid || 'plantuml-web', agent: '@plantuml', chatHistory: fixHistory.slice(-20), sessionId: null, llm }) });
              if (!fixRes.ok) break;
              const fixReader = fixRes.body.getReader();
              let fixFull = '';
              while (true) { const { done, value } = await fixReader.read(); if (done) break; fixFull += decoder.decode(value, { stream: true }); setMessages(prev => { const u = [...prev]; u[u.length - 1] = { role: 'ai', content: fixFull, loading: false }; return u; }); }
              fixHistory = [...fixHistory, { role: 'assistant', content: fixFull, answer: fixFull, status: 1 }];
              setChatHistory(fixHistory);
              const fixExtracted = fixFull.match(/@start\w+[\s\S]*?@end\w+/);
              if (!fixExtracted) break;
              currentCode = fixExtracted[0];
              setCode(currentCode);
              renderDiagram(currentCode);
            } catch { break; }
          }
        }
      }
    } catch (err) {
      setMessages(prev => { const u = [...prev]; u[u.length - 1] = { role: 'ai', content: `❌ ${t('genAi.plantumlPage.reqFail')}: ${err.message}`, loading: false }; return u; });
    } finally {
      setLoading(false);
    }
  }, [input, loading, chatHistory, eid, t, renderDiagram]);

  useEffect(() => { scrollToBottom(); }, [messages, scrollToBottom]);

  // ── Auto-resize input ──
  const handleInputChange = (e) => {
    setInput(e.target.value);
    const el = e.target;
    el.style.height = 'auto';
    el.style.height = Math.max(Math.min(el.scrollHeight, 120), 40) + 'px';
  };

  // ── Code auto-render ──
  useEffect(() => {
    if (!/@start\w+/.test(code)) return;
    const timer = setTimeout(() => renderDiagram(code), 200);
    return () => clearTimeout(timer);
  }, [code]);

  // ── Bubble click handler (copy/use code) ──
  const handleBubbleClick = (e) => {
    const btn = e.target.closest('[data-action]');
    if (!btn) return;
    if (btn.dataset.action === 'copy') {
      const block = btn.closest('.code-block');
      const codeText = block?.querySelector('code')?.textContent;
      if (codeText) { navigator.clipboard.writeText(codeText); btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#52c41a" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>'; setTimeout(() => { btn.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>'; }, 1500); }
    }
  };

  const handleClear = () => { Modal.confirm({ title: tp('clearChat'), content: tp('clearConfirm'), okText: tp('clearBtn'), okButtonProps: { danger: true }, onOk: () => { setMessages([]); setChatHistory([]); setCode(''); setDiagramUrl(null); } }); };

  const tp = (key) => t(`genAi.plantumlPage.${key}`);

  return (
    <div className={styles.page} style={{ display: visible ? 'flex' : 'none' }}>
      {/* Header */}
      <div className={styles.header}>
        <div className={styles.headerLeft}>
          <span className={styles.headerTitle}>PlantUML Studio</span>
          <span className={styles.headerBadge}>AI</span>
        </div>
        <div className={styles.headerRight}>
          <Select value={llm} onChange={setLlm} size="small" style={{ width: 160 }} options={luminaLlmList} variant="borderless" />
          <button className={styles.iconBtn} onClick={handleClear} title={tp('clearChat')}>
            <DeleteOutlined style={{ fontSize: 14 }} /> {tp('clearBtn')}
          </button>
        </div>
      </div>

      <div className={styles.main}>
        {/* Chat Panel */}
        <div className={styles.chatPanel} ref={chatPanelRef} style={{ width: chatWidth }}>
          <div className={styles.panelHeader}>
            <div className={styles.panelHeaderLeft}>
              <span className={styles.liveDot} />
              <span>{editorMode ? tp('code') : tp('conversation')}</span>
            </div>
            <button className={styles.iconBtn} onClick={() => setEditorMode(!editorMode)} title={editorMode ? tp('conversation') : tp('code')} style={{ width: 26, height: 26, borderRadius: 6, border: 'none' }}>
              {editorMode ? <MessageOutlined style={{ fontSize: 12 }} /> : <CodeOutlined style={{ fontSize: 12 }} />}
            </button>
          </div>

          {editorMode ? (
            <textarea
              className={styles.fullEditor}
              value={code}
              onChange={e => setCode(e.target.value)}
              spellCheck={false}
              placeholder="@startuml&#10;...&#10;@enduml"
            />
          ) : (
          <>
          <div className={styles.messages} ref={messagesRef} onClick={handleBubbleClick}>
            {messages.map((msg, i) => (
              <div key={i} className={cx(styles.msgRow, msg.role === 'user' ? styles.msgRowUser : styles.msgRowAi)}>
                {msg.role === 'ai' && <div className={cx(styles.avatar, styles.aiAvatar)}><RobotOutlined style={{ fontSize: 14 }} /></div>}
                {msg.loading ? (
                  <div className={styles.loadingBubble}><span /><span /><span /></div>
                ) : (
                  <div className={cx(styles.bubble, msg.role === 'user' ? styles.userBubble : styles.aiBubble)}
                    dangerouslySetInnerHTML={msg.role === 'ai' ? { __html: renderMarkdown(msg.content, t) } : undefined}>
                    {msg.role === 'user' ? msg.content : undefined}
                  </div>
                )}
                {msg.role === 'user' && <div className={cx(styles.avatar, styles.userAvatar)}><UserOutlined style={{ fontSize: 14 }} /></div>}
              </div>
            ))}
          </div>

          <div className={styles.inputArea}>
            <div className={styles.inputBox}>
              <textarea
                ref={inputRef}
                rows={1}
                value={input}
                onChange={handleInputChange}
                onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(); } }}
                placeholder={tp('inputPlaceholder')}
                disabled={loading}
              />
            </div>
            <button className={styles.sendBtn} onClick={sendMessage} disabled={loading || !input.trim()} title={tp('send')}>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" style={{ transform: 'rotate(-45deg)' }}><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>
            </button>
          </div>
          </>
          )}
        </div>

        {/* Resize Handle */}
        <div className={styles.resizeHandle} ref={resizeRef} />

        {/* Preview Panel */}
        <div className={styles.previewPanel}>
          <div className={styles.previewToolbar}>
            <div className={styles.toolbarLeft}>
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/></svg>
              <span>{tp('preview')}</span>
            </div>
            <div className={styles.toolbarRight}>
              <div className={styles.toolbarBtnGroup}>
                <button className={cx(styles.smBtn, styles.renderBtn)} onClick={() => { renderDiagram(); setRenderDone(true); setTimeout(() => setRenderDone(false), 1000); }}><span style={{ position: 'relative' }}><span style={renderDone ? { visibility: 'hidden' } : undefined}>{tp('renderBtn')}</span>{renderDone && <span style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>✓</span>}</span></button>
                <button className={cx(styles.smBtn, styles.copyBtn)} onClick={async () => { if (!diagramUrl) return; setCopyDone(true); setTimeout(() => setCopyDone(false), 1000); try { const res = await fetch(diagramUrl); const blob = await res.blob(); await navigator.clipboard.write([new ClipboardItem({ 'image/png': blob })]); } catch(e) { console.error('Copy failed:', e); } }}><span style={{ position: 'relative' }}><span style={copyDone ? { visibility: 'hidden' } : undefined}>{tp('copyCode')}</span>{copyDone && <span style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>✓</span>}</span></button>
                <button className={cx(styles.smBtn, styles.downloadBtn)} onClick={() => { if (!diagramUrl) return; let fileName = 'diagram'; let fmt = 'png'; Modal.confirm({ title: tp('download'), content: <div style={{ display: 'flex', gap: 8 }}><Input defaultValue={fileName} placeholder="File name" onChange={e => { fileName = e.target.value; }} style={{ flex: 1 }} /><Select defaultValue="png" options={[{ value: 'svg', label: 'SVG' }, { value: 'png', label: 'PNG' }, { value: 'txt', label: 'TXT' }]} onChange={v => { fmt = v; }} style={{ width: 80 }} /></div>, okText: tp('download'), onOk: async () => { const url = diagramUrl.replace('/png/', `/${fmt}/`); const res = await fetch(url); const blob = await res.blob(); const blobUrl = URL.createObjectURL(blob); const a = document.createElement('a'); a.href = blobUrl; a.download = `${fileName.trim() || 'diagram'}.${fmt}`; a.click(); URL.revokeObjectURL(blobUrl); } }); }}>{tp('download')}</button>
              </div>
            </div>
          </div>

          <div className={styles.diagramView}>
            {diagramUrl ? <img src={diagramUrl} alt="PlantUML Diagram" /> : (
              <div className={styles.emptyState}>
                <div className={styles.emptyIcon}>⬡</div>
                <p dangerouslySetInnerHTML={{ __html: tp('emptyDesc') }} />
              </div>
            )}
          </div>

        </div>
      </div>
    </div>
  );
}
