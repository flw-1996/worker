import { useEffect, useLayoutEffect, useRef, useState, useCallback } from "react";
import { Button, Input, Select } from "antd";
import { SendOutlined, StopOutlined } from "@ant-design/icons";
import { searchChatMcg, addSession, xtermChatStream } from "@/servers/api/bai";
import { agentMap, xtermLlmList } from "@/views/home/components/Search/model";
import { getStorage } from "@/utils/storage";
import { useChatStyles, MOSHELL_COLORS } from "./chatStyle.jsx";
import markdownit from "markdown-it";
import { Terminal } from "@xterm/xterm";
import { FitAddon } from "@xterm/addon-fit";
import "@xterm/xterm/css/xterm.css";

const md = markdownit({ html: true, breaks: true });
let _blockCounter = 0;

const HEADING_INDENT = { 1: 10, 2: 8, 3: 6, 4: 4, 5: 2, 6: 2 };
function addHeadingIndent(html) {
  // After each </hN>, open an indent div; before each <hN> or at end, close it
  let depth = 0;
  return html
    .replace(/<\/h([1-6])>/g, (_, n) => { depth = parseInt(n); return `</h${n}><div class="md-indent" style="padding-left:${HEADING_INDENT[n]}px">`; })
    .replace(/<h([1-6])[ >]/g, (m) => { return depth > 0 ? `</div>${m}` : m; })
    + (depth > 0 ? '</div>' : '');
}

function decodeHtmlEntities(text) {
  let s = text;
  // Decode up to 2 rounds to handle double-escaped entities (e.g. &amp;quot; → &quot; → ")
  for (let i = 0; i < 2; i++) {
    const prev = s;
    s = s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
    if (s === prev) break;
  }
  return s;
}

