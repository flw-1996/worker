import{y as Fe,r as s,a_ as Ze,a$ as et,j as t,S as Oe,A as ue,J as se,b0 as ct,b1 as dt,Z as pt,b2 as ut,u as mt,F as oe,aN as tt,aA as nt,aw as ft,b3 as xt,aD as gt,Y as De,at as rt,b4 as Ce,b5 as he,b6 as ht,b7 as bt,b8 as yt,aJ as wt,b9 as St,B as He,G as Ue,t as vt,an as $t,aC as Ke,ba as kt,bb as Et,aI as Tt,aP as Rt,aQ as _t,bc as Ct}from"./vendor-PZX2tW2U.js";import{C as It,D as Bt}from"./bai-DMGpYjii.js";import{g as je}from"./index-Bw2v1sdw.js";const Ie=[{label:"claude-opus-4.6",value:"claude-opus-4.6",maxTokens:1e6},{label:"claude-sonnet-4.6",value:"claude-sonnet-4.6",maxTokens:1e6,default:!0}],$e=[{label:"claude-sonnet-4.6",value:"claude-sonnet-4.6",maxTokens:1e6,default:!0},{label:"claude-sonnet-4.5",value:"claude-sonnet-4.5",maxTokens:2e5},{label:"claude-haiku-4.5",value:"claude-haiku-4.5",maxTokens:2e5},{label:"claude-opus-4.5",value:"claude-opus-4.5",maxTokens:2e5},{label:"claude-opus-4.6",value:"claude-opus-4.6",maxTokens:1e6},{label:"MiniMax M2.5",value:"minimax-m2.5",maxTokens:2e5},{label:"Qwen3 Coder Next",value:"qwen3-coder-next",maxTokens:256e3}],ot=[{label:"zai-org/GLM-5.1-FP8",value:"zai-org/GLM-5.1-FP8",maxTokens:196608},{label:"deepseek-ai/DeepSeek-V3.2",value:"deepseek-ai/DeepSeek-V3.2",maxTokens:128e3},{label:"Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8",value:"Qwen/Qwen3-Coder-480B-A35B-Instruct-FP8",maxTokens:204800},{label:"openai/gpt-oss-120b",value:"openai/gpt-oss-120b",maxTokens:131072},{label:"Qwen/Qwen3-32B",value:"Qwen/Qwen3-32B",maxTokens:32768},{label:"tag:coding",value:"tag:coding",maxTokens:204800},{label:"tag:coding+fast",value:"tag:coding+fast",maxTokens:204800,default:!0}],tn=["@cat","@capacity","@capws","@mum","@ppt","@3gpp","@radio"],nn=["Perfect","Excellent","Good","Fair","Poor"],ke=[{frontend:"@mum",backend:"Mum Agent",interface:"ericAI"},{frontend:"@3gpp",backend:"3GPP Agent",interface:"ericAI"},{frontend:"@mkr",backend:"MKR Agent",interface:"ericAI"},{frontend:"@trg",backend:"TRG Agent",interface:"kirocli",supportsUpload:!0,supportsHistory:!1},{frontend:"@mcg",backend:"MCG Agent",interface:"kirocli",default:!0},{frontend:"@moshell-coder",backend:"Moshell Coder",interface:"kirocli",xtermOnly:!0,dbKeyword:"mcg-coder"},{frontend:"@mia",backend:"MIA Agent",interface:"kirocli"},{frontend:"@dcgm-analyzer",backend:"DCGM Analyzer",interface:"kirocli",supportsUpload:!0,supportsMultiUpload:!0}],rn=n=>{var d;const e=n==="kirocli"?$e:ot,p=e.find(v=>v.default);return(p==null?void 0:p.value)||((d=e[0])==null?void 0:d.value)},on=(n,e)=>{var p;return e?"ericAI":(p=ke.find(d=>d.frontend===n))==null?void 0:p.interface},sn=[$e.find(n=>n.value==="claude-sonnet-4.6"),$e.find(n=>n.value==="claude-sonnet-4.5"),$e.find(n=>n.value==="claude-opus-4.6"),$e.find(n=>n.value==="minimax-m2.5")].filter(Boolean),an=n=>{var p;return((p=[...$e,...ot].find(d=>d.value===n))==null?void 0:p.maxTokens)||2e5},ln=n=>{const e=ke.find(p=>p.frontend===n||p.backend===n);return(e==null?void 0:e.supportsUpload)===!0},cn=n=>{const e=ke.find(p=>p.frontend===n||p.backend===n);return(e==null?void 0:e.supportsMultiUpload)===!0},dn=n=>{const e=document.createElement("textarea");e.style.position="fixed",e.style.opacity="0",e.value=n,document.body.appendChild(e),e.select(),document.execCommand("copy"),document.body.removeChild(e)},pn=(n,e,p)=>{const d=ke.find(v=>v.frontend===n||v.backend===e);return(d==null?void 0:d.interface)==="kirocli"&&p},un=async({params:n,sessionId:e,streamApi:p,listApi:d,setMessages:v,bubbleListRef:u,userScrolledUpRef:_,setOrigin_data:m,abortSignal:K,updateChatAnswerApi:P,updateSessionTitleApi:f,onFinalContent:a})=>{var G,X;_.current=!1;let x=null,c=null,w=!0,j="",y=null,W="",L=null,Z=0;const o=200,h=()=>{y&&clearTimeout(y),y=setTimeout(()=>{requestAnimationFrame(()=>{requestAnimationFrame(()=>{var C,$,S;(S=u.current)==null||S.scrollTo({key:0,offset:($=(C=u.current)==null?void 0:C.nativeElement)==null?void 0:$.scrollHeight})})})},100)},b=(C,$=!1)=>{if(C!==W||$){W=C;const S=/\n?<!-- TOOL:(tool_call|tool_call_update):(.+?) -->\n?/g,q=new Set;let I;for(;(I=S.exec(C))!==null;)I[1]==="tool_call"&&!q.has(I[2])&&q.add(I[2]);let D=C.replace(S,"");q.size>0&&(D=`

`+[...q].map((V,J,de)=>J===de.length-1&&!$?`⚙️ \`${V}\``:`✅ \`${V}\``).join(`
`)+`
`+D),v(O=>{const V=[...O],J=V.length-1;return J>=0&&V[J].role==="ai"&&(c||(c=V[J].agent),V[J]={...V[J],content:D,loading:!1,startTime:x,typing:$?!1:{step:5,interval:20}}),V}),!_.current&&!document.hidden&&h()}},F=()=>{!document.hidden&&j&&j!==W&&b(j,!0)};document.addEventListener("visibilitychange",F);const H=()=>{L||(L=requestAnimationFrame(C=>{L=null,!document.hidden&&j&&j!==W&&(C-Z>=o?(Z=C,b(j)):H())}))};try{await p(Object.assign({},n,{sessionId:e}),(D,O)=>{w&&(x=Date.now(),w=!1),j=O,H()},K),L&&(cancelAnimationFrame(L),L=null);const C=/\n?<!-- TOOL:(tool_call|tool_call_update):(.+?) -->\n?/g,$=new Set;let S;for(;(S=C.exec(j))!==null;)S[1]==="tool_call"&&!$.has(S[2])&&$.add(S[2]);let q=j.replace(C,"");$.size>0&&(q=`
`+[...$].map(D=>`✅ \`${D}\``).join(`
`)+`
`+q),b(j,!0),a==null||a(q),y&&clearTimeout(y);const I=await d({sessionId:e});if(I.code===200){const D=((G=I.data)==null?void 0:G.origin_data)||[],O=D[D.length-1];if(O&&O.id&&x&&c&&P){const J=new Date(x).toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"}),pe=`<div class="answer-meta">✨ ${c} · ${J}</div>
`+q;if(P({chatId:O.id,answer:pe}).catch(ee=>console.error("Failed to update chat answer:",ee)),f){const ee=((X=D[D.length-1])==null?void 0:X.question_context)||"";ee&&f({sessionId:e,title:ee}).catch(te=>console.error("Failed to update session title:",te))}v(ee=>{const te=[...ee],ie=te.length-1;return ie>=0&&te[ie].role==="ai"&&(te[ie]={...te[ie],id:O.id}),te})}m(D)}}catch(C){throw L&&(cancelAnimationFrame(L),L=null),y&&clearTimeout(y),document.removeEventListener("visibilitychange",F),C}document.removeEventListener("visibilitychange",F)},Ot=Fe(({token:n,css:e})=>({tabBar:e`
    display: flex;
    align-items: center;
    background: ${n.terminalTabBarBg};
    border-bottom: 1px solid ${n.colorBorder};
    flex-shrink: 0;
    overflow-x: auto;
    width: 100%;
  `,tabItem:e`
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 6px 12px;
    cursor: pointer;
    flex-shrink: 0;
    font-size: 13px;
    border-bottom: 2px solid transparent;
    color: ${n.terminalTabTextColor} !important;
    &.active {
      border-bottom: 2px solid rgb(157, 96, 249);
      color: rgb(157, 96, 249);
    }
  `,terminalPanes:e`
    flex: 1;
    overflow: hidden;
    display: flex;
  `,terminalPane:e`
    display: flex;
    flex-direction: row;
    flex: 1;
    min-width: 0;
    overflow: hidden;
  `,terminalPaneMain:e`
    flex: 1;
    min-width: 0;
    min-height: 0;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  `,terminalCanvas:e`
    flex: 1;
    overflow: hidden;
    background: #0d1117;
    width: 100%;
    min-width: 0;
  `,tabActions:e`
    display: flex;
    align-items: center;
    gap: 1px;
    margin: 0 2px;
    flex-shrink: 0;
  `,btnAsk:e`
    color: #fff !important;
    font-weight: 400;
    padding: 0 4px !important;
    border-radius: 4px !important;
    background: linear-gradient(90deg, #0077db, #8653F3) !important;
    font-size: 11px !important;
    height: 22px !important;
    line-height: 22px !important;
    gap: 2px;
    transition: transform 0.15s;
    display: inline-flex !important;
    align-items: center !important;
    &:hover { transform: scale(1.08); }
  `,btnAutoRun:e`
    padding: 0 4px !important;
    font-size: 12px !important;
    font-weight: 400;
    height: 22px !important;
  `,btnAutoRunOn:e`
    color: #fff !important;
    font-weight: 400;
    border-radius: 4px !important;
    background: linear-gradient(90deg, #0077db, #8653F3) !important;
    font-size: 11px !important;
    line-height: 22px !important;
    transition: transform 0.15s;
    display: inline-flex !important;
    align-items: center !important;
    span { color: #fff !important; -webkit-text-fill-color: #fff !important; }
    &:hover { transform: scale(1.08); }
  `,btnAutoRunOff:e`
    color: #b45309 !important;
    border-radius: 4px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #92400e !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnMode:e`
    padding: 0 4px !important;
    font-size: 12px !important;
    font-weight: 400;
    height: 22px !important;
    gap: 2px;
    color: #db2777 !important;
    border-radius: 4px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #be185d !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnFullscreen:e`
    padding: 0 2px !important;
    color: #db2777 !important;
    border-radius: 4px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #be185d !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `})),U={danger:"#d7191c",read:"#00b300",create:"#f17c28",query:"#0077b6",variable:"#039eb6",func:"#b83682",control:"#d45f00",comment:"#6c757d"},jt=Fe(({token:n,css:e})=>({chatPanel:e`
    display: flex;
    flex-direction: column;
    flex-shrink: 0;
    overflow: hidden;
    transition: width 0.35s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.35s ease;
    &.chat-open {
      width: 650px;
      opacity: 1;
      pointer-events: all;
    }
    &.chat-closed {
      width: 0;
      opacity: 0;
      pointer-events: none;
    }
  `,chatBody:e`
    flex: 1;
    display: flex;
    flex-direction: column;
    background: ${n.xtermAiChatBgColor};
    border: 1px solid ${n.colorBorder};
    border-radius: 0;
    padding: 0;
    min-width: 0;
    min-height: 0;
    position: relative;
    overflow: hidden;
    margin: 0;
    box-shadow: none;
  `,agentBarCorner:e`
    position: absolute;
    top: 0;
    right: 0;
    z-index: 10;
    padding: 3px 6px;
    transition: opacity 0.2s;
    &.agent-bar-corner-hidden { opacity: 0; pointer-events: none; }
    .ant-select-selector { background: transparent !important; }
  `,agentBarTrigger:e`
    position: absolute;
    top: 0;
    right: 0;
    width: 20px;
    height: 20px;
    z-index: 10;
    cursor: default;
  `,chatMessages:e`
    flex: 1;
    overflow-y: auto;
    overflow-x: hidden;
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding: 5px 5px 0;
    margin-bottom: 8px;
    min-height: 0;
    scrollbar-width: thin;
    scrollbar-color: #555 transparent;
    &::-webkit-scrollbar { width: 4px; }
    &::-webkit-scrollbar-thumb { background: #555; border-radius: 2px; }
    &::-webkit-scrollbar-track { background: transparent; }
  `,chatMsgUser:e`
    align-self: flex-end;
    background: ${n.chatMsgUserBg};
    border-left: 3px solid ${n.colorBorderSecondary};
    color: ${n.chatMsgUserColor};
    padding: 6px 10px;
    border-radius: 10px 10px 2px 10px;
    font-size: 12px;
    max-width: 90%;
    word-break: break-word;
    white-space: pre-wrap;
  `,chatMsgAi:e`
    align-self: flex-start;
    width: 100%;
    background: ${n.colorBgContainer};
    color: ${n.colorText};
    padding: 6px 10px;
    border-radius: 10px 10px 10px 2px;
    font-size: 12px;
    max-width: 90%;
    word-break: break-word;
    p { margin: 0 0 4px; white-space: pre-wrap; }

    h1, h2, h3, h4, h5, h6 {
      font-family: ${n.fontFamily};
      color: ${n.colorText};
      margin: 6px 0 2px;
      font-weight: 600;
    }
    h1 { font-size: 17px; color: #79c0ff; }
    h2 { font-size: 16px; color: #39c5cf; }
    h3 { font-size: 15px; font-weight: 550; color: #e3b341; }
    h4 { font-size: 14px; font-weight: 550; color: #ffb86c; }
    h5 { font-size: 13px; font-weight: 500; color: #d2a8ff; }
    h6 { font-size: 12px; font-weight: 500; color: #8b949e; }

    ul, ol { padding-left: 18px; margin: 2px 0; }
    li { margin: 1px 0; }

    .wf-banner {
      display: block;
      margin: 8px 0 4px;
      padding: 5px 12px;
      border-radius: 4px;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.03em;
    }
    .wf-analysis  { background: #2a1e0a; border-left: 4px solid #f0883e; color: #ffb86c; }
    .wf-check     { background: #1a2a1a; border-left: 4px solid #3fb950; color: #7de07d; }
    .wf-configure { background: #2a2a1a; border-left: 4px solid #e3b341; color: #e8cc80; }
    .wf-verify    { background: #1a2a2a; border-left: 4px solid #39c5cf; color: #70d8e0; }
    .wf-fix       { background: #3a1a1a; border-left: 4px solid #f85149; color: #f0a0a0; }
    .wf-input     { background: #2a1a3a; border-left: 4px solid #b083f0; color: #d0b0f8; }
    .wf-autorun   { background: #0d1f2d; border-left: 4px solid #58a6ff; color: #79c0ff; animation: wf-pulse 1s ease-in-out infinite; }
    @keyframes wf-pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.6; }
    }

    table {
      border-collapse: collapse;
      width: auto;
      margin: 6px 0;
      font-size: 11px;
      color: ${n.tableTextColor};
    }
    table th, table td {
      border: 1px solid ${n.tableBorderColor};
      padding: 4px 8px;
      text-align: left;
    }
    table thead th {
      background: ${n.tableHeaderBg};
      color: ${n.tableHeaderColor};
      font-family: ${n.tableHeaderFontFamily};
      font-weight: 700;
      font-size: 11.5px;
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }
    table tbody tr:nth-child(odd) td { background: ${n.tableRowOddBg}; }
    table tbody tr:nth-child(even) td { background: ${n.tableRowEvenBg}; }

    details.xterm-template-block {
      border-color: #5a4a00;
      opacity: 0.75;
      summary { list-style: none; cursor: pointer; }
      summary::-webkit-details-marker { display: none; }
      &[open] summary { border-bottom: 1px solid #5a4a00; }
      pre { display: none; }
      &[open] pre { display: block; }
      .xterm-code-actions { display: none; }
      &[open] .xterm-code-actions { display: flex; }
    }
    .xterm-template-header {
      background: #2a2000 !important;
      border-bottom-color: #5a4a00 !important;
    }
    .xterm-template-header .xterm-code-lang {
      color: #a08030 !important;
      font-style: italic;
    }
    .xterm-code-block {
      margin: 6px 0;
      border-radius: 6px;
      overflow: hidden;
      border: 1px solid ${n.colorBorder};
      font-size: 11px;
    }
    .xterm-code-block[data-step="CHECK"] { border-color: ${n.colorInfoBorder}; }
    .xterm-code-block[data-step="CONFIGURE"] { border-color: ${n.colorWarningBorder}; }
    .xterm-code-block[data-step="VERIFY"] { border-color: ${n.colorSuccessBorder}; }
    .xterm-code-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: ${n.colorFillQuaternary};
      padding: 3px 10px;
      border-bottom: 1px solid ${n.colorBorder};
    }
    .xterm-code-block[data-step="CHECK"] .xterm-code-header { background: ${n.colorInfoBg}; border-bottom-color: ${n.colorInfoBorder}; }
    .xterm-code-block[data-step="CONFIGURE"] .xterm-code-header { background: ${n.colorWarningBg}; border-bottom-color: ${n.colorWarningBorder}; }
    .xterm-code-block[data-step="VERIFY"] .xterm-code-header { background: ${n.colorSuccessBg}; border-bottom-color: ${n.colorSuccessBorder}; }
    .xterm-code-lang {
      color: ${n.colorTextSecondary};
      font-size: 11px;
      font-family: monospace;
    }
    .xterm-code-actions {
      display: flex;
      gap: 6px;
      align-items: center;
    }
    .xterm-code-run {
      background: none;
      border: 1px solid #238636;
      color: #3fb950;
      font-size: 10px;
      padding: 1px 8px;
      border-radius: 4px;
      cursor: pointer;
      text-transform: uppercase;
      &:hover { background: #238636; color: #fff; }
    }
    .xterm-code-edit {
      background: none;
      border: 1px solid #e26ce4;
      color: #e26ce4;
      font-size: 10px;
      padding: 1px 6px;
      border-radius: 4px;
      cursor: pointer;
      text-transform: uppercase;
      &:hover { background: #e26ce4; color: #fff; }
    }
    .xterm-code-copy {
      background: none;
      border: 1px solid #a089fa;
      color: #a089fa;
      font-size: 10px;
      padding: 1px 6px;
      border-radius: 4px;
      cursor: pointer;
      text-transform: uppercase;
      &:hover { background: #a089fa; color: #fff; }
    }
    .xterm-code-textarea {
      display: block;
      width: 100%;
      margin: 0;
      padding: 8px 10px;
      background: ${n.colorBgElevated};
      color: ${n.colorText};
      font-family: 'Menlo', 'Monaco', 'Courier New', monospace;
      font-size: 11px;
      line-height: 1.5;
      border: none;
      outline: none;
      resize: vertical;
      min-height: 60px;
      box-sizing: border-box;
      white-space: pre;
      overflow: auto;
    }
    pre {
      margin: 0;
      padding: 8px 10px;
      background: ${n.colorBgElevated};
      overflow-x: auto;
      white-space: pre;
    }
    code {
      font-family: 'Menlo', 'Monaco', 'Courier New', monospace;
      font-size: 11px;
      color: ${n.colorText};
      white-space: pre;
    }
  `,chatInput:e`
    flex-shrink: 0;
    padding: 0 5px 5px;
    position: relative;
    &:hover .agent-bar-hidden {
      opacity: 1 !important;
      max-height: 40px !important;
      margin-bottom: 4px !important;
      pointer-events: all !important;
    }
  `,agentBar:e`
    display: flex;
    justify-content: center;
    margin-bottom: 4px;
    transition: opacity 0.2s, max-height 0.2s;
    &.agent-bar-hidden {
      opacity: 0;
      max-height: 0;
      overflow: hidden;
      margin-bottom: 0;
      pointer-events: none;
    }
    .ant-select-selector { background: transparent !important; }
  `,agentSelector:e`
    display: flex;
    justify-content: flex-end;
    margin-bottom: 4px;
  `,agentSelectorFloat:e`
    position: absolute;
    bottom: 100%;
    right: 0;
    margin-bottom: 2px;
    z-index: 20;
    padding: 8px;
    opacity: 0;
    transition: opacity 0.2s;
    &:hover { opacity: 1; }
  `,chatHeader:e`
    flex-shrink: 0;
    display: flex;
    align-items: center;
    padding: 4px 8px;
    background: ${n.colorBgContainer};
    gap: 8px;
    z-index: 5;
    .ant-select-selector { background: transparent !important; border-color: transparent !important; }
  `,cliTermContainer:e`
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    overflow: hidden;
    background: #0d1117;
    z-index: 1;
  `,inputWrapper:e`
    position: relative;
  `,inputTextarea:e`
    border-radius: 6px;
    resize: none;
    padding-right: 36px;
  `,sendBtnWrapper:e`
    position: absolute;
    right: 6px;
    bottom: 6px;
  `,sendBtn:e`
    padding: 0 4px;
  `,chatThinking:e`
    align-self: flex-start;
    display: flex;
    align-items: center;
    gap: 6px;
    background: ${n.colorBgContainer};
    border: 1px solid ${n.colorBorder};
    border-radius: 10px 10px 10px 2px;
    padding: 8px 12px;
    font-size: 12px;
    color: ${n.colorTextSecondary};

    .dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: ${n.colorPrimary};
      animation: blink 1.2s infinite ease-in-out;
    }
    .dot:nth-child(2) { animation-delay: 0.2s; }
    .dot:nth-child(3) { animation-delay: 0.4s; }

    @keyframes blink {
      0%, 80%, 100% { opacity: 0.2; transform: scale(0.8); }
      40% { opacity: 1; transform: scale(1.2); }
    }
  `,chatResizeHandle:e`
    position: absolute;
    left: 0;
    top: 0;
    bottom: 0;
    width: 6px;
    cursor: ew-resize;
    z-index: 10;
    &:hover { background: ${n.colorPrimary}55; }
    &:active { background: ${n.colorPrimary}99; }
  `})),le=pt({html:!0,breaks:!0});let Lt=0;function At(n){let e=n;for(let p=0;p<2;p++){const d=e;if(e=e.replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&amp;/g,"&"),e===d)break}return e}const Mt=[{re:/^#WORKFLOW_ANALYSIS[:\s]*/gm,cls:"wf-analysis",icon:"🔍",label:"Analysis"},{re:/^#WORKFLOW_STEP_1_CHECK[:\s]*/gm,cls:"wf-check",icon:"📋",label:"Step 1 · Check"},{re:/^#WORKFLOW_STEP_2_CONFIGURE[:\s]*/gm,cls:"wf-configure",icon:"⚙️",label:"Step 2 · Configure"},{re:/^#WORKFLOW_STEP_3_VERIFY[:\s]*/gm,cls:"wf-verify",icon:"✅",label:"Step 3 · Verify"},{re:/^#WORKFLOW_STEP_FIX[:\s]*/gm,cls:"wf-fix",icon:"🔧",label:"Fix"},{re:/^#USER_INPUT_REQUIRED[:\s]*(.*)$/gm,cls:"wf-input",icon:"💬",label:"User Input Required",captureContent:!0},{re:/^#AUTO_RUN_SAFE\s*$/gm,cls:null,icon:"",label:""}];function zt(n){let e=n.replace(/<USED_TEMPLATE>([\s\S]*?)<\/USED_TEMPLATE>/g,(f,a)=>"\n```used-template\n"+a.replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&").replace(/&quot;/g,'"').replace(/^```\w*\s*$/gm,"").trim()+"\n```\n");e=e.replace(/^(Template Name:|Template Content:).*$\n?/gm,""),e=e.replace(/#MOSHELL_CODE_STOP([^\n])/g,`#MOSHELL_CODE_STOP
$1`);{const f=e.indexOf("#MOSHELL_CODE_STOP");if(f>0){const a=/```(?:moshell|text|)\r?\n([\s\S]*?)```/g,x=[];let c;for(;(c=a.exec(e))!==null;)c.index>f&&!/^\s*#MOSHELL_CODE_START/m.test(c[1])&&x.push({start:c.index,end:c.index+c[0].length,inner:c[1].replace(/^```\w*\s*$/gm,"").trim()});if(x.length>0){const w=x.map(y=>y.inner).join(`
`);let j=e;for(let y=x.length-1;y>=0;y--)j=j.slice(0,x[y].start)+j.slice(x[y].end);e=j.trimEnd()+"\n\n```used-template\n"+w+"\n```\n"}}}{const f=(()=>{let a=-1,x=0;for(;(x=e.indexOf("\n```",x))!==-1;)a=x,x+=4;return a})();if(f>0){const a=e.indexOf(`
`,f+1);if(a>0){const x=e.slice(a+1).trim();x.length>10&&(e=e.slice(0,a+1)+"\n```used-template\n"+x.replace(/^```\w*\s*$/gm,"")+"\n```\n")}}}e=e.replace(/(```[\s\S]*?```)|#MOSHELL_CODE_START([\s\S]*?)#MOSHELL_CODE_STOP/g,(f,a,x)=>a!==void 0?a:"```moshell\n#MOSHELL_CODE_START"+x+"#MOSHELL_CODE_STOP\n```");const p=/^\s*(#function:|set |get |pr |st |lt |acc |accn |ala |al |cr |crn |bl |deb |confb[+-]|gs[+-]|unset |func |endfunc|for |done|if |fi |mo |cv |mMimo)/,d=[];e=e.replace(/```[\s\S]*?```/g,f=>(d.push(f),`\0FP${d.length-1}\0`));const v=e.split(`
`),u=[];let _=0;for(;_<v.length;)if(p.test(v[_])){const f=_;for(;_<v.length&&(p.test(v[_])||v[_].trim()==="");)_++;const a=v.slice(f,_);a.filter(c=>c.trim()).length>=2?u.push("```moshell",...a,"```"):u.push(...a)}else u.push(v[_++]);e=u.join(`
`).replace(/\x00FP(\d+)\x00/g,(f,a)=>d[parseInt(a)]);const m=[],K=e.replace(/```[\s\S]*?```/g,f=>(m.push(f),`\0BLOCK${m.length-1}\0`));let P=At(K);for(const{re:f,cls:a,icon:x,label:c,captureContent:w}of Mt)f.lastIndex=0,P=a===null?P.replace(f,""):P.replace(f,(j,y)=>{const W=w&&y?`<div style="margin-top:4px;font-weight:normal;font-size:12px">${y.trim()}</div>`:"";return`<div class="wf-banner ${a}">${x} <strong>${c}</strong>${W}</div>

`});return P.replace(/\x00BLOCK(\d+)\x00/g,(f,a)=>m[parseInt(a)])}le.renderer.rules.fence=function(n,e){const p=n[e],v=(p.info?le.utils.unescapeAll(p.info).trim():"").split(/\s+/g)[0]||"text",u=p.content,_="xterm-block-"+ ++Lt,m=u.split(`
`).filter(c=>!/^#WORKFLOW_STEP_\w+/.test(c.trim())),K=m.join(`
`),P=m.some(c=>c.trim()==="#MOSHELL_CODE_START"),f=/^\s*(pr|st|get|set|lt|acc|accn|ala|al |confb[+-]|gs[+-]|unset|func|for |if |mo |cv |cr |crn |bl |deb |mMimo|#function:)/.test(K),a=v==="moshell"||v==="text"&&(P||f)||P,x=(c,w="",j=!1)=>`<div class="xterm-code-header"><span class="xterm-code-lang">${c}</span><div class="xterm-code-actions">${j?`<button class="xterm-code-run" data-block="${_}">▶ Run</button><button class="xterm-code-edit">✏️ Edit</button>`:""}<button class="xterm-code-copy">&#128203; Copy</button></div></div>`;if(v==="used-template"){const w=m.filter(y=>!/^\s*(<\/?TEXT>|<!--.*-->|&lt;\/?TEXT&gt;|&lt;!--.*--&gt;)\s*$/.test(y)).map(y=>{const W=y.trim();return W==="# ---"?'<hr style="border:none;border-top:1px solid #5a4a00;margin:6px 0">':W.startsWith("#")?'<span style="color:'+U.comment+';font-style:italic">'+le.utils.escapeHtml(y)+"</span>":le.utils.escapeHtml(y).replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/g,'$1<span style="color:'+U.danger+'">$2</span>').replace(/^(\s*)(bl|deb)(?=\s|$)/g,'$1<span style="color:'+U.read+'">$2</span>').replace(/^(\s*)(crn|cr)(?=\s|$)/g,'$1<span style="color:'+U.create+'">$2</span>').replace(/^(\s*)(end)(?=\s|$)/g,'$1<span style="color:'+U.create+'">$2</span>').replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/g,'$1<span style="color:'+U.query+'">$2</span>').replace(/\$(\w+)/g,'<span style="color:'+U.variable+'">$$$1</span>').replace(/\b(func|endfunc)\b/g,'<span style="color:'+U.func+'">$1</span>').replace(/^(\s*)(if|else|fi|for|done)\b/g,'$1<span style="color:'+U.control+'">$2</span>')});return`<details class="xterm-code-block xterm-template-block" id="${_}"><summary class="xterm-code-header xterm-template-header"><span class="xterm-code-lang">📎 USED MOSHELL TEMPLATE</span><div class="xterm-code-actions"><button class="xterm-code-copy" onclick="event.stopPropagation()">&#128203; Copy</button></div></summary><pre><code>${w.join(`
`)}</code></pre></details>
`}if(a){const c=K.match(/#WORKFLOW_STEP_(?:\d+_(\w+)|FIX)/),w=c?c[1]||"FIX":"";let j=v==="moshell";const y=m.map(W=>{const L=W.trim();return L==="#MOSHELL_CODE_START"?(j=!0,'<span style="color:#808080;font-style:italic">'+le.utils.escapeHtml(W)+"</span>"):L==="#MOSHELL_CODE_STOP"?(j=!1,'<span style="color:#808080;font-style:italic">'+le.utils.escapeHtml(W)+"</span>"):j?L.startsWith("#")?'<span style="color:'+U.comment+';font-style:italic">'+le.utils.escapeHtml(W)+"</span>":le.utils.escapeHtml(W).replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/g,'$1<span style="color:'+U.danger+'">$2</span>').replace(/^(\s*)(bl|deb)(?=\s|$)/g,'$1<span style="color:'+U.read+'">$2</span>').replace(/^(\s*)(crn|cr)(?=\s|$)/g,'$1<span style="color:'+U.create+'">$2</span>').replace(/^(\s*)(end)(?=\s|$)/g,'$1<span style="color:'+U.create+'">$2</span>').replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/g,'$1<span style="color:'+U.query+'">$2</span>').replace(/\$(\w+)/g,'<span style="color:'+U.variable+'">$$$1</span>').replace(/\b(func|endfunc)\b/g,'<span style="color:'+U.func+'">$1</span>').replace(/^(\s*)(if|else|fi|for|done)\b/g,'$1<span style="color:'+U.control+'">$2</span>'):le.utils.escapeHtml(W)});return`<div class="xterm-code-block" id="${_}" data-step="${w}">${x("MOSHELL",w,!0)}<pre><code>${y.join(`
`)}</code></pre></div>
`}return`<div class="xterm-code-block" id="${_}">${x(le.utils.escapeHtml(v.toUpperCase()),"",!1)}<pre><code>${le.utils.escapeHtml(K)}</code></pre></div>
`};const qe={WORKFLOW_ANALYSIS:"\x1B[1m\x1B[35m🔍 Analysis\x1B[0m",WORKFLOW_STEP_1_CHECK:"\x1B[1m\x1B[36m📋 Step 1 · Check\x1B[0m",WORKFLOW_STEP_2_CONFIGURE:"\x1B[1m\x1B[33m⚙️  Step 2 · Configure\x1B[0m",WORKFLOW_STEP_3_VERIFY:"\x1B[1m\x1B[32m✅ Step 3 · Verify\x1B[0m",WORKFLOW_STEP_FIX:"\x1B[1m\x1B[31m🔧 Fix\x1B[0m",USER_INPUT_REQUIRED:"\x1B[1m\x1B[93m💬 Input Required\x1B[0m"};function Ye(n){const e="\x1B[0m",p=n.trim();return p==="#MOSHELL_CODE_START"||p==="#MOSHELL_CODE_STOP"?"\x1B[90m"+n+e:p.startsWith("#")?"\x1B[90m\x1B[3m"+n+e:n.replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/,"$1\x1B[38;5;203m$2"+e).replace(/^(\s*)(bl|deb)(?=\s|$)/,"$1\x1B[38;5;150m$2"+e).replace(/^(\s*)(crn|cr)(?=\s|$)/,"$1\x1B[38;5;214m$2"+e).replace(/^(\s*)(end)(?=\s|$)/,"$1\x1B[38;5;214m$2"+e).replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/,"$1\x1B[38;5;81m$2"+e).replace(/\$(\w+)/g,"\x1B[38;5;39m$$$1"+e).replace(/\b(func|endfunc)\b/g,"\x1B[35m$1"+e).replace(/^(\s*)(if|else|fi|for|done)\b/,"$1\x1B[33m$2"+e)}function Nt(n){n=n.replace(/<USED_TEMPLATE>([\s\S]*?)<\/USED_TEMPLATE>/g,(f,a)=>"\n```used-template\n"+a.replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&").replace(/&quot;/g,'"').replace(/^```\w*\s*$/gm,"").trim()+"\n```\n"),n=n.replace(/^(Template Name:|Template Content:).*$\n?/gm,"").trimEnd(),n=n.replace(/&quot;/g,'"').replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&#39;/g,"'").replace(/&amp;/g,"&"),n=n.replace(/(```[\s\S]*?```)|#MOSHELL_CODE_START([\s\S]*?)#MOSHELL_CODE_STOP/g,(f,a,x)=>a!==void 0?a:"```moshell\n#MOSHELL_CODE_START"+x+"#MOSHELL_CODE_STOP\n```");const e="\x1B[0m",p=n.split(`
`),d=[],v=[];let u=!1,_="",m=!1,K=-1,P=[];for(let f=0;f<p.length;f++){let a=p[f];if(/^```/.test(a)){u?(u=!1,m?(d.push("\x1B[48;5;236m\x1B[90m────────"+e),v.push({headerLine:K,footerLine:d.length-1,code:P.join(`
`)})):d.push("\x1B[48;5;236m\x1B[90m────────"+e),m=!1):(u=!0,_=a.slice(3).trim(),m=_==="moshell",m?(K=d.length,P=[],d.push("\x1B[48;5;236m\x1B[90m── moshell ──"+e)):_==="used-template"?d.push("\x1B[48;5;58m\x1B[33m📎 USED MOSHELL TEMPLATE"+e):d.push("\x1B[48;5;236m\x1B[90m── "+(_||"code")+" ──"+e));continue}if(u){if(m)if(!/^#WORKFLOW_STEP_\w+/.test(a.trim()))P.push(a);else continue;const c=_==="used-template";d.push(c||m?Ye(a):"\x1B[38;5;222m"+a+e);continue}const x=a.match(/^#(WORKFLOW_\w+|USER_INPUT_REQUIRED)[:\s]*(.*)/);if(x&&qe[x[1]]){d.push(qe[x[1]]),x[2].trim()&&d.push(x[2].trim());continue}if(/^### /.test(a)){d.push("\x1B[1m\x1B[36m"+a.slice(4)+e);continue}if(/^## /.test(a)){d.push("\x1B[1m\x1B[96m"+a.slice(3)+e);continue}if(/^# /.test(a)){d.push("\x1B[1m\x1B[97m"+a.slice(2)+e);continue}/^[*-] /.test(a)?a="  \x1B[32m•\x1B[0m "+a.slice(2):/^\d+\.\s/.test(a)&&(a="  \x1B[32m"+a.match(/^\d+/)[0]+".\x1B[0m"+a.replace(/^\d+\./,"")),a=a.replace(/\*\*(.+?)\*\*/g,"\x1B[1m$1"+e),a=a.replace(/`([^`]+)`/g,"\x1B[38;5;222m$1"+e),d.push(a)}return{text:d.join(`\r
`),moshellBlocks:v}}function Le(n){let e=n;const p=(e.match(/#MOSHELL_CODE_START/g)||[]).length,d=(e.match(/#MOSHELL_CODE_STOP/g)||[]).length;return p>d&&(e+=`
#MOSHELL_CODE_STOP`),(e.match(/^```/gm)||[]).length%2!==0&&(e+="\n```"),le.render(zt(e))}const Ge=()=>{try{const n=je("userInfo");return n?JSON.parse(n):{}}catch{return{}}},st=ke.filter(n=>n.xtermOnly),Ft=new Set(st.map(n=>n.frontend.replace("@",""))),Ae=Object.fromEntries(st.filter(n=>n.dbKeyword).map(n=>[n.dbKeyword,n.frontend.replace("@","")])),Xe=n=>{const e=[],p=new Set,d=/#WORKFLOW_STEP_(?:(\d+)_(\w+)|FIX)[\s\S]*?```[\w]*\n([\s\S]*?)```/g;let v;for(;(v=d.exec(n))!==null;){const u=v[1]?parseInt(v[1]):0,_=v[2]||"FIX",m=`${u}-${_}`;p.has(m)||(p.add(m),e.push({num:u,label:_,code:v[3].trim()}))}return e.sort((u,_)=>u.num-_.num),e},Pt=n=>{const e=n.match(/#USER_INPUT_REQUIRED:\s*(.+)/);return e?e[1].trim():null},Je=()=>JSON.parse(je("userInfo")||"{}").eid||"",Qe=window.location.protocol==="https:"?`wss://${window.location.host}/solu/kirocli/ws3`:`ws://${window.location.host}/solu/kirocli/ws3`;function Wt({agents:n,onSendToTerminal:e,open:p,onWidthChange:d,active:v,mode:u,onModeChange:_,autoRunAll:m,pageVisible:K}){var Pe,We;const P=n.filter(r=>Ft.has(r.key_word)||r.key_word in Ae).map(r=>r.key_word in Ae?{...r,key_word:Ae[r.key_word]}:r),{styles:f}=jt(),[a,x]=s.useState(520),c=s.useRef(null),[w,j]=s.useState("moshell-coder"),[y,W]=s.useState(((Pe=Ie.find(r=>r.default))==null?void 0:Pe.value)||((We=Ie[0])==null?void 0:We.value)),[L,Z]=s.useState([]),[o,h]=s.useState([]),[b,F]=s.useState(""),[H,G]=s.useState(!1),[X,C]=s.useState(!1),[$,S]=s.useState(null),q=s.useRef(null),I=s.useRef([]);s.useEffect(()=>{q.current=$},[$]);const D=s.useRef(null),O=s.useRef(null),V=s.useRef(null),J=s.useRef(null),de=s.useRef(null),pe=s.useRef(null),ee=s.useRef(w),te=s.useRef(y),ie=s.useRef(o);s.useEffect(()=>{ee.current=w},[w]),s.useEffect(()=>{te.current=y},[y]),s.useEffect(()=>{ie.current=o},[o]);const Ee=s.useRef(new Set),fe=s.useRef("");s.useRef(!1);const me=s.useRef(0);s.useRef(!1);const Se=s.useRef(m);s.useEffect(()=>{Se.current=m},[m]);const Te=s.useRef(u);s.useEffect(()=>{Te.current=u},[u]),s.useEffect(()=>{if(!p||!K||!D.current||O.current)return;const r=new Ze({cursorBlink:!0,cursorStyle:"bar",fontSize:13,fontFamily:"Menlo, Monaco, 'Courier New', monospace",allowProposedApi:!0,theme:{background:"#0d1117",foreground:"#c9d1d9",cursor:"#c9d1d9",selection:"#264f78"},scrollback:5e3,allowTransparency:!1}),g=new et;r.loadAddon(g),r.open(D.current),setTimeout(()=>{g.fit(),r.focus()},100),O.current=r,V.current=g;const T=new WebSocket(`${Qe}?agent=${encodeURIComponent(ee.current)}&eid=${encodeURIComponent(Je())}`);J.current=T,T.onmessage=k=>{let R;try{R=JSON.parse(k.data)}catch{return}if(R.type==="status"){const M=R.text||"";r.write(`\r
\x1B[36m${M}\x1B[0m\r
`),Z(N=>{const E=[...N];return E.length&&E[E.length-1].role==="ai"&&!E[E.length-1].text&&(E[E.length-1]={...E[E.length-1],text:"",html:`<div class="ai-status">${M}</div>`,isStatus:!0}),E})}else if(R.type==="token_info"){const M=R.text||"";r.write(`\x1B[90m📊 Token: ${M}\x1B[0m\r
`),Z(N=>{const E=[...N];return E.length&&E[E.length-1].role==="ai"&&(E[E.length-1]={...E[E.length-1],tokenInfo:M}),E})}else if(R.type==="chunk"){const M=R.text||"";fe.current+=M,Z(N=>{const E=[...N];if(!E.length||E[E.length-1].role!=="ai")return N;const ne=E[E.length-1],ce=(ne.isStatus?"":ne.text||"")+M;return E[E.length-1]={...ne,role:"ai",text:ce,html:Te.current!=="cli"?Le(ce):ne.html||"",isStatus:!1},E})}else if(R.type==="done"){if(fe.current){const{text:N}=Nt(fe.current);r.write(`\r
`+N+`\r
`);try{r.scrollToBottom()}catch{}}const M=fe.current;fe.current="",R.sessionId&&(S(R.sessionId),q.current=R.sessionId),Z(N=>{const E=[...N],ne=E[E.length-1],ce=E[E.length-2];if((ce==null?void 0:ce.role)==="user"&&(ne==null?void 0:ne.role)==="ai"){const _e=M||ne.text||"";if(E[E.length-1]={...ne,role:"ai",text:_e,html:Le(_e)},_e){const it={question:ce.text,answer:_e,status:1,id:null};I.current=[...I.current,it].slice(-20)}}return E}),r.write("\x1B[32m❯\x1B[0m ");try{r.scrollToBottom()}catch{}setTimeout(()=>G(!1),0),T._onDoneResolve&&T._onDoneResolve(M),!T._silentRequest&&M&&Se.current&&/#WORKFLOW_STEP_/.test(M)&&setTimeout(()=>{var N;return(N=ae.current)==null?void 0:N.call(ae,M)},500)}else if(R.type==="error"){r.write(`\r
\x1B[31m[Error] ${R.text}\x1B[0m\r
`);try{r.scrollToBottom()}catch{}Z(M=>{const N=[...M];return N.length&&N[N.length-1].role==="ai"&&(N[N.length-1]={role:"ai",text:"[Error] "+R.text,html:"[Error] "+R.text}),N}),setTimeout(()=>G(!1),0)}else R.type==="connected"&&(r.write(`\x1B[32m✓ Connected\x1B[0m\r
\x1B[32m❯\x1B[0m `),r.focus())};let B=0;T.onclose=k=>{if(O.current){if(k.code===4403||k.code===1006){r.writeln(`\r
\x1B[31m⛔ Permission denied: your account does not have access to Xterm. Contact admin to request Solu-Group-RceRpPd2.\x1B[0m`);return}if(B>=3){r.writeln(`\r
\x1B[31m[Reconnect failed. Refresh the page to retry.]\x1B[0m`);return}B++,r.writeln(`\r
\x1B[33m[Reconnecting AI...]\x1B[0m`),setTimeout(()=>{if(!O.current)return;const R=new WebSocket(`${Qe}?agent=${encodeURIComponent(ee.current)}&eid=${encodeURIComponent(Je())}`);J.current=R,R.onmessage=T.onmessage,R.onclose=T.onclose,R.onerror=T.onerror,R.onopen=()=>{B=0}},1500)}},T.onerror=()=>r.writeln(`\r
\x1B[31m[WebSocket Error]\x1B[0m`);let z="";r.onData(k=>{var R;if(T.readyState===WebSocket.OPEN)if(k==="\r"||k===`
`){const M=z.trim();z="",r.write(`\r
`),M?(R=xe.current)==null||R.call(xe,M,{autoRun:!0}):r.write("\x1B[32m❯\x1B[0m ")}else if(k===""){if(z.length>0){const M=[...z].slice(-1)[0];z=[...z].slice(0,-1).join("");const N=M.codePointAt(0)>11903;r.write(N?"\b\b  \b\b":"\b \b")}}else z+=k,r.write(k)});const Y=()=>setTimeout(()=>g.fit(),50);return window.addEventListener("resize",Y),()=>{window.removeEventListener("resize",Y),T.close(),J.current=null,r.dispose(),O.current=null}},[p,K]),s.useEffect(()=>{u==="cli"&&V.current&&O.current&&setTimeout(()=>{V.current.fit(),O.current.refresh(0,O.current.rows-1),O.current.focus(),O.current.scrollToBottom()},100)},[u,p]);const xe=s.useRef(null),ve=s.useRef(null),ae=s.useRef(null),be=s.useRef(null),Re=s.useRef(0);s.useLayoutEffect(()=>{if(u!=="web")return;const r=be.current;r&&(r.scrollTop=r.scrollHeight)},[L,H]),s.useEffect(()=>{if(!p||u!=="web")return;const r=setTimeout(()=>{const g=be.current;g&&(g.scrollTop=g.scrollHeight)},50);return()=>clearTimeout(r)},[p,v,u]),s.useEffect(()=>{Re.current=L.length},[L]),s.useEffect(()=>{document.querySelectorAll("details.xterm-template-block").forEach(r=>{r.style.pointerEvents=H?"none":"",r.style.opacity=H?"0.6":""}),document.querySelectorAll("details.xterm-template-block").forEach(r=>{Ee.current.has(r.id)&&(r.open=!0),r.dataset.toggleBound||(r.dataset.toggleBound="1",r.addEventListener("toggle",()=>{r.open?Ee.current.add(r.id):Ee.current.delete(r.id)}))}),document.querySelectorAll(".xterm-code-copy:not(.xterm-copy-init)").forEach(r=>{r.classList.add("xterm-copy-init"),r.onclick=()=>{const g=r.closest(".xterm-code-block"),T=g==null?void 0:g.querySelector(".xterm-code-textarea"),B=g==null?void 0:g.querySelector("code"),z=T?T.value:B==null?void 0:B.textContent;z&&navigator.clipboard.writeText(z).then(()=>{r.textContent="Copied!",setTimeout(()=>{r.innerHTML="&#128203; Copy"},2e3)})}}),document.querySelectorAll(".xterm-code-edit:not(.xterm-edit-init)").forEach(r=>{r.classList.add("xterm-edit-init"),r.onclick=()=>{const g=r.closest(".xterm-code-block"),T=g==null?void 0:g.querySelector(".xterm-code-textarea");if(T){const B=document.createElement("pre"),z=document.createElement("code"),Y=T.value.split(`
`);let k=!0;const R=Y.map(M=>{const N=M.trim();return N==="#MOSHELL_CODE_START"?(k=!0,'<span style="color:#808080;font-style:italic">'+M.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")+"</span>"):N==="#MOSHELL_CODE_STOP"?(k=!1,'<span style="color:#808080;font-style:italic">'+M.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")+"</span>"):k?N.startsWith("#")?'<span style="color:'+U.comment+';font-style:italic">'+M.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")+"</span>":M.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/g,'$1<span style="color:'+U.danger+'">$2</span>').replace(/^(\s*)(bl|deb)(?=\s|$)/g,'$1<span style="color:'+U.read+'">$2</span>').replace(/^(\s*)(crn|cr)(?=\s|$)/g,'$1<span style="color:'+U.create+'">$2</span>').replace(/^(\s*)(end)(?=\s|$)/g,'$1<span style="color:'+U.create+'">$2</span>').replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/g,'$1<span style="color:'+U.query+'">$2</span>').replace(/\$(\w+)/g,'<span style="color:'+U.variable+'">$$$1</span>').replace(/\b(func|endfunc)\b/g,'<span style="color:'+U.func+'">$1</span>').replace(/^(\s*)(if|else|fi|for|done)\b/g,'$1<span style="color:'+U.control+'">$2</span>'):M.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")});z.innerHTML=R.join(`
`),B.appendChild(z),T.replaceWith(B),r.textContent="✏️ Edit",g.querySelectorAll(".xterm-code-run, .xterm-code-copy").forEach(M=>{M.style.display=""})}else{const B=g==null?void 0:g.querySelector("code");if(!B)return;const z=B.parentElement,Y=z.offsetHeight||z.scrollHeight,k=document.createElement("textarea");k.value=B.textContent,k.className="xterm-code-textarea",k.style.height=Y+"px",k.style.maxHeight="600px",z.replaceWith(k),k.focus({preventScroll:!0}),r.textContent="✅ Done",g.querySelectorAll(".xterm-code-run, .xterm-code-copy").forEach(R=>{R.style.display="none"})}}}),document.querySelectorAll(".xterm-code-run:not(.xterm-run-init)").forEach(r=>{r.classList.add("xterm-run-init"),r.onclick=()=>{var T,B;const g=(T=r.closest(".xterm-code-block"))==null?void 0:T.querySelector("code");g&&((B=ae.current)==null||B.call(ae,g.textContent))}})},[L,H]);const l=s.useCallback((r,g,T)=>{var z,Y;C(!0),Z(k=>[...k,{role:"ai",text:`⚙️ Auto-running Step: ${g}...`,html:`<div style="color:#3fb950;padding:4px 0">⚙️ <b>Auto-running Step: ${g}</b>...</div>`}]);const B="-".repeat(((z=O.current)==null?void 0:z.cols)||38);(Y=O.current)==null||Y.write(`\r
\x1B[90m${B}\r
Turn ${me.current} · ${g}\r
${B}\x1B[0m\r
`),e(r,k=>{var R;C(!1),k&&((R=O.current)==null||R.write(`\x1B[90m${k.replace(/\n/g,`\r
`)}\x1B[0m\r
`)),T(k)},!0)},[e]),i=s.useCallback((r,g)=>{if(g>=r.length)return;const T=r[g];l(T.code,`${T.num} - ${T.label}`,B=>{const z=T.label==="CHECK"&&r.length===1,Y=`#WORKFLOW_ANALYSIS_REQUEST
Step ${T.num} (${T.label}) was auto-executed.
Executed commands:
${T.code}
Terminal output:
${B}

Analyze the output:
- If this step SUCCEEDED and there are remaining steps (e.g. CONFIGURE or VERIFY), output the next step code using #WORKFLOW_STEP_N_LABEL format.
- If this step FAILED or shows an error/abnormal state, output a #WORKFLOW_STEP_FIX block with corrective commands for the user to review and run manually.
- If you need information from the user to proceed, output ONLY: #USER_INPUT_REQUIRED: [what is needed]${z?`
- This was a READ-ONLY check. Do NOT generate CONFIGURE or VERIFY steps. If issues are found, output a #WORKFLOW_STEP_FIX block with recommended fix commands.`:""}`;xe.current(Y,{silent:!0}).then(k=>{var E;if(!k||Pt(k))return;const M=Xe(k),N=Se.current?M.filter(ne=>ne.num>T.num):[];N.length>0&&!N.every(ne=>ne.label==="FIX")&&((E=ve.current)==null||E.call(ve,N,0))})})},[l]);ve.current=i;const A=s.useCallback(r=>{var T,B;const g=Xe(r);if(g.length>0){const z=Se.current?g:g.filter(Y=>Y.label!=="CONFIGURE");i(z,0)}else{C(!0);const z="-".repeat(((T=O.current)==null?void 0:T.cols)||38);(B=O.current)==null||B.write(`\r
\x1B[90m${z}\r
Turn ${me.current} · Run\r
${z}\x1B[0m\r
`),e(r,Y=>{var R;C(!1),Y&&((R=O.current)==null||R.write(`\x1B[90m${Y.replace(/\n/g,`\r
`)}\x1B[0m\r
`));const k=`The following Moshell commands were executed in the terminal. Please analyze the output and determine if the configuration was successful. If it failed, provide corrected commands.

Executed commands:
${r}

Terminal output:
${Y}`;xe.current(k,{silent:!0})},!0)}},[e,i]);ae.current=A;const Q=(r,{silent:g=!1,autoRun:T=!1}={})=>{var z,Y;const B=J.current;if(!B||B.readyState!==WebSocket.OPEN||!r.trim())return Promise.resolve(null);if(!g){me.current+=1;const k="-".repeat(((z=O.current)==null?void 0:z.cols)||38);(Y=O.current)==null||Y.write(`\r
\x1B[90m${k}\r
Turn ${me.current}\r
${k}\x1B[0m\r
\x1B[33m❯ ${r}\x1B[0m\r
`)}return fe.current="",B._silentRequest=g,Z(k=>[...k,{role:"user",text:r},{role:"ai",text:""}]),G(!0),new Promise(k=>{var N,E,ne;const R=B._onDoneResolve;B._onDoneResolve=ce=>{B._onDoneResolve=R,k(ce)};const M={type:"question",text:r,eid:((N=Ge())==null?void 0:N.eid)||((E=Ge())==null?void 0:E.username)||"",sessionId:q.current,chatHistory:I.current,agent:ee.current,llm:te.current,maxTokens:((ne=Ie.find(ce=>ce.value===te.current))==null?void 0:ne.maxTokens)||2e5};B.send(JSON.stringify(M))})};xe.current=Q;const re=()=>{if(!b.trim())return;const r=b.trim();F(""),Q(r,{autoRun:!0})},ye=()=>{var r;(r=de.current)==null||r.abort()};s.useEffect(()=>{!p&&c.current&&(c.current.style.width="")},[p]);const ge=s.useCallback(r=>{var Y;r.preventDefault();const g=r.clientX,T=((Y=c.current)==null?void 0:Y.offsetWidth)??650;c.current.style.transition="none",document.querySelector("[data-active-pane]"),d==null||d("suppress",!0);const B=k=>{const R=Math.max(200,Math.min(800,T+g-k.clientX));c.current.style.width=R+"px"},z=()=>{c.current.style.transition="",window.removeEventListener("mousemove",B),window.removeEventListener("mouseup",z),document.body.style.cursor="",document.body.style.userSelect="",d==null||d("suppress",!1),window.dispatchEvent(new Event("resize"))};document.body.style.cursor="ew-resize",document.body.style.userSelect="none",window.addEventListener("mousemove",B),window.addEventListener("mouseup",z)},[d]);return t.jsx("div",{ref:c,className:`${f.chatPanel} ${p?"chat-open":"chat-closed"}`,style:{transition:v?void 0:"none"},onTransitionEnd:()=>{if(window.dispatchEvent(new Event("resize")),p&&u==="web"){const r=be.current;r&&(r.scrollTop=r.scrollHeight)}},children:t.jsxs("div",{className:f.chatBody,children:[t.jsx("div",{className:f.chatResizeHandle,onMouseDown:ge}),u==="web"&&t.jsxs("div",{className:f.chatHeader,children:[t.jsx(Oe,{size:"small",value:w,onChange:j,style:{width:160},options:P.map(r=>{const g=ke.find(T=>T.frontend.replace("@","")===r.key_word);return{value:r.key_word,label:(g==null?void 0:g.backend)||r.fullName||r.name}})}),t.jsx(Oe,{size:"small",value:y,onChange:W,style:{width:180},options:Ie})]}),t.jsx("div",{ref:D,className:f.cliTermContainer,style:{visibility:u==="cli"?"visible":"hidden",position:"absolute",inset:0}}),t.jsxs("div",{ref:be,className:f.chatMessages,style:{display:u==="web"?"flex":"none"},children:[L.map((r,g)=>r.role==="user"?t.jsx("div",{className:f.chatMsgUser,children:r.text},g):t.jsxs("div",{children:[r.tokenInfo&&t.jsxs("div",{style:{fontSize:11,color:"#8b949e",padding:"2px 8px",fontFamily:"monospace"},children:["📊 Token: ",r.tokenInfo]}),!r.text&&H&&g===L.length-1?t.jsxs("div",{className:f.chatThinking,children:[t.jsx("span",{className:"dot"}),t.jsx("span",{className:"dot"}),t.jsx("span",{className:"dot"}),t.jsx("span",{children:"AI is thinking…"})]}):t.jsx("div",{className:f.chatMsgAi,dangerouslySetInnerHTML:{__html:r.html||(r.text?Le(r.text):"")}})]},g)),t.jsx("div",{ref:pe})]}),u==="web"&&t.jsx("div",{className:f.chatInput,children:t.jsxs("div",{className:f.inputWrapper,children:[t.jsx(ue.TextArea,{autoSize:{minRows:1,maxRows:4},value:b,onChange:r=>F(r.target.value),onPressEnter:r=>{r.shiftKey||(r.preventDefault(),re())},placeholder:"Ask AI… (Enter to send)",className:f.inputTextarea}),t.jsx("div",{className:f.sendBtnWrapper,children:H||X?t.jsx(se,{danger:!0,size:"small",icon:t.jsx(ct,{}),onClick:ye,className:f.sendBtn}):t.jsx(se,{type:"primary",size:"small",icon:t.jsx(dt,{}),onClick:re,className:f.sendBtn})})]})})]})})}function Dt(){const n=JSON.parse(localStorage.getItem("userInfo")||"{}").eid||"";return`${window.location.protocol==="https:"?"wss:":"ws:"}//${window.location.host}/solu/terminal/ws?eid=${encodeURIComponent(n)}`}const Ht=[{re:/\b(\d{1,3}\.){3}\d{1,3}\b/g,color:"\x1B[33m"},{re:/\b(error|fail|failed|fatal|refused|denied|timeout|unreachable)\b/gi,color:"\x1B[31m"},{re:/\b(locked|disabled|blocked|inactive|stopped|down|offline)\b/gi,color:"\x1B[31m"},{re:/\b(deactivated|out_of_service)\b/gi,color:"\x1B[91m"},{re:/\b(warn|warning|deprecated)\b/gi,color:"\x1B[33m"},{re:/\b(success|succeeded|ok|done|connected|complete|completed|enabled|active|online|up|unlocked|activated)\b/gi,color:"\x1B[32m"},{re:/\b(normal|in_service|not_barred)\b/gi,color:"\x1B[92m"},{re:/\b(info|notice|debug)\b/gi,color:"\x1B[36m"}],Ut="\x1B[0m";function Kt(n){return n.replace(/(\r?\n|[^\r\n]+)/g,e=>e===`
`||e===`\r
`||/\x1b\[/.test(e)?e:Ht.reduce((p,{re:d,color:v})=>p.replace(d,u=>`${v}${u}${Ut}`),e))}const Ne=(n,e)=>{if(!(!e||e.length>5e5))try{localStorage.setItem(n,e)}catch{}},we={sessions:[],serializeAddonMap:{}};function at(){we.sessions.length>0&&localStorage.setItem("xterm_restore_sessions",JSON.stringify(we.sessions)),Object.entries(we.serializeAddonMap).forEach(([n,e])=>{try{Ne(`xterm_content_${n}`,e.serialize())}catch{}})}const qt=s.memo(s.forwardRef(function({conn:e,visible:p,onStatusChange:d,styles:v,chatOpen:u,chatWidth:_,fontSize:m,scrollback:K},P){const f=s.useRef(null),a=s.useRef(null),x=s.useRef(null),c=s.useRef(null),w=s.useRef(null),j=s.useRef(null),y=s.useRef(null),W=s.useRef(!1),L=s.useCallback(()=>{var $;const o=c.current,h=f.current;if(!o||!h)return;const b=h.parentElement;if(!b||b.clientWidth===0||b.clientHeight===0)return;const F=o._core,H=F._renderService.dimensions.css.cell.width,G=F._renderService.dimensions.css.cell.height;if(!H||!G)return;const X=Math.max(2,Math.floor(b.clientWidth/H)),C=Math.max(1,Math.floor(b.clientHeight/G));(X!==o.cols||C!==o.rows)&&(o.resize(X,C),(($=a.current)==null?void 0:$.readyState)===WebSocket.OPEN&&a.current.send(JSON.stringify({type:"resize",cols:X,rows:C})))},[]);s.useEffect(()=>{W.current=!0;const o=setTimeout(()=>{W.current=!1,L()},400);return()=>clearTimeout(o)},[u,_,L]),s.useEffect(()=>{c.current&&x.current&&(c.current.options.fontSize=m,setTimeout(()=>L(),50))},[m,L]),s.useEffect(()=>{c.current&&(c.current.options.scrollback=K)},[K]),s.useEffect(()=>{p&&x.current&&setTimeout(()=>{var o;L(),(o=c.current)==null||o.focus()},150)},[p,L]);const Z=s.useCallback(()=>{const o=c.current,h=x.current;if(!o)return;a.current&&a.current.close(),w.current&&(w.current.dispose(),w.current=null);const b=new WebSocket(Dt());a.current=b,w.current=o.onData($=>{b.readyState===WebSocket.OPEN&&b.send($)}),b.onopen=()=>{b.send(JSON.stringify({protocol:e.protocol||"ssh",host:e.host,port:e.port||22,username:e.protocol==="telnet"?e.telnet_username||"":e.username,password:e.protocol==="telnet"?e.telnet_password||"":e.password||"",private_key:e.private_key||""})),h.fit(),b.send(JSON.stringify({type:"resize",cols:o.cols,rows:o.rows}))};const F=(e.post_commands||"").split(`
`).map($=>$.trim()).filter(Boolean);let H=!1;const G=/([\$#>%]\s*$|password[:\s]*$|username[:\s]*$|please enter[^:]*:[\s]*$|yes\/no|continue connecting)/i,X=$=>$.replace(/\x1b\[[?!]?[\d;]*[a-zA-Z]/g,"").replace(/\x1b\][^\x07]*\x07/g,""),C=($,S)=>{if(!$.length)return;const[q,...I]=$;if(q.startsWith("expect:")){const[D,O]=q.slice(7).split("|"),V=D.trim(),J=(O||"").trim();let de="";const pe=ee=>{de+=X(ee.data),de.includes(V)&&(S.removeEventListener("message",pe),S.send(J+"\r"),de="",C(I,S))};S.addEventListener("message",pe)}else{if(S.send(q+"\r"),!I.length)return;let D="";const O=V=>{D+=X(V.data),G.test(D.trimEnd())&&(S.removeEventListener("message",O),D="",C(I,S))};S.addEventListener("message",O)}};b.onmessage=$=>{if($.data.includes("[Disconnected]")){d(e.sessionId,!1),o.write($.data);return}if(o.write(Kt($.data)),y.current){const S=$.data.replace(/\x1b\[[?!]?[\d;]*[a-zA-Z]/g,"").replace(/\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)/g,"").replace(/\x1b[()][AB012]/g,"").replace(/\x1b[^\[\]()]/g,"").replace(/[\x00-\x08\x0e-\x1f\x7f]/g,"").replace(/\r\n/g,`
`).replace(/\r/g,`
`);y.current.write(S).catch(()=>{})}if($.data.includes("[Connected]")&&(d(e.sessionId,!0),!H&&F.length>0&&(H=!0,setTimeout(()=>C(F,b),800))),j.current){const S=Date.now();if(!b._lastSave||S-b._lastSave>5e3){b._lastSave=S;try{Ne(`xterm_content_${e.sessionId}`,j.current.serialize())}catch{}}}},b.onclose=$=>{var S;$.code===4403&&o.writeln(`\r
\x1B[31m⛔ Permission denied: your account does not have access to Xterm.\x1B[0m`),d(e.sessionId,!1);try{Ne(`xterm_content_${e.sessionId}`,(S=j.current)==null?void 0:S.serialize())}catch{}},b.onerror=()=>o.writeln(`\r
\x1B[31m[WebSocket Error]\x1B[0m`)},[e,d]);return s.useImperativeHandle(P,()=>({suppressResize:o=>{W.current=o},disconnect:()=>{a.current&&a.current.close()},reconnect:()=>{var o;(o=c.current)==null||o.writeln(`\r
\x1B[33m[Reconnecting...]\x1B[0m`),Z()},clear:()=>{var o;(o=c.current)==null||o.clear()},startLog:async()=>{if(y.current){try{await y.current.close()}catch{}return y.current=null,!1}try{const o=(e.label||e.host).replace(/[^a-zA-Z0-9_.-]/g,"_"),h=new Date,b=X=>String(X).padStart(2,"0"),F=`${h.getFullYear()}-${b(h.getMonth()+1)}-${b(h.getDate())}_${b(h.getHours())}-${b(h.getMinutes())}-${b(h.getSeconds())}`,H=await window.showSaveFilePicker({suggestedName:`${o}_${F}.log`,types:[{description:"Log file",accept:{"text/plain":[".log",".txt"]}}]});y.current=await H.createWritable({keepExistingData:!0});const G=await(await H.getFile()).size;return await y.current.seek(G),!0}catch{return!1}},isLogging:()=>!!y.current,sendText:o=>{const h=a.current;(h==null?void 0:h.readyState)===WebSocket.OPEN&&h.send(o)},sendTextAndCapture:(o,h,b=!1)=>{const F=a.current;if(!F||F.readyState!==WebSocket.OPEN)return;let H="";const G=`__DONE_${Date.now()}__`,X=I=>I.replace(/\x1b\[[\d;]*[a-zA-Z]/g,"").replace(/\r/g,""),C=new RegExp(`^${G}$`,"m"),$=()=>{F.removeEventListener("message",S);const I=X(H),D=C.exec(I);h(D?I.slice(0,D.index).trim():I.trim())},S=I=>{H+=I.data,C.test(X(H))&&$()};F.addEventListener("message",S),o.split(`
`).map(I=>I.trim()).filter(I=>I?b?!0:!I.startsWith("#")&&!/[\u4e00-\u9fff]/.test(I):!1).forEach(I=>F.send(I+"\r")),F.send(`print ${G}\r`)}}),[Z]),s.useEffect(()=>{const o=new Ze({cursorBlink:!0,cursorStyle:"bar",fontSize:m,fontFamily:"Menlo, Monaco, 'Courier New', monospace",theme:{background:"#0d1117",scrollbarSliderBackground:"transparent",scrollbarSliderHoverBackground:"transparent",scrollbarSliderActiveBackground:"transparent"},scrollback:K,copyOnSelect:!0,overviewRulerWidth:0}),h=new et,b=new ut;o.loadAddon(h),o.loadAddon(b),o.open(f.current),x.current=h,c.current=o,j.current=b,setTimeout(()=>h.fit(),50),o.onSelectionChange(()=>{const S=o.getSelection();S&&navigator.clipboard.writeText(S).catch(()=>{})}),we.serializeAddonMap[e.sessionId]=b;const F=localStorage.getItem(`xterm_content_${e.sessionId}`);F&&(o.write(F),o.writeln(`\r
\x1B[33m[Session restored - reconnecting...]\x1B[0m`)),Z();const H=f.current,G=S=>{S.preventDefault();const q=o.getSelection();if(q){o.paste(q);return}navigator.clipboard.readText().then(I=>{I&&o.paste(I)}).catch(()=>{})};H.addEventListener("contextmenu",G);const X=setInterval(()=>{var S;((S=a.current)==null?void 0:S.readyState)===WebSocket.OPEN&&a.current.send(JSON.stringify({type:"ping"}))},3e4),C=()=>{W.current||L()};window.addEventListener("resize",C);const $=new ResizeObserver(()=>{W.current||L()});return $.observe(f.current),()=>{var S;$.disconnect(),window.removeEventListener("resize",C),clearInterval(X),H.removeEventListener("contextmenu",G),w.current&&w.current.dispose(),(S=a.current)==null||S.close(),o.dispose(),delete we.serializeAddonMap[e.sessionId]}},[]),t.jsx("div",{ref:f,className:v.terminalCanvas,style:{width:"100%"}})})),Yt=Fe(({token:n,css:e})=>({container:e`
    margin: 0 auto;
    width: 75vw;
    overflow: auto;
    scrollbar-width: none;
    animation: slideInFromRight 0.35s ease-out forwards;
    @keyframes slideInFromRight {
      from { opacity: 0; transform: translateX(30px); }
      to { opacity: 1; transform: translateX(0); }
    }
    .page-header {
      height: 80px;
      display: flex;
      align-items: center;
      gap: 16px;
      font-size: 18px;
      font-weight: 600;
      margin-bottom: 24px;
      border-bottom: 1px solid ${n.colorBorder};
            color: ${n.pageHeaderTitleColor};
    }
  `,headerActions:e`
    position: absolute;
    right: 20px;
    display: flex;
    align-items: center;
    gap: 8px;
    button {
      height: 36px !important;
      line-height: 34px !important;
    }
    .ant-input-affix-wrapper { display: flex; align-items: center; }
    .ant-input-affix-wrapper input { line-height: 1; }
    @keyframes gradient-shift {
      0% { background-position: 0% center; }
      100% { background-position: 200% center; }
    }

    button:not(.ant-btn-default) {
      border: 1px solid transparent !important;
      background: ${n.primaryGradient};
      background-size: 100% auto !important;
      transition: transform 0.2s ease, box-shadow 0.2s ease !important;
      span {
        color: white !important;
        -webkit-text-fill-color: white !important;
        background: none !important;
        -webkit-background-clip: unset !important;
        background-clip: unset !important;
      }
      &:hover {
        background: ${n.primaryGradient} !important;
        background-size: 100% auto !important;
        border: 1px solid transparent !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
      }
      &:active {
        transform: translateY(0) !important;
        box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
      }
    }
  `,backBtn:e`
    background: rgba(59, 130, 246, 0.1) !important;
    border: 1px solid rgba(59, 130, 246, 0.3) !important;
    border-radius: 16px !important;
    padding: 0 12px !important;
    height: 28px !important;
    line-height: 26px !important;
    font-size: 12px !important;
    animation: pulse-glow 2s ease-in-out infinite;
    span {
      color: ${n.colorText} !important;
      -webkit-text-fill-color: ${n.colorText} !important;
      background: none !important;
      -webkit-background-clip: unset !important;
      background-clip: unset !important;
    }
    @keyframes pulse-glow {
      0%, 100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.2); }
      50% { box-shadow: 0 0 8px 2px rgba(59, 130, 246, 0.3); }
    }
    &:hover {
      background: rgba(59, 130, 246, 0.2) !important;
      border-color: #3b82f6 !important;
      transform: translateY(-1px) !important;
      animation: none !important;
    }
  `,connCardGrid:e`
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    max-width: 980px;
    margin: 0 auto;
  `,connCard:e`
    position: relative;
    min-height: 180px;
    border-radius: 12px;
    border: 1px solid rgba(128, 128, 128, 0.12);
    background: ${n.colorBgLayout};
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    overflow: hidden;
    cursor: pointer;
    transition: all 0.3s ease;
    opacity: 0;
    animation: slideUp 0.4s ease-out 0.3s forwards;

    @keyframes slideUp {
      from { opacity: 0; transform: translateY(20px); }
      to { opacity: 1; transform: translateY(0); }
    }

    &::before {
      content: '';
      position: absolute;
      top: 0; left: 0;
      width: 25%; height: 25%;
      background: linear-gradient(135deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
      background-size: 200% 200%;
      animation: grad 5s linear infinite;
      z-index: 2;
      clip-path: polygon(0 0, 100% 0, 100% 2px, 2px 2px, 2px 100%, 0 100%);
    }
    &::after {
      content: '';
      position: absolute;
      bottom: 0; right: 0;
      width: 25%; height: 25%;
      background: linear-gradient(315deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
      background-size: 200% 200%;
      animation: grad 5s linear infinite reverse;
      z-index: 2;
      clip-path: polygon(100% 100%, 0 100%, 0 calc(100% - 2px), calc(100% - 2px) calc(100% - 2px), calc(100% - 2px) 0, 100% 0);
    }
    @keyframes grad {
      0% { background-position: 0% 0%; }
      100% { background-position: 200% 200%; }
    }

    &:hover {
      transform: translateY(-6px);
      box-shadow: 0 12px 32px rgba(102, 126, 234, 0.15);
      border-color: rgba(102, 126, 234, 0.3);
    }

    .conn-top-bar {
      height: 10px;
      background: ${n.colorBgContainer};
    }
    .conn-body {
      padding: 16px 24px 52px;
    }
    .conn-title {
      font-size: 16px;
      font-weight: 500;
      color: ${n.colorTextDefineAgentName};
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      user-select: none;
    }
    .conn-host {
      font-size: 13px;
      color: ${n.colorTextDefineAgentDesc};
      margin-top: 6px;
      user-select: none;
    }
    .conn-meta {
      font-size: 12px;
      color: ${n.colorTextTertiary};
      margin-top: 4px;
      user-select: none;
    }
    .conn-actions {
      position: absolute;
      bottom: 0; left: 12px;
      display: flex;
      gap: 4px;
      z-index: 3;
    }
    .conn-action-btn {
      width: 36px;
      height: 36px;
      border-radius: 50%;
      background: transparent;
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.3s ease;
      .anticon { color: ${n.colorTextTertiary}; font-size: 16px; transition: color 0.2s; }
      &:hover { transform: scale(1.1); .anticon { color: #667eea; } }
      &.danger:hover { .anticon { color: #f85149; } }
    }
  `,emptyTip:e`
    color: #888;
    grid-column: 1 / -1;
    text-align: center;
    padding-top: 60px;
  `,modalFormWrap:e`
    .ant-modal-content { width: 520px; }
    .ant-input,
    .ant-input-password,
    .ant-input-number,
    .ant-input-affix-wrapper,
    .ant-select-selector,
    .ant-input-number-input {
      background-color: ${n.colorBgContainer} !important;
    }
    .ant-input-affix-wrapper,
    .ant-select-selector,
    .ant-input-number {
      height: 32px !important;
      min-height: 32px !important;
      line-height: 30px !important;
    }
    .ant-input-affix-wrapper input.ant-input {
      height: 100% !important;
      line-height: 30px !important;
    }
    .ant-input-number-handler-wrap { background-color: ${n.colorBgContainer} !important; }
    input:-webkit-autofill,
    input:-webkit-autofill:hover,
    input:-webkit-autofill:focus,
    input:-webkit-autofill:active {
      -webkit-box-shadow: 0 0 0 1000px ${n.colorBgContainer} inset !important;
      -webkit-text-fill-color: ${n.colorText} !important;
    }
  `})),lt="ssh_connections";function Gt(){try{return JSON.parse(localStorage.getItem(lt)||"[]")}catch{return[]}}function Me(n){localStorage.setItem(lt,JSON.stringify(n))}function Xt({connections:n,setConnections:e,sessions:p,onConnect:d,onBackToTerminals:v}){const{styles:u}=Yt(),{t:_}=mt(),m=(o,h)=>_(`genAi.xtermConn.${o}`,h),[K,P]=s.useState(!1),[f,a]=s.useState(null),[x,c]=s.useState("password"),[w,j]=s.useState(""),[y]=oe.useForm(),W=async()=>{try{await y.validateFields()}catch{return}const o=y.getFieldsValue();if(f){const h=n.map(b=>{if(b.id!==f.id)return b;const F={...b,...o,authType:x};return x==="password"?delete F.private_key:delete F.password,o.protocol!=="telnet"&&(delete F.telnet_username,delete F.telnet_password),F});e(h),Me(h)}else{const h={...o,id:Date.now(),authType:x};x==="password"?delete h.private_key:delete h.password,o.protocol!=="telnet"&&(delete h.telnet_username,delete h.telnet_password);const b=[...n,h];e(b),Me(b)}y.resetFields(),P(!1),a(null)},L=o=>{a(o),c(o.authType||"password"),y.setFieldsValue({label:o.label,protocol:o.protocol||"ssh",port:o.port,host:o.host,username:o.username,password:o.password,private_key:o.private_key,post_commands:o.post_commands||"",telnet_username:o.telnet_username||"",telnet_password:o.telnet_password||""}),P(!0)},Z=o=>{const h=n.filter(b=>b.id!==o);e(h),Me(h)};return t.jsxs("div",{className:u.container,children:[t.jsxs("div",{className:"page-header",children:[t.jsx("span",{children:m("title")}),p.length>0&&t.jsxs(se,{icon:t.jsx(tt,{}),onClick:v,className:u.backBtn,size:"small",type:"text",children:[m("backToTerminals")," (",p.length,")"]}),t.jsxs("div",{className:u.headerActions,children:[t.jsx(se,{type:"primary",icon:t.jsx(nt,{}),onClick:()=>P(!0),children:m("addConnection")}),t.jsx(ue,{prefix:t.jsx(ft,{style:{color:"#888"}}),placeholder:m("searchConnections"),allowClear:!0,size:"middle",value:w,onChange:o=>j(o.target.value),style:{width:200,height:36}})]})]}),t.jsxs("div",{className:u.connCardGrid,children:[n.filter(o=>{if(!w)return!0;const h=w.toLowerCase();return(o.label||"").toLowerCase().includes(h)||(o.host||"").toLowerCase().includes(h)||(o.username||"").toLowerCase().includes(h)}).map(o=>t.jsxs("div",{className:u.connCard,children:[t.jsx("div",{className:"conn-top-bar"}),t.jsxs("div",{className:"conn-body",children:[t.jsx("div",{className:"conn-title",children:o.label||`${o.username?o.username+"@":""}${o.host}`}),o.label&&t.jsx("div",{className:"conn-host",children:`${o.username?o.username+"@":""}${o.host}`}),t.jsx("div",{className:"conn-meta",children:`${(o.protocol||"ssh").toUpperCase()} · Port: ${o.port||(o.protocol==="telnet"?23:22)} · Auth: ${o.authType||"password"}`})]}),t.jsxs("div",{className:"conn-actions",children:[t.jsx("div",{className:"conn-action-btn",onClick:()=>d(o),children:t.jsx(xt,{})}),t.jsx("div",{className:"conn-action-btn",onClick:()=>L(o),children:t.jsx(gt,{})}),t.jsx("div",{className:"conn-action-btn danger",onClick:()=>De.confirm({title:m("deleteConnection"),content:m("deleteConfirm",{name:o.label||o.host}),okType:"danger",onOk:()=>Z(o.id)}),children:t.jsx(rt,{})})]})]},o.id)),n.length===0&&t.jsx("div",{className:u.emptyTip,children:m("noConnections")})]}),t.jsx(De,{title:m(f?"editConnection":"addConnection"),open:K,onOk:W,onCancel:()=>{P(!1),a(null),y.resetFields()},okText:m("save"),wrapClassName:u.modalFormWrap,width:520,children:t.jsxs(oe,{form:y,layout:"vertical",initialValues:{port:22,protocol:"ssh"},children:[t.jsxs(Ce,{gutter:16,children:[t.jsx(he,{span:12,children:t.jsx(oe.Item,{name:"label",label:m("nameOptional"),children:t.jsx(ue,{prefix:t.jsx(ht,{}),placeholder:"My Server"})})}),t.jsx(he,{span:12,children:t.jsx(oe.Item,{name:"protocol",label:m("protocol"),children:t.jsx(Oe,{suffixIcon:t.jsx(bt,{}),style:{height:32},onChange:o=>{c("password"),y.setFieldValue("port",o==="telnet"?23:22)},options:[{value:"ssh",label:"SSH"},{value:"telnet",label:"Telnet"}]})})})]}),t.jsxs(Ce,{gutter:16,children:[t.jsx(he,{span:16,children:t.jsx(oe.Item,{name:"host",label:m("host"),rules:[{required:!0}],children:t.jsx(ue,{prefix:t.jsx(yt,{}),placeholder:"192.168.1.1"})})}),t.jsx(he,{span:8,children:t.jsx(oe.Item,{name:"port",label:m("port"),children:t.jsx(wt,{prefix:t.jsx(St,{}),min:1,max:65535,style:{width:"100%",height:32}})})})]}),t.jsx(oe.Item,{noStyle:!0,shouldUpdate:(o,h)=>o.protocol!==h.protocol,children:({getFieldValue:o})=>o("protocol")==="telnet"?t.jsxs(Ce,{gutter:16,children:[t.jsx(he,{span:12,children:t.jsx(oe.Item,{name:"telnet_username",label:m("usernameOptional"),children:t.jsx(ue,{prefix:t.jsx(He,{}),placeholder:"root",autoComplete:"off"})})}),t.jsx(he,{span:12,children:t.jsx(oe.Item,{name:"telnet_password",label:m("passwordOptional"),children:t.jsx(ue.Password,{prefix:t.jsx(Ue,{}),autoComplete:"new-password"})})})]}):t.jsxs(t.Fragment,{children:[t.jsx(oe.Item,{label:m("authType"),children:t.jsx(Oe,{value:x,onChange:c,options:[{value:"password",label:"Password"},{value:"key",label:"Private Key"}]})}),t.jsxs(Ce,{gutter:16,children:[t.jsx(he,{span:12,children:t.jsx(oe.Item,{name:"username",label:m("username"),rules:[{required:!0}],children:t.jsx(ue,{prefix:t.jsx(He,{}),placeholder:"root"})})}),t.jsx(he,{span:12,children:x==="password"?t.jsx(oe.Item,{name:"password",label:m("password"),rules:[{required:!0}],children:t.jsx(ue.Password,{prefix:t.jsx(Ue,{})})}):t.jsx(oe.Item,{name:"private_key",label:m("privateKey"),rules:[{required:!0}],children:t.jsx(ue.TextArea,{rows:3,placeholder:"-----BEGIN RSA PRIVATE KEY-----"})})})]})]})}),t.jsx(oe.Item,{name:"post_commands",label:m("postCommands"),children:t.jsx(ue.TextArea,{rows:4,placeholder:`moshell 10.163.153.45
lt all
muser
muser`})})]})})]})}const Jt=Ct`
  .xterm .scrollbar.vertical { width: 4px !important; }
  .xterm .scrollbar.vertical .slider { width: 4px !important; background: #555 !important; border-radius: 2px; }
  .xterm-viewport::-webkit-scrollbar { width: 0 !important; }
  .xterm-viewport { scrollbar-width: none; }
`,ze="xterm_restore_sessions",Ve=je("userInfo"),Be=Ve?JSON.parse(Ve):{};function Qt({visible:n}){const[e,p]=s.useState(Gt),[d,v]=s.useState([]),[u,_]=s.useState(null),m=s.useRef({}),[K,P]=s.useState(!0),f=s.useRef(!1),a=s.useRef([]),x=s.useCallback(()=>{const l=localStorage.getItem(ze);if(l)try{const i=JSON.parse(l);i.length>0&&(f.current=!0,we.sessions=i,a.current=i,v([]),queueMicrotask(()=>{v(i),_(i[i.length-1].sessionId),P(!1),me()}))}catch{}},[]);s.useEffect(()=>{x();const l=()=>{f.current=!1,x()};return window.addEventListener("xterm-restore",l),()=>window.removeEventListener("xterm-restore",l)},[]);const{styles:c}=Ot(),{token:w}=vt.useToken(),[j,y]=s.useState([]),[W,L]=s.useState(new Set),[Z,o]=s.useState("web"),[h,b]=s.useState(!1),[F,H]=s.useState(650),G=s.useCallback((l,i)=>{var A;l==="suppress"?(A=m.current[u])==null||A.suppressResize(i):H(l)},[u]),[X,C]=s.useState(13),[$,S]=s.useState(5e4),[q,I]=s.useState(new Set),[D,O]=s.useState(!0),[V,J]=s.useState(null);W.has(u);const de=()=>{L(l=>{const i=new Set(l);return i.has(u)?i.delete(u):i.add(u),i})},pe=s.useCallback(l=>{v(i=>{const A=typeof l=="function"?l(i):l;return a.current=A,we.sessions=A,A.length>0?localStorage.setItem(ze,JSON.stringify(A)):localStorage.removeItem(ze),A})},[]);s.useEffect(()=>(window.__saveXtermStateBeforeLeave=at,()=>{window.__saveXtermStateBeforeLeave=null}),[]),s.useEffect(()=>{((Be==null?void 0:Be.solu_group)==="Solu-Group1"?It:Bt)().then(i=>{i.code===200&&y(i.data)})},[]);const ee=s.useRef(!1),[te,ie]=s.useState(!1),[Ee,fe]=s.useState(0);s.useEffect(()=>{ee.current&&!K&&d.length>0&&(ee.current=!1,requestAnimationFrame(()=>requestAnimationFrame(()=>ie(!0))))},[K,d.length,Ee]),s.useEffect(()=>{n&&!K&&d.length>0?me():n||ie(!1)},[n]);const me=()=>{ie(!1),ee.current=!0,fe(l=>l+1)},Se=l=>{const i=`${l.id}_${Date.now()}`;pe(A=>[...A,{sessionId:i,conn:{...l,sessionId:i},connected:!1}]),_(i),P(!1),me()},Te=l=>{localStorage.removeItem(`xterm_content_${l}`),pe(i=>{const A=i.filter(Q=>Q.sessionId!==l);return u===l&&(A.length>0?_(A[A.length-1].sessionId):(_(null),P(!0))),A})},xe=s.useCallback((l,i)=>{pe(A=>A.map(Q=>Q.sessionId===l?{...Q,connected:i}:Q))},[]),ve=s.useCallback((l,i,A=!1)=>{let Q=l;const re=[...l.matchAll(/```[\w]*\n?([\s\S]*?)```/g)].map(ge=>ge[1].trim());re.length>0?Q=re.join(`
`):A||(Q=l.replace(/[*`>~]/g,"").trim());const ye=m.current[u];ye&&(i?ye.sendTextAndCapture(Q,i,A):Q.split(`
`).forEach(ge=>ye.sendText(ge+"\r")))},[u]),[ae,be]=s.useState(null),Re=s.useRef(null);return s.useEffect(()=>{if(n===!1)return;let l=Be.eid||"";if(!l)try{l=JSON.parse(je("userInfo")||"{}").eid||""}catch{}if(!l||Re.current===l&&ae===!0)return;let i=!1;const A=(Q=2)=>{fetch(`/solu/terminal/check-permission?eid=${encodeURIComponent(l)}`).then(re=>re.json()).then(re=>{i||(Re.current=l,be(re.allowed))}).catch(()=>{i||(Q>0?setTimeout(()=>A(Q-1),1e3):be(!1))})};return A(),()=>{i=!0}},[n,ae]),ae===null?t.jsx("div",{style:{display:"flex",justifyContent:"center",alignItems:"center",height:"100vh",color:"#8b949e",fontSize:16},children:"Checking permission..."}):ae?t.jsxs("div",{style:{height:"100%",width:"100%",display:"flex",flexDirection:"column",...D&&!K?{position:"fixed",inset:0,zIndex:1e3,background:"#0d1117"}:{}},children:[t.jsx(Jt,{}),t.jsx("div",{style:{display:K||d.length===0?"block":"none",height:"100%"},children:t.jsx(Xt,{connections:e,setConnections:p,sessions:d,onConnect:Se,onBackToTerminals:()=>{P(!1),me()}})}),t.jsxs("div",{style:{display:"flex",flexDirection:"column",flex:1,minHeight:0,width:"100%",opacity:te?1:0,transform:te?"translateY(0)":"translateY(24px)",transition:te?"opacity 0.5s ease-out, transform 0.5s ease-out":"none",pointerEvents:te?"auto":"none",...(K||d.length===0)&&!te?{position:"absolute",visibility:"hidden"}:{}},children:[t.jsxs("div",{className:c.tabBar,children:[t.jsx(se,{size:"small",type:"text",icon:t.jsx(tt,{}),style:{margin:"4px 6px",color:"#888",flexShrink:0},onClick:()=>{ie(!1),P(!0)}}),d.map(l=>t.jsx($t,{trigger:["contextMenu"],open:V===l.sessionId,onOpenChange:i=>J(i?l.sessionId:null),popupRender:()=>t.jsxs("div",{style:{background:w.colorBgElevated,border:`1px solid ${w.colorBorder}`,borderRadius:6,minWidth:160,padding:"4px 0"},children:[[{key:"disconnect",icon:t.jsx(kt,{}),label:"Disconnect"},{key:"reconnect",icon:t.jsx(Et,{}),label:"Reconnect"},{key:"clear",icon:t.jsx(rt,{}),label:"Clear"}].map(i=>t.jsxs("div",{style:{display:"flex",alignItems:"center",gap:8,padding:"5px 12px",cursor:"pointer",color:w.colorText,fontSize:13},onMouseEnter:A=>A.currentTarget.style.background=w.colorFillSecondary,onMouseLeave:A=>A.currentTarget.style.background="transparent",onClick:()=>{var A,Q,re;J(null),i.key==="disconnect"?(A=m.current[l.sessionId])==null||A.disconnect():i.key==="reconnect"?((Q=m.current[l.sessionId])==null||Q.reconnect(),L(ye=>{const ge=new Set(ye);return ge.delete(l.sessionId),ge})):i.key==="clear"&&((re=m.current[l.sessionId])==null||re.clear(),localStorage.removeItem(`xterm_content_${l.sessionId}`))},children:[i.icon," ",i.label]},i.key)),t.jsx("div",{style:{borderTop:`1px solid ${w.colorBorder}`,margin:"4px 0"}}),t.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6,padding:"5px 12px"},children:[t.jsx("span",{style:{color:w.colorTextSecondary,fontSize:12,flex:1},children:"Font Size"}),t.jsx(se,{size:"small",type:"text",style:{color:w.colorTextSecondary,padding:"0 4px"},onClick:()=>C(i=>Math.max(8,i-1)),children:"−"}),t.jsx("span",{style:{color:w.colorText,fontSize:12,minWidth:18,textAlign:"center"},children:X}),t.jsx(se,{size:"small",type:"text",style:{color:w.colorTextSecondary,padding:"0 4px"},onClick:()=>C(i=>Math.min(24,i+1)),children:"+"})]}),t.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6,padding:"5px 12px"},children:[t.jsx("span",{style:{color:w.colorTextSecondary,fontSize:12,flex:1},children:"Scrollback"}),t.jsx(se,{size:"small",type:"text",style:{color:w.colorTextSecondary,padding:"0 4px"},onClick:()=>S(i=>Math.max(1e3,i-1e4)),children:"−"}),t.jsxs("span",{style:{color:w.colorText,fontSize:12,minWidth:40,textAlign:"center"},children:[($/1e3).toFixed(0),"k"]}),t.jsx(se,{size:"small",type:"text",style:{color:w.colorTextSecondary,padding:"0 4px"},onClick:()=>S(i=>Math.min(2e5,i+1e4)),children:"+"})]}),t.jsx("div",{style:{borderTop:`1px solid ${w.colorBorder}`,margin:"4px 0"}}),t.jsx("div",{style:{display:"flex",alignItems:"center",gap:8,padding:"5px 12px",cursor:"pointer",color:q.has(l.sessionId)?"#f85149":"#3fb950",fontSize:13},onMouseEnter:i=>i.currentTarget.style.background=w.colorFillSecondary,onMouseLeave:i=>i.currentTarget.style.background="transparent",onClick:async()=>{J(null);const i=m.current[l.sessionId];if(!i)return;const A=await i.startLog();I(Q=>{const re=new Set(Q);return A?re.add(l.sessionId):re.delete(l.sessionId),re})},children:q.has(l.sessionId)?t.jsxs(t.Fragment,{children:[t.jsx("span",{style:{color:"#f85149"},children:"⏹"})," Stop Log"]}):t.jsxs(t.Fragment,{children:[t.jsx("span",{style:{color:"#3fb950"},children:"⏺"})," Log to File"]})}),t.jsx("div",{style:{borderTop:`1px solid ${w.colorBorder}`,margin:"4px 0"}}),t.jsxs("div",{style:{display:"flex",alignItems:"center",gap:8,padding:"5px 12px",cursor:"pointer",color:"#f85149",fontSize:13},onMouseEnter:i=>i.currentTarget.style.background=w.colorFillSecondary,onMouseLeave:i=>i.currentTarget.style.background="transparent",onClick:()=>{J(null),Te(l.sessionId)},children:[t.jsx(Ke,{})," Close"]})]}),children:t.jsxs("div",{className:`${c.tabItem} ${u===l.sessionId?"active":""}`,onClick:()=>_(l.sessionId),children:[t.jsx("span",{style:{color:l.connected?"#3fb950":"#f85149",fontSize:10},children:"●"}),l.conn.label||(l.conn.username?`${l.conn.username}@`:"")+l.conn.host,t.jsx(Ke,{style:{fontSize:10,marginLeft:6},onClick:i=>{i.stopPropagation(),Te(l.sessionId)}})]})},l.sessionId)),t.jsx(se,{size:"small",type:"text",icon:t.jsx(nt,{}),style:{margin:"4px 6px",color:"#888",flexShrink:0},onClick:()=>P(!0),title:"Add new connection"}),t.jsx("div",{style:{flex:1}}),t.jsxs("div",{className:c.tabActions,children:[t.jsx(se,{size:"small",type:"text",icon:t.jsx("i",{className:"icon icon-ai-avatar"}),className:c.btnAsk,title:"AI Chat",onClick:de,children:"ASK"}),t.jsx(se,{size:"small",type:"text",className:`${c.btnAutoRun} ${h?c.btnAutoRunOn:c.btnAutoRunOff}`,title:h?"Auto ON: all workflow steps run automatically (click to disable)":"Auto OFF: no steps run automatically (click to enable)",onClick:()=>b(l=>!l),children:"⚡Auto"}),t.jsx(se,{size:"small",type:"text",icon:t.jsx(Tt,{}),className:c.btnMode,title:Z==="cli"?"Switch to Web mode":"Switch to CLI mode",onClick:()=>o(l=>l==="cli"?"web":"cli")}),t.jsx(se,{size:"small",type:"text",icon:D?t.jsx(Rt,{}):t.jsx(_t,{}),className:c.btnFullscreen,title:D?"Exit Fullscreen":"Fullscreen",onClick:()=>{O(l=>!l),setTimeout(()=>window.dispatchEvent(new Event("resize")),100)}})]})]}),t.jsx("div",{className:c.terminalPanes,children:d.map(l=>t.jsxs("div",{className:c.terminalPane,style:{display:u===l.sessionId?"flex":"none"},children:[t.jsx("div",{className:c.terminalPaneMain,children:t.jsx(qt,{ref:i=>{i?m.current[l.sessionId]=i:delete m.current[l.sessionId]},conn:l.conn,visible:u===l.sessionId,onStatusChange:xe,styles:c,chatOpen:u===l.sessionId&&W.has(l.sessionId),chatWidth:F,fontSize:X,scrollback:$},l.sessionId)}),t.jsx(Wt,{agents:j,onSendToTerminal:ve,open:W.has(l.sessionId),onWidthChange:G,active:u===l.sessionId,mode:Z,onModeChange:o,autoRunAll:h,pageVisible:n})]},l.sessionId))})]})]}):t.jsxs("div",{style:{display:"flex",justifyContent:"center",alignItems:"center",height:"100vh",flexDirection:"column",gap:16,paddingBottom:"20vh"},children:[t.jsx("span",{style:{color:"#f85149",fontSize:18,fontWeight:500},children:"⛔ Permission Denied"}),t.jsx("span",{style:{color:"#8b949e",fontSize:14},children:"Your account does not have access to Xterm. Please contact admin to request access."})]})}const mn=Object.freeze(Object.defineProperty({__proto__:null,default:Qt,saveXtermStateBeforeLeave:at},Symbol.toStringTag,{value:"Module"}));export{Qt as T,ke as a,on as b,an as c,pn as d,ot as e,dn as f,rn as g,un as h,ln as i,tn as j,$e as k,sn as l,mn as m,nn as r,cn as s};