const WORKFLOW_BANNERS = [
  { re: /^#WORKFLOW_ANALYSIS[:\s]*/gm,      cls: 'wf-analysis',  icon: '🔍', label: 'Analysis' },
  { re: /^#WORKFLOW_STEP_1_CHECK[:\s]*/gm,  cls: 'wf-check',     icon: '📋', label: 'Step 1 · Check' },
  { re: /^#WORKFLOW_STEP_2_CONFIGURE[:\s]*/gm, cls: 'wf-configure', icon: '⚙️', label: 'Step 2 · Configure' },
  { re: /^#WORKFLOW_STEP_3_VERIFY[:\s]*/gm, cls: 'wf-verify',    icon: '✅', label: 'Step 3 · Verify' },
  { re: /^#WORKFLOW_STEP_FIX[:\s]*/gm,      cls: 'wf-fix',       icon: '🔧', label: 'Fix' },
  { re: /^#USER_INPUT_REQUIRED[:\s]*(.*)$/gm, cls: 'wf-input',   icon: '💬', label: 'User Input Required', captureContent: true },
  { re: /^#AUTO_RUN_SAFE\s*$/gm, cls: null, icon: '', label: '' },
];

function preprocessAiText(text) {
  // Convert <USED_TEMPLATE>...</USED_TEMPLATE> into a used-template fence for display
  // Prompt now enforces this exact format with no nested ``` fences inside
  let t = text.replace(
    /<USED_TEMPLATE>([\s\S]*?)<\/USED_TEMPLATE>/g,
    (_, inner) => {
      const decoded = inner.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"');
      return '\n```used-template\n' + decoded.replace(/^```\w*\s*$/gm, '').trim() + '\n```\n';
    }
  );
  // Fallback: strip any residual Template Name/Content lines AI may still output
  t = t.replace(/^(Template Name:|Template Content:).*$\n?/gm, '');
  // Normalize: ensure #MOSHELL_CODE_STOP is always followed by a newline
  t = t.replace(/#MOSHELL_CODE_STOP([^\n])/g, '#MOSHELL_CODE_STOP\n$1');
  // Fallback: if moshell fence blocks appear AFTER the main #MOSHELL_CODE_START block, merge them into one used-template
  {
    const mainBlockEnd = t.indexOf('#MOSHELL_CODE_STOP');
    if (mainBlockEnd > 0) {
      const fenceRe = /```(?:moshell|text|)\r?\n([\s\S]*?)```/g;
      const extraBlocks = [];
      let m;
      while ((m = fenceRe.exec(t)) !== null) {
        if (m.index > mainBlockEnd && !/^\s*#MOSHELL_CODE_START/m.test(m[1])) {
          extraBlocks.push({ start: m.index, end: m.index + m[0].length, inner: m[1].replace(/^```\w*\s*$/gm, '').trim() });
        }
      }
      if (extraBlocks.length > 0) {
        const merged = extraBlocks.map(b => b.inner).join('\n');
        // Remove all extra blocks from text, then append single used-template
        let cleaned = t;
        for (let i = extraBlocks.length - 1; i >= 0; i--) {
          cleaned = cleaned.slice(0, extraBlocks[i].start) + cleaned.slice(extraBlocks[i].end);
        }
        t = cleaned.trimEnd() + '\n\n```used-template\n' + merged + '\n```\n';
      }
    }
  }
  // Fallback: wrap everything after the last closing ``` fence as a used-template block
  // (handles cases where AI ignores XML format and dumps template content after main code)
  {
    const lastFenceClose = (() => {
      let idx = -1, pos = 0;
      while ((pos = t.indexOf('\n```', pos)) !== -1) { idx = pos; pos += 4; }
      return idx;
    })();
    if (lastFenceClose > 0) {
      const lineEnd = t.indexOf('\n', lastFenceClose + 1);
      if (lineEnd > 0) {
        const after = t.slice(lineEnd + 1).trim();
        if (after.length > 10) {
          t = t.slice(0, lineEnd + 1) + '\n```used-template\n' + after.replace(/^```\w*\s*$/gm, '') + '\n```\n';
        }
      }
    }
  }
  // Convert bare #MOSHELL_CODE_START...#MOSHELL_CODE_STOP to ```moshell fence
  t = t.replace(
    /(```[\s\S]*?```)|#MOSHELL_CODE_START([\s\S]*?)#MOSHELL_CODE_STOP/g,
    (match, fenced, inner) => fenced !== undefined ? fenced : '```moshell\n#MOSHELL_CODE_START' + inner + '#MOSHELL_CODE_STOP\n```'
  );
  // Wrap bare Moshell command blocks (outside fences) into ```moshell fences
  // A "bare block" = 2+ consecutive lines starting with known Moshell commands
  const MOSHELL_LINE_RE = /^\s*(#function:|set |get |pr |st |lt |acc |accn |ala |al |cr |crn |bl |deb |confb[+-]|gs[+-]|unset |func |endfunc|for |done|if |fi |mo |cv |mMimo)/;
  const fenceProtected = [];
  t = t.replace(/```[\s\S]*?```/g, (m) => { fenceProtected.push(m); return `\x00FP${fenceProtected.length - 1}\x00`; });
  const tLines = t.split('\n');
  const outLines = [];
  let i = 0;
  while (i < tLines.length) {
    if (MOSHELL_LINE_RE.test(tLines[i])) {
      const start = i;
      while (i < tLines.length && (MOSHELL_LINE_RE.test(tLines[i]) || tLines[i].trim() === '')) i++;
      // Only wrap if block has at least 2 non-empty lines
      const block = tLines.slice(start, i);
      const nonEmpty = block.filter(l => l.trim()).length;
      if (nonEmpty >= 2) {
        outLines.push('```moshell', ...block, '```');
      } else {
        outLines.push(...block);
      }
    } else {
      outLines.push(tLines[i++]);
    }
  }
  t = outLines.join('\n').replace(/\x00FP(\d+)\x00/g, (_, i) => fenceProtected[parseInt(i)]);
  // Protect code blocks from entity decoding and banner replacement
  const blocks = [];
  const protected_ = t.replace(/```[\s\S]*?```/g, (m) => { blocks.push(m); return `\x00BLOCK${blocks.length - 1}\x00`; });
  let out = decodeHtmlEntities(protected_);
  for (const { re, cls, icon, label, captureContent } of WORKFLOW_BANNERS) {
    re.lastIndex = 0;
    out = cls === null
      ? out.replace(re, '')
      : out.replace(re, (match, content) => {
          const extra = captureContent && content ? `<div style="margin-top:4px;font-weight:normal;font-size:12px">${content.trim()}</div>` : '';
          return `<div class="wf-banner ${cls}">${icon} <strong>${label}</strong>${extra}</div>\n\n`;
        });
  }
  // Restore code blocks
  return out.replace(/\x00BLOCK(\d+)\x00/g, (_, i) => blocks[parseInt(i)]);
}

md.renderer.rules.fence = function (tokens, idx) {
  const token = tokens[idx];
  const info = token.info ? md.utils.unescapeAll(token.info).trim() : '';
  const langName = info.split(/\s+/g)[0] || 'text';
  const rawContent = token.content;
  const blockId = 'xterm-block-' + (++_blockCounter);

  const lines = rawContent.split('\n').filter(l => !/^#WORKFLOW_STEP_\w+/.test(l.trim()));
  const content = lines.join('\n');
  const hasMoshellStart = lines.some(l => l.trim() === '#MOSHELL_CODE_START');
  const hasMoshellCmd = /^\s*(pr|st|get|set|lt|acc|accn|ala|al |confb[+-]|gs[+-]|unset|func|for |if |mo |cv |cr |crn |bl |deb |mMimo|#function:)/.test(content);
  const isMoshell = langName === 'moshell' || langName === 'text' && (hasMoshellStart || hasMoshellCmd) || hasMoshellStart;

  const header = (lang, stepType = '', showRun = false) =>
    `<div class="xterm-code-header"><span class="xterm-code-lang">${lang}</span><div class="xterm-code-actions">${showRun ? `<button class="xterm-code-run" data-block="${blockId}">▶ Run</button><button class="xterm-code-edit">✏️ Edit</button>` : ''}<button class="xterm-code-copy">&#128203; Copy</button></div></div>`;

  if (langName === 'used-template') {
    const filtered = lines.filter(l => !/^\s*(<\/?TEXT>|<!--.*-->|&lt;\/?TEXT&gt;|&lt;!--.*--&gt;)\s*$/.test(l));
    const highlighted = filtered.map(line => {
      const t = line.trim();
      if (t === '# ---') return '<hr style="border:none;border-top:1px solid #5a4a00;margin:6px 0">';
      if (t.startsWith('#')) return '<span style="color:' + MOSHELL_COLORS.comment + ';font-style:italic">' + md.utils.escapeHtml(line) + '</span>';
      return md.utils.escapeHtml(line)
        .replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.danger + '">$2</span>')
        .replace(/^(\s*)(bl|deb)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.read + '">$2</span>')
        .replace(/^(\s*)(crn|cr)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.create + '">$2</span>')
        .replace(/^(\s*)(end)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.create + '">$2</span>')
        .replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.query + '">$2</span>')
        .replace(/\$(\w+)/g, '<span style="color:' + MOSHELL_COLORS.variable + '">$$$1</span>')
        .replace(/\b(func|endfunc)\b/g, '<span style="color:' + MOSHELL_COLORS.func + '">$1</span>')
        .replace(/^(\s*)(if|else|fi|for|done)\b/g, '$1<span style="color:' + MOSHELL_COLORS.control + '">$2</span>');
    });
    const tmplHeader = `<summary class="xterm-code-header xterm-template-header"><span class="xterm-code-lang">📎 USED MOSHELL TEMPLATE</span><div class="xterm-code-actions"><button class="xterm-code-copy" onclick="event.stopPropagation()">&#128203; Copy</button></div></summary>`;
    return `<details class="xterm-code-block xterm-template-block" id="${blockId}">${tmplHeader}<pre><code>${highlighted.join('\n')}</code></pre></details>\n`;
  }

  if (isMoshell) {
    // Detect workflow step type from preceding marker in content
    const stepMatch = content.match(/#WORKFLOW_STEP_(?:\d+_(\w+)|FIX)/);
    const stepType = stepMatch ? (stepMatch[1] || 'FIX') : '';
    let inBlock = langName === 'moshell';
    const highlighted = lines.map(line => {
      const t = line.trim();
      if (t === '#MOSHELL_CODE_START') { inBlock = true; return '<span style="color:#808080;font-style:italic">' + md.utils.escapeHtml(line) + '</span>'; }
      if (t === '#MOSHELL_CODE_STOP')  { inBlock = false; return '<span style="color:#808080;font-style:italic">' + md.utils.escapeHtml(line) + '</span>'; }
      if (!inBlock) return md.utils.escapeHtml(line);
      if (t.startsWith('#')) return '<span style="color:' + MOSHELL_COLORS.comment + ';font-style:italic">' + md.utils.escapeHtml(line) + '</span>';
      return md.utils.escapeHtml(line)
        .replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.danger + '">$2</span>')
        .replace(/^(\s*)(bl|deb)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.read + '">$2</span>')
        .replace(/^(\s*)(crn|cr)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.create + '">$2</span>')
        .replace(/^(\s*)(end)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.create + '">$2</span>')
        .replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.query + '">$2</span>')
        .replace(/\$(\w+)/g, '<span style="color:' + MOSHELL_COLORS.variable + '">$$$1</span>')
        .replace(/\b(func|endfunc)\b/g, '<span style="color:' + MOSHELL_COLORS.func + '">$1</span>')
        .replace(/^(\s*)(if|else|fi|for|done)\b/g, '$1<span style="color:' + MOSHELL_COLORS.control + '">$2</span>');
    });
    return `<div class="xterm-code-block" id="${blockId}" data-step="${stepType}">${header('MOSHELL', stepType, true)}<pre><code>${highlighted.join('\n')}</code></pre></div>\n`;
  }

  return `<div class="xterm-code-block" id="${blockId}">${header(md.utils.escapeHtml(langName.toUpperCase()), '', false)}<pre><code>${md.utils.escapeHtml(content)}</code></pre></div>\n`;
};

const _WF_ANSI = {
  WORKFLOW_ANALYSIS:        '\x1b[1m\x1b[35m🔍 Analysis\x1b[0m',
  WORKFLOW_STEP_1_CHECK:    '\x1b[1m\x1b[36m📋 Step 1 · Check\x1b[0m',
  WORKFLOW_STEP_2_CONFIGURE:'\x1b[1m\x1b[33m⚙️  Step 2 · Configure\x1b[0m',
  WORKFLOW_STEP_3_VERIFY:   '\x1b[1m\x1b[32m✅ Step 3 · Verify\x1b[0m',
  WORKFLOW_STEP_FIX:        '\x1b[1m\x1b[31m🔧 Fix\x1b[0m',
  USER_INPUT_REQUIRED:      '\x1b[1m\x1b[93m💬 Input Required\x1b[0m',
};

function moshellLineAnsi(line) {
  const R = '\x1b[0m';
  const t = line.trim();
  if (t === '#MOSHELL_CODE_START' || t === '#MOSHELL_CODE_STOP') return '\x1b[90m' + line + R;
  if (t.startsWith('#')) return '\x1b[90m\x1b[3m' + line + R;
  return line
    .replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/, '$1\x1b[38;5;203m$2' + R)
    .replace(/^(\s*)(bl|deb)(?=\s|$)/, '$1\x1b[38;5;150m$2' + R)
    .replace(/^(\s*)(crn|cr)(?=\s|$)/, '$1\x1b[38;5;214m$2' + R)
    .replace(/^(\s*)(end)(?=\s|$)/, '$1\x1b[38;5;214m$2' + R)
    .replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/, '$1\x1b[38;5;81m$2' + R)
    .replace(/\$(\w+)/g, '\x1b[38;5;39m$$$1' + R)
    .replace(/\b(func|endfunc)\b/g, '\x1b[35m$1' + R)
    .replace(/^(\s*)(if|else|fi|for|done)\b/, '$1\x1b[33m$2' + R);
}

// Markdown → ANSI escape codes for xterm rendering
// Returns { text: string, moshellBlocks: [{startLine, endLine, code}] }
function mdToAnsi(text) {
  // Convert <USED_TEMPLATE> blocks into ```used-template fences for ANSI rendering
  text = text.replace(
    /<USED_TEMPLATE>([\s\S]*?)<\/USED_TEMPLATE>/g,
    (_, inner) => {
      const decoded = inner.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"');
      return '\n```used-template\n' + decoded.replace(/^```\w*\s*$/gm, '').trim() + '\n```\n';
    }
  );
  text = text.replace(/^(Template Name:|Template Content:).*$\n?/gm, '').trimEnd();
  // Decode HTML entities first (kiro-cli may output &quot; &lt; etc.)
  text = text.replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
  // Normalize bare #MOSHELL_CODE_START...#MOSHELL_CODE_STOP into ```moshell fence
  text = text.replace(
    /(```[\s\S]*?```)|#MOSHELL_CODE_START([\s\S]*?)#MOSHELL_CODE_STOP/g,
    (match, fenced, inner) => fenced !== undefined ? fenced : '```moshell\n#MOSHELL_CODE_START' + inner + '#MOSHELL_CODE_STOP\n```'
  );
  const R = '\x1b[0m';
  const lines = text.split('\n');
  const out = [];
  const moshellBlocks = [];
  let inCode = false, codeLang = '', inMoshell = false;
  let moshellStart = -1, moshellCodeLines = [];
  for (let i = 0; i < lines.length; i++) {
    let l = lines[i];
    if (/^```/.test(l)) {
      if (!inCode) {
        inCode = true;
        codeLang = l.slice(3).trim();
        inMoshell = codeLang === 'moshell';
        const isTemplate = codeLang === 'used-template';
        if (inMoshell) {
          moshellStart = out.length;
          moshellCodeLines = [];
          out.push('\x1b[48;5;236m\x1b[90m── moshell ──' + R);
        } else if (isTemplate) {
          out.push('\x1b[48;5;58m\x1b[33m📎 USED MOSHELL TEMPLATE' + R);
        } else {
          out.push('\x1b[48;5;236m\x1b[90m── ' + (codeLang || 'code') + ' ──' + R);
        }
      } else {
        inCode = false;
        if (inMoshell) {
          out.push('\x1b[48;5;236m\x1b[90m────────' + R);
          moshellBlocks.push({ headerLine: moshellStart, footerLine: out.length - 1, code: moshellCodeLines.join('\n') });
        } else {
          out.push('\x1b[48;5;236m\x1b[90m────────' + R);
        }
        inMoshell = false;
      }
      continue;
    }
    if (inCode) {
      if (inMoshell) {
        if (!/^#WORKFLOW_STEP_\w+/.test(l.trim())) moshellCodeLines.push(l);
        else continue;
      }
      const isTemplate = codeLang === 'used-template';
      out.push(isTemplate ? moshellLineAnsi(l) : (inMoshell ? moshellLineAnsi(l) : '\x1b[38;5;222m' + l + R));
      continue;
    }
    // workflow banners
    const wfMatch = l.match(/^#(WORKFLOW_\w+|USER_INPUT_REQUIRED)[:\s]*(.*)/);
    if (wfMatch && _WF_ANSI[wfMatch[1]]) {
      out.push(_WF_ANSI[wfMatch[1]]);
      if (wfMatch[2].trim()) out.push(wfMatch[2].trim());
      continue;
    }
    // headings
    if (/^### /.test(l)) { out.push('\x1b[1m\x1b[36m' + l.slice(4) + R); continue; }
    if (/^## /.test(l))  { out.push('\x1b[1m\x1b[96m' + l.slice(3) + R); continue; }
    if (/^# /.test(l))   { out.push('\x1b[1m\x1b[97m' + l.slice(2) + R); continue; }
    if (/^[*-] /.test(l)) { l = '  \x1b[32m•\x1b[0m ' + l.slice(2); }
    else if (/^\d+\.\s/.test(l)) { l = '  \x1b[32m' + l.match(/^\d+/)[0] + '.\x1b[0m' + l.replace(/^\d+\./, ''); }
    l = l.replace(/\*\*(.+?)\*\*/g, '\x1b[1m$1' + R);
    l = l.replace(/`([^`]+)`/g, '\x1b[38;5;222m$1' + R);
    out.push(l);
  }
  return { text: out.join('\r\n'), moshellBlocks };
}

function renderAiText(text) {
  let t = text;
  const moshellOpen = (t.match(/#MOSHELL_CODE_START/g) || []).length;
  const moshellClose = (t.match(/#MOSHELL_CODE_STOP/g) || []).length;
  if (moshellOpen > moshellClose) t += '\n#MOSHELL_CODE_STOP';
  const fenceCount = (t.match(/^```/gm) || []).length;
  if (fenceCount % 2 !== 0) t += '\n```';
  return md.render(preprocessAiText(t));
}
const getUserInfo = () => { try { const s = getStorage('userInfo'); return s ? JSON.parse(s) : {}; } catch { return {}; } };

const xtermOnlyAgents = agentMap.filter(a => a.xtermOnly);
const xtermOnlyKeys = new Set(xtermOnlyAgents.map(a => a.frontend.replace('@', '')));
// Map DB key_word (e.g. "mcg-coder") → frontend key (e.g. "moshell-coder")
const xtermKeywordMap = Object.fromEntries(
  xtermOnlyAgents.filter(a => a.dbKeyword).map(a => [a.dbKeyword, a.frontend.replace('@', '')])
);

// Parse #WORKFLOW_STEP_N_LABEL ... ``` code ``` blocks from AI text
// Step marker is always OUTSIDE and BEFORE the code block (enforced by prompt)
const parseWorkflowSteps = (text) => {
  const steps = [];
  const seen = new Set();
  const stepRegex = /#WORKFLOW_STEP_(?:(\d+)_(\w+)|FIX)[\s\S]*?```[\w]*\n([\s\S]*?)```/g;
  let match;
  while ((match = stepRegex.exec(text)) !== null) {
    const num = match[1] ? parseInt(match[1]) : 0;
    const label = match[2] || 'FIX';
    const key = `${num}-${label}`;
    if (!seen.has(key)) { seen.add(key); steps.push({ num, label, code: match[3].trim() }); }
  }
  steps.sort((a, b) => a.num - b.num);
  return steps;
};

const extractUserInputRequired = (text) => {
  const m = text.match(/#USER_INPUT_REQUIRED:\s*(.+)/);
  return m ? m[1].trim() : null;
};

const _getXtermEid = () => (JSON.parse(getStorage("userInfo") || "{}")).eid || "";
const WS_KIROCLI_RAW =
  window.location.protocol === "https:"
    ? `wss://${window.location.host}/solu/kirocli/ws3`
    : `ws://${window.location.host}/solu/kirocli/ws3`;

export default function ChatPanel({ agents, onSendToTerminal, open, onWidthChange, active, mode, onModeChange, autoRunAll, pageVisible }) {
  const xtermAgents = agents
    .filter(a => xtermOnlyKeys.has(a.key_word) || a.key_word in xtermKeywordMap)
    .map(a => a.key_word in xtermKeywordMap ? { ...a, key_word: xtermKeywordMap[a.key_word] } : a);
  const { styles } = useChatStyles();
  const [width, setWidth] = useState(520);
  const panelRef = useRef(null);
  const [agentKey, setAgentKey] = useState("moshell-coder");
  const [selectedLlm, setSelectedLlm] = useState(xtermLlmList.find(m => m.default)?.value || xtermLlmList[0]?.value);
  const [messages, setMessages] = useState([]);
  const [chatHistory, setChatHistory] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [waitingOutput, setWaitingOutput] = useState(false);

  const [sessionId, setSessionId] = useState(null);
  const sessionIdRef = useRef(null);
  const chatHistoryRef2 = useRef([]);  // persisted chat history for ws3
  useEffect(() => { sessionIdRef.current = sessionId; }, [sessionId]);
  // CLI mode state
  const cliTermDomRef = useRef(null);     // DOM node for xterm
  const cliTermObjRef = useRef(null);     // Terminal instance
  const cliFitRef = useRef(null);
  const cliWsRef = useRef(null);
  const abortRef = useRef(null);
  const bottomRef = useRef(null);
  const agentKeyRef = useRef(agentKey);
  const selectedLlmRef = useRef(selectedLlm);
  const chatHistoryRef = useRef(chatHistory);
  useEffect(() => { agentKeyRef.current = agentKey; }, [agentKey]);
  useEffect(() => { selectedLlmRef.current = selectedLlm; }, [selectedLlm]);
  useEffect(() => { chatHistoryRef.current = chatHistory; }, [chatHistory]);

  const openedTemplateBlocks = useRef(new Set());  // track user-opened template block IDs
  const cliAnswerRef = useRef('');  // CLI-only raw text accumulator
  const cliFirstChunkRef = useRef(false);  // whether first chunk has been written
  const cliTurnRef = useRef(0);  // conversation turn counter
  const autoRunRef = useRef(false);  // whether to auto-run after AI response
  const autoRunAllRef = useRef(autoRunAll);
  useEffect(() => { autoRunAllRef.current = autoRunAll; }, [autoRunAll]);
  const modeRef = useRef(mode);
  useEffect(() => { modeRef.current = mode; }, [mode]);

  // Init xterm once when panel first opens in CLI mode
  useEffect(() => {
    if (!open || !pageVisible || !cliTermDomRef.current || cliTermObjRef.current) return;
    const term = new Terminal({
      cursorBlink: true, cursorStyle: 'bar', fontSize: 13,
      fontFamily: "Menlo, Monaco, 'Courier New', monospace",
      allowProposedApi: true,
      theme: { 
        background: '#0d1117',
        foreground: '#c9d1d9',
        cursor: '#c9d1d9',
        selection: '#264f78'
      },
      scrollback: 5000,
      allowTransparency: false,
    });
    const fit = new FitAddon();
    term.loadAddon(fit);
    term.open(cliTermDomRef.current);
    setTimeout(() => {
      fit.fit();
      term.focus();
    }, 100);
    cliTermObjRef.current = term;
    cliFitRef.current = fit;

    // WS3: raw bytes passthrough — server handles echo, prompt, RAG
    const ws = new WebSocket(`${WS_KIROCLI_RAW}?agent=${encodeURIComponent(agentKeyRef.current)}&eid=${encodeURIComponent(_getXtermEid())}`);
    cliWsRef.current = ws;

    const _warnLineRe = /^\s*(⚠|WARNING|MCP).*/gim;

    ws.onmessage = (e) => {
      let msg;
      try { msg = JSON.parse(e.data); } catch { return; }
      if (msg.type === 'status') {
        const statusText = msg.text || '';
        term.write(`\r\n\x1b[36m${statusText}\x1b[0m\r\n`);
        setMessages(prev => {
          const copy = [...prev];
          if (copy.length && copy[copy.length-1].role === 'ai' && !copy[copy.length-1].text)
            copy[copy.length-1] = { ...copy[copy.length-1], text: '', html: `<div class="ai-status">${statusText}</div>`, isStatus: true };
          return copy;
        });
      } else if (msg.type === 'token_info') {
        const t = msg.text || '';
        term.write(`\x1b[90m📊 Token: ${t}\x1b[0m\r\n`);
        setMessages(prev => {
          const copy = [...prev];
          if (copy.length && copy[copy.length-1].role === 'ai')
            copy[copy.length-1] = { ...copy[copy.length-1], tokenInfo: t };
          return copy;
        });
      } else if (msg.type === 'chunk') {
        const text = msg.text || '';
        cliAnswerRef.current += text;
        setMessages(prev => {
          const copy = [...prev];
          if (!copy.length || copy[copy.length-1].role !== 'ai') return prev;
          const last = copy[copy.length-1];
          const newText = (last.isStatus ? '' : (last.text || '')) + text;
          copy[copy.length-1] = { ...last, role: 'ai', text: newText, html: modeRef.current !== 'cli' ? renderAiText(newText) : (last.html || ''), isStatus: false };
          return copy;
        });
      } else if (msg.type === 'done') {
        // Render full accumulated answer via mdToAnsi
        if (cliAnswerRef.current) {
          const { text: ansiText } = mdToAnsi(cliAnswerRef.current);
          term.write('\r\n' + ansiText + '\r\n');
          try { term.scrollToBottom(); } catch {}
        }
        // WEB: re-render final answer from full accumulated text to avoid streaming truncation
        const finalText = cliAnswerRef.current;
        cliAnswerRef.current = '';
        if (msg.sessionId) {
          setSessionId(msg.sessionId);
          sessionIdRef.current = msg.sessionId;
        }
        setMessages(prev => {
          const msgs = [...prev];
          const aiMsg = msgs[msgs.length-1]; const user = msgs[msgs.length-2];
          if (user?.role === 'user' && aiMsg?.role === 'ai') {
            const text = finalText || aiMsg.text || '';
            msgs[msgs.length-1] = { ...aiMsg, role: 'ai', text, html: renderAiText(text) };
            if (text) {
              const newEntry = { question: user.text, answer: text, status: 1, id: null };
              chatHistoryRef2.current = [...chatHistoryRef2.current, newEntry].slice(-20);
            }
          }
          return msgs;
        });
        term.write('\x1b[32m\u276f\x1b[0m '); try { term.scrollToBottom(); } catch {}
        setTimeout(() => setLoading(false), 0);
        // Resolve pending sendQuestion promise (used by executeWorkflow)
        if (ws._onDoneResolve) ws._onDoneResolve(finalText);
        if (!ws._silentRequest && finalText && autoRunAllRef.current && /#WORKFLOW_STEP_/.test(finalText))
          setTimeout(() => handleRunRef.current?.(finalText), 500);
      } else if (msg.type === 'error') {
        term.write(`\r\n\x1b[31m[Error] ${msg.text}\x1b[0m\r\n`); try { term.scrollToBottom(); } catch {}
        setMessages(prev => { const c=[...prev]; if(c.length&&c[c.length-1].role==='ai') c[c.length-1]={role:'ai',text:'[Error] '+msg.text,html:'[Error] '+msg.text}; return c; });
        setTimeout(() => setLoading(false), 0);
      } else if (msg.type === 'connected') {
        term.write('\x1b[32m\u2713 Connected\x1b[0m\r\n\x1b[32m\u276f\x1b[0m '); term.focus();
      }
    };
    let _wsReconnectFails = 0;
    ws.onclose = (ev) => {
      if (!cliTermObjRef.current) return;
      if (ev.code === 4403 || ev.code === 1006) {
        term.writeln('\r\n\x1b[31m⛔ Permission denied: your account does not have access to Xterm. Contact admin to request Solu-Group-RceRpPd2.\x1b[0m');
        return;
      }
      if (_wsReconnectFails >= 3) {
        term.writeln('\r\n\x1b[31m[Reconnect failed. Refresh the page to retry.]\x1b[0m');
        return;
      }
      _wsReconnectFails++;
      term.writeln('\r\n\x1b[33m[Reconnecting AI...]\x1b[0m');
      setTimeout(() => {
        if (!cliTermObjRef.current) return;
        const newWs = new WebSocket(`${WS_KIROCLI_RAW}?agent=${encodeURIComponent(agentKeyRef.current)}&eid=${encodeURIComponent(_getXtermEid())}`);
        cliWsRef.current = newWs;
        newWs.onmessage = ws.onmessage;
        newWs.onclose = ws.onclose;
        newWs.onerror = ws.onerror;
        newWs.onopen = () => { _wsReconnectFails = 0; };
      }, 1500);
    };
    ws.onerror = () => term.writeln('\r\n\x1b[31m[WebSocket Error]\x1b[0m');

    // CLI keyboard input → send JSON question on Enter
    let inputBuf = '';
    term.onData((data) => {
      if (ws.readyState !== WebSocket.OPEN) return;
      if (data === '\r' || data === '\n') {
        const q = inputBuf.trim(); inputBuf = '';
        term.write('\r\n');
        if (q) sendQuestionRef.current?.(q, { autoRun: true });
        else term.write('\x1b[32m\u276f\x1b[0m ');
      } else if (data === '\x7f') {
        if (inputBuf.length > 0) {
          const lastChar = [...inputBuf].slice(-1)[0];
          inputBuf = [...inputBuf].slice(0, -1).join('');
          const isWide = lastChar.codePointAt(0) > 0x2E7F;
          term.write(isWide ? '\b\b  \b\b' : '\b \b');
        }
      } else {
        inputBuf += data; term.write(data);
      }
    });
    const onResize = () => setTimeout(() => fit.fit(), 50);
    window.addEventListener('resize', onResize);
    return () => {
      window.removeEventListener('resize', onResize);
      ws.close(); cliWsRef.current = null;
      term.dispose(); cliTermObjRef.current = null;
    };
  // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open, pageVisible]);

  useEffect(() => {
    if (mode === 'cli' && cliFitRef.current && cliTermObjRef.current) {
      setTimeout(() => {
        cliFitRef.current.fit();
        cliTermObjRef.current.refresh(0, cliTermObjRef.current.rows - 1);
        cliTermObjRef.current.focus();
        cliTermObjRef.current.scrollToBottom();
      }, 100);
    }
  }, [mode, open]);

  const sendQuestionRef = useRef(null);
  const executeWorkflowRef = useRef(null);
  const handleRunRef = useRef(null);

  const chatMessagesRef = useRef(null);
  const prevMsgCountRef = useRef(0);
  useLayoutEffect(() => {
    if (mode !== 'web') return;
    const el = chatMessagesRef.current;
    if (el) el.scrollTop = el.scrollHeight;
  }, [messages, loading]);

  useEffect(() => {
    if (!open || mode !== 'web') return;
    const t = setTimeout(() => {
      const el = chatMessagesRef.current;
      if (el) el.scrollTop = el.scrollHeight;
    }, 50);
    return () => clearTimeout(t);
  }, [open, active, mode]);

  useEffect(() => {
    prevMsgCountRef.current = messages.length;
  }, [messages]);

  useEffect(() => {
    // Disable template blocks during streaming, re-enable when done
    document.querySelectorAll('details.xterm-template-block').forEach(el => {
      el.style.pointerEvents = loading ? 'none' : '';
      el.style.opacity = loading ? '0.6' : '';
    });
    // Restore open state of template details blocks after re-render
    document.querySelectorAll('details.xterm-template-block').forEach(el => {
      if (openedTemplateBlocks.current.has(el.id)) el.open = true;
      if (!el.dataset.toggleBound) {
        el.dataset.toggleBound = '1';
        el.addEventListener('toggle', () => {
          if (el.open) openedTemplateBlocks.current.add(el.id);
          else openedTemplateBlocks.current.delete(el.id);
        });
      }
    });
    document.querySelectorAll('.xterm-code-copy:not(.xterm-copy-init)').forEach(btn => {
      btn.classList.add('xterm-copy-init');
      btn.onclick = () => {
        const block = btn.closest('.xterm-code-block');
        const ta = block?.querySelector('.xterm-code-textarea');
        const code = block?.querySelector('code');
        const text = ta ? ta.value : code?.textContent;
        if (text) {
          navigator.clipboard.writeText(text).then(() => {
            btn.textContent = 'Copied!';
            setTimeout(() => { btn.innerHTML = '&#128203; Copy'; }, 2000);
          });
        }
      };
    });
    document.querySelectorAll('.xterm-code-edit:not(.xterm-edit-init)').forEach(btn => {
      btn.classList.add('xterm-edit-init');
      btn.onclick = () => {
        const block = btn.closest('.xterm-code-block');
        const ta = block?.querySelector('.xterm-code-textarea');
        if (!ta) {
          const code = block?.querySelector('code');
          if (!code) return;
          const pre = code.parentElement;
          const preH = pre.offsetHeight || pre.scrollHeight;
          const newTa = document.createElement('textarea');
          newTa.value = code.textContent;
          newTa.className = 'xterm-code-textarea';
          newTa.style.height = preH + 'px';
          newTa.style.maxHeight = '600px';
          pre.replaceWith(newTa);
          newTa.focus({ preventScroll: true });
          btn.textContent = '\u2705 Done';
          block.querySelectorAll('.xterm-code-run, .xterm-code-copy').forEach(b => { b.style.display = 'none'; });
        } else {
          const pre = document.createElement('pre');
          const newCode = document.createElement('code');
          const lines = ta.value.split('\n');
          let inBlock = true;
          const highlighted = lines.map(line => {
            const t = line.trim();
            if (t === '#MOSHELL_CODE_START') { inBlock = true; return '<span style="color:#808080;font-style:italic">' + line.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;') + '</span>'; }
            if (t === '#MOSHELL_CODE_STOP')  { inBlock = false; return '<span style="color:#808080;font-style:italic">' + line.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;') + '</span>'; }
            if (!inBlock) return line.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
            if (t.startsWith('#')) return '<span style="color:' + MOSHELL_COLORS.comment + ';font-style:italic">' + line.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;') + '</span>';
            return line.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')
              .replace(/^(\s*)(confb[+-]|gs[+-]|unset(?:\s+all)?)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.danger + '">$2</span>')
              .replace(/^(\s*)(bl|deb)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.read + '">$2</span>')
              .replace(/^(\s*)(crn|cr)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.create + '">$2</span>')
              .replace(/^(\s*)(end)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.create + '">$2</span>')
              .replace(/^(\s*)(setm|pget|set|get|pr|st|lt|acc|accn|ala|mo|cv|al|mMimo)(?=\s|$)/g, '$1<span style="color:' + MOSHELL_COLORS.query + '">$2</span>')
              .replace(/\$(\w+)/g, '<span style="color:' + MOSHELL_COLORS.variable + '">$$$1</span>')
              .replace(/\b(func|endfunc)\b/g, '<span style="color:' + MOSHELL_COLORS.func + '">$1</span>')
              .replace(/^(\s*)(if|else|fi|for|done)\b/g, '$1<span style="color:' + MOSHELL_COLORS.control + '">$2</span>');
          });
          newCode.innerHTML = highlighted.join('\n');
          pre.appendChild(newCode);
          ta.replaceWith(pre);
          btn.textContent = '\u270F\uFE0F Edit';
          block.querySelectorAll('.xterm-code-run, .xterm-code-copy').forEach(b => { b.style.display = ''; });
        }
      };
    });
    document.querySelectorAll('.xterm-code-run:not(.xterm-run-init)').forEach(btn => {
      btn.classList.add('xterm-run-init');
      btn.onclick = () => {
        const code = btn.closest('.xterm-code-block')?.querySelector('code');
        if (code) handleRunRef.current?.(code.textContent);
      };
    });
  }, [messages, loading]);

  const runWorkflowStep = useCallback((stepCode, stepLabel, onDone) => {
    setWaitingOutput(true);
    setMessages(prev => [...prev, {
      role: 'ai',
      text: `⚙️ Auto-running Step: ${stepLabel}...`,
      html: `<div style="color:#3fb950;padding:4px 0">⚙️ <b>Auto-running Step: ${stepLabel}</b>...</div>`
    }]);
    const sep = '-'.repeat(cliTermObjRef.current?.cols || 38);
    cliTermObjRef.current?.write(`\r\n\x1b[90m${sep}\r\nTurn ${cliTurnRef.current} · ${stepLabel}\r\n${sep}\x1b[0m\r\n`);
    onSendToTerminal(stepCode, (termOutput) => {
      setWaitingOutput(false);
      if (termOutput) cliTermObjRef.current?.write(`\x1b[90m${termOutput.replace(/\n/g, '\r\n')}\x1b[0m\r\n`);
      onDone(termOutput);
    }, true);
  }, [onSendToTerminal]);

  const executeWorkflow = useCallback((steps, startIdx) => {
    if (startIdx >= steps.length) return;
    const step = steps[startIdx];
    runWorkflowStep(step.code, `${step.num} - ${step.label}`, (termOutput) => {
      const isReadOnly = step.label === 'CHECK' && steps.length === 1;
      const q = `#WORKFLOW_ANALYSIS_REQUEST\nStep ${step.num} (${step.label}) was auto-executed.\nExecuted commands:\n${step.code}\nTerminal output:\n${termOutput}\n\nAnalyze the output:\n- If this step SUCCEEDED and there are remaining steps (e.g. CONFIGURE or VERIFY), output the next step code using #WORKFLOW_STEP_N_LABEL format.\n- If this step FAILED or shows an error/abnormal state, output a #WORKFLOW_STEP_FIX block with corrective commands for the user to review and run manually.\n- If you need information from the user to proceed, output ONLY: #USER_INPUT_REQUIRED: [what is needed]${isReadOnly ? '\n- This was a READ-ONLY check. Do NOT generate CONFIGURE or VERIFY steps. If issues are found, output a #WORKFLOW_STEP_FIX block with recommended fix commands.' : ''}`;
      sendQuestionRef.current(q, { silent: true }).then((answer) => {
        if (!answer) return;
        const userInputNeeded = extractUserInputRequired(answer);
        if (userInputNeeded) return; // AI already displayed the prompt to user
        const nextSteps = parseWorkflowSteps(answer);
        // Only proceed to steps with higher number than current to avoid re-running
        const pendingSteps = autoRunAllRef.current ? nextSteps.filter(s => s.num > step.num) : [];
        if (pendingSteps.length > 0 && !pendingSteps.every(s => s.label === 'FIX')) {
          executeWorkflowRef.current?.(pendingSteps, 0);
        }
      });
    });
  }, [runWorkflowStep]);

  executeWorkflowRef.current = executeWorkflow;

  const handleRun = useCallback((aiText) => {
    const steps = parseWorkflowSteps(aiText);
    if (steps.length > 0) {
      const filtered = autoRunAllRef.current ? steps : steps.filter(s => s.label !== 'CONFIGURE');
      executeWorkflow(filtered, 0);
    } else {
      setWaitingOutput(true);
      const sep = '-'.repeat(cliTermObjRef.current?.cols || 38);
      cliTermObjRef.current?.write(`\r\n\x1b[90m${sep}\r\nTurn ${cliTurnRef.current} · Run\r\n${sep}\x1b[0m\r\n`);
      onSendToTerminal(aiText, (termOutput) => {
        setWaitingOutput(false);
        if (termOutput) cliTermObjRef.current?.write(`\x1b[90m${termOutput.replace(/\n/g, '\r\n')}\x1b[0m\r\n`);
        const q = `The following Moshell commands were executed in the terminal. Please analyze the output and determine if the configuration was successful. If it failed, provide corrected commands.\n\nExecuted commands:\n${aiText}\n\nTerminal output:\n${termOutput}`;
        sendQuestionRef.current(q, { silent: true });
      }, true);
    }
  }, [onSendToTerminal, executeWorkflow]);

  handleRunRef.current = handleRun;

  // Shared send: works from both web input box and CLI keyboard
  const sendQuestion = (question, { silent = false, autoRun = false } = {}) => {
    const ws = cliWsRef.current;
    if (!ws || ws.readyState !== WebSocket.OPEN || !question.trim()) return Promise.resolve(null);
    if (!silent) {
      cliTurnRef.current += 1;
      const sep = '-'.repeat(cliTermObjRef.current?.cols || 38);
      cliTermObjRef.current?.write(`\r\n\x1b[90m${sep}\r\nTurn ${cliTurnRef.current}\r\n${sep}\x1b[0m\r\n\x1b[33m\u276f ${question}\x1b[0m\r\n`);
    }
    cliAnswerRef.current = '';
    ws._silentRequest = silent;
    setMessages(prev => [...prev, { role: 'user', text: question }, { role: 'ai', text: '' }]);
    setLoading(true);
    return new Promise((resolve) => {
      const prevOnDone = ws._onDoneResolve;
      ws._onDoneResolve = (text) => { ws._onDoneResolve = prevOnDone; resolve(text); };
      const msg = {
        type: 'question',
        text: question,
        eid: getUserInfo()?.eid || getUserInfo()?.username || '',
        sessionId: sessionIdRef.current,
        chatHistory: chatHistoryRef2.current,
        agent: agentKeyRef.current,
        llm: selectedLlmRef.current,
        maxTokens: xtermLlmList.find(m => m.value === selectedLlmRef.current)?.maxTokens || 200000,
      };
      ws.send(JSON.stringify(msg));
    });
  };
  sendQuestionRef.current = sendQuestion;

  const send = () => {
    if (!input.trim()) return;
    const q = input.trim();
    setInput('');
    sendQuestion(q, { autoRun: true });
  };

  const stop = () => { abortRef.current?.abort(); };

  useEffect(() => {
    if (!open && panelRef.current) panelRef.current.style.width = '';
  }, [open]);

  const onDragStart = useCallback((e) => {
    e.preventDefault();
    const startX = e.clientX;
    const startW = panelRef.current?.offsetWidth ?? 650;
    panelRef.current.style.transition = 'none';
    // Notify active terminal to suppress resize during drag
    const activePane = document.querySelector('[data-active-pane]');
    void activePane; // accessed via prop callback below
    onWidthChange?.('suppress', true);
    const onMove = (ev) => {
      const newW = Math.max(200, Math.min(800, startW + startX - ev.clientX));
      panelRef.current.style.width = newW + 'px';
    };
    const onUp = () => {
      panelRef.current.style.transition = '';
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("mouseup", onUp);
      document.body.style.cursor = '';
      document.body.style.userSelect = '';
      onWidthChange?.('suppress', false);
      window.dispatchEvent(new Event('resize'));
    };
    document.body.style.cursor = 'ew-resize';
    document.body.style.userSelect = 'none';
    window.addEventListener("mousemove", onMove);
    window.addEventListener("mouseup", onUp);
  }, [onWidthChange]);

  return (
    <div
      ref={panelRef}
      className={`${styles.chatPanel} ${open ? 'chat-open' : 'chat-closed'}`}
      style={{ transition: active ? undefined : 'none' }}
      onTransitionEnd={() => { window.dispatchEvent(new Event('resize')); if (open && mode === 'web') { const el = chatMessagesRef.current; if (el) el.scrollTop = el.scrollHeight; } }}
    >
      <div className={styles.chatBody}>
          <div className={styles.chatResizeHandle} onMouseDown={onDragStart} />
          {mode === 'web' && (
          <div className={styles.chatHeader}>
            <Select
              size="small"
              value={agentKey}
              onChange={setAgentKey}
              style={{ width: 160 }}
              options={xtermAgents.map((a) => {
                const mapped = agentMap.find(m => m.frontend.replace('@', '') === a.key_word);
                return { value: a.key_word, label: mapped?.backend || a.fullName || a.name };
              })}
            />
            <Select
              size="small"
              value={selectedLlm}
              onChange={setSelectedLlm}
              style={{ width: 180 }}
              options={xtermLlmList}
            />
          </div>
          )}
          <div
            ref={cliTermDomRef}
            className={styles.cliTermContainer}
            style={{ visibility: mode === 'cli' ? 'visible' : 'hidden', position: 'absolute', inset: 0 }}
          />
          {/* WEB: full message list */}
          <div ref={chatMessagesRef} className={styles.chatMessages} style={{ display: mode === 'web' ? 'flex' : 'none' }}>
            {messages.map((m, i) =>
              m.role === "user" ? (
                <div key={i} className={styles.chatMsgUser}>{m.text}</div>
              ) : (
                <div key={i}>
                  {m.tokenInfo && (
                    <div style={{ fontSize: 11, color: '#8b949e', padding: '2px 8px', fontFamily: 'monospace' }}>📊 Token: {m.tokenInfo}</div>
                  )}
                  {!m.text && loading && i === messages.length - 1 ? (
                    <div className={styles.chatThinking}>
                      <span className="dot" /><span className="dot" /><span className="dot" />
                      <span>AI is thinking…</span>
                    </div>
                  ) : (
                    <div className={styles.chatMsgAi} dangerouslySetInnerHTML={{ __html: m.html || (m.text ? renderAiText(m.text) : "") }} />
                  )}
                </div>
              )
            )}
            <div ref={bottomRef} />
          </div>
          {mode === 'web' && (
          <div className={styles.chatInput}>
            <div className={styles.inputWrapper}>
              <Input.TextArea
                autoSize={{ minRows: 1, maxRows: 4 }}
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onPressEnter={(e) => { if (!e.shiftKey) { e.preventDefault(); send(); } }}
                placeholder="Ask AI… (Enter to send)"
                className={styles.inputTextarea}
              />
              <div className={styles.sendBtnWrapper}>
                {loading || waitingOutput ? (
                  <Button danger size="small" icon={<StopOutlined />} onClick={stop} className={styles.sendBtn} />
                ) : (
                  <Button type="primary" size="small" icon={<SendOutlined />} onClick={send} className={styles.sendBtn} />
                )}
              </div>
            </div>
          </div>
          )}
        </div>
    </div>
  );
}
