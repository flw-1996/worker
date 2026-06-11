import { useState, useRef, useEffect, useCallback, useMemo } from 'react';
import { Button, Input, Select, Divider, Drawer as _Drawer, Input as AntInput, Modal, Tooltip, message } from 'antd';
import {
  SendOutlined, CodeOutlined, ClearOutlined,
  FullscreenOutlined, FullscreenExitOutlined,
  EyeOutlined, RobotOutlined, UserOutlined, ColumnWidthOutlined,
  SaveOutlined, DeleteOutlined, ExportOutlined, ImportOutlined, CheckOutlined, EditOutlined,
  UpOutlined, DownOutlined, PlusOutlined, DownloadOutlined, UploadOutlined,
} from '@ant-design/icons';
import { createStyles } from 'antd-style';
import { useTheme } from 'antd-style';
import { agentChatStream, addSession } from '@/servers/api/bai';
import markdownit from 'markdown-it';
import { THEMES, AI_DIRECTIONS, loadThemeKey, saveThemeKey, loadActiveAiVars, saveActiveAiVars, pushAiPalette, trimAiPalettes, extractRootVars, loadSavedPalettes, savePalette, removeSavedPalette, MAX_SAVED_PALETTES } from './themes';
import { useCommonStore } from '#/useCommonStore';
import { getMaxTokens, luminaLlmList } from '@/views/home/components/Search/model';
import { useTranslation } from 'react-i18next';

const md = markdownit({ html: true, breaks: true });

const useStyles = createStyles(({ token, css }) => ({
  page: css`
    display: flex;
    flex-direction: column;
    height: 100%;
    box-sizing: border-box;
    overflow: hidden;
    background: ${token.colorBgLayout};
    font-family: ${token.fontFamily};
  `,
  pageFull: css`
    position: fixed;
    inset: 0;
    z-index: 1000;
    display: flex;
    flex-direction: column;
    box-sizing: border-box;
    overflow: hidden;
    background: ${token.colorBgLayout};
    font-family: ${token.fontFamily};
  `,

  /* ── Header ── */
  header: css`
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 0 20px;
    height: 48px;
    border-bottom: 1px solid ${token.colorBorder};
    flex-shrink: 0;
    background: ${token.colorBgContainer};
  `,
  headerTitle: css`
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 14px;
    font-weight: 600;
    color: ${token.colorText};
    user-select: none;
  `,
  headerBadge: css`
    font-size: 10px;
    padding: 1px 7px;
    border-radius: 10px;
    background: linear-gradient(90deg, #667eea, #764ba2);
    color: white;
    font-weight: 500;
    letter-spacing: 0.3px;
  `,
  headerRight: css`
    margin-left: auto;
    display: flex;
    align-items: center;
    gap: 8px;
  `,

  /* ── Body ── */
  body: css`
    display: flex;
    flex: 1;
    min-height: 0;
    overflow: hidden;
    position: relative;
  `,

  /* ── Divider handle ── */
  resizeHandle: css`
    width: 4px;
    flex-shrink: 0;
    cursor: col-resize;
    background: ${token.colorBorder};
    transition: background 0.2s;
    position: relative;
    z-index: 10;
    &:hover { background: #667eea; }
    &::after {
      content: '';
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      width: 2px;
      height: 32px;
      border-radius: 2px;
      background: inherit;
    }
  `,

  /* ── Chat panel ── */
  chatPanel: css`
    display: flex;
    flex-direction: column;
    overflow: hidden;
    min-width: 25%;
    max-width: 50%;
    min-height: 0;
    height: 100%;
    background: ${token.colorBgLayout};
    & ::selection { background: #6b21a8; color: #ffffff; }
  `,
  chatPanelHeader: css`
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 0 16px;
    height: 36px;
    border-bottom: 1px solid ${token.colorBorder};
    font-size: 11px;
    color: ${token.colorTextTertiary};
    flex-shrink: 0;
    background: ${token.colorBgContainer};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
  `,
  chatMessages: css`
    flex: 1;
    overflow-y: auto;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    scrollbar-width: thin;
    scrollbar-color: ${token.colorBorder} transparent;
  `,
  emptyState: css`
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    flex: 1;
    gap: 12px;
    color: ${token.colorTextQuaternary};
    padding: 32px 16px;
    text-align: center;
  `,
  emptyIcon: css`
    font-size: 48px;
    opacity: 0.25;
    background: linear-gradient(135deg, #667eea, #764ba2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  `,
  emptyTitle: css`
    font-size: 14px;
    font-weight: 600;
    color: ${token.colorTextSecondary};
    margin: 0;
  `,
  emptyDesc: css`
    font-size: 12px;
    color: ${token.colorTextQuaternary};
    margin: 0;
    line-height: 1.6;
  `,

  /* ── Message bubbles ── */
  userRow: css`
    display: flex;
    justify-content: flex-end;
    gap: 8px;
    align-items: flex-end;
  `,
  aiRow: css`
    display: flex;
    justify-content: flex-start;
    gap: 8px;
    align-items: flex-start;
  `,
  avatar: css`
    width: 28px;
    height: 28px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    flex-shrink: 0;
  `,
  userAvatar: css`
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
  `,
  aiAvatar: css`
    background: linear-gradient(135deg, #23969a, #10b981);
    color: white;
  `,
  userBubble: css`
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 9px 14px;
    border-radius: 16px 16px 4px 16px;
    font-size: 13px;
    line-height: 1.5;
    word-break: break-word;
    white-space: pre-wrap;
    box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
  `,
  aiBubble: css`
    background: ${token.colorBgContainer};
    border: 1px solid ${token.colorBorder};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    max-width: 88%;
    font-size: 13px;
    line-height: 1.6;
    word-break: break-word;
    color: ${token.colorText};
    p { margin: 0 0 8px; color: ${token.colorText}; font-size: 13px; }
    p:last-child { margin-bottom: 0; }
    ul, ol { padding-left: 20px; margin: 4px 0 8px; }
    li { color: ${token.colorText}; font-size: 13px; }
    code { background: ${token.colorFillSecondary}; padding: 1px 5px; border-radius: 3px; font-size: 12px; }
    pre { background: ${token.colorFillSecondary}; padding: 10px; border-radius: 6px; overflow-x: auto; margin: 8px 0; }
    pre code { background: none; padding: 0; }
    h1,h2,h3,h4 { color: ${token.colorText}; margin: 12px 0 6px; font-weight: 600; }
    strong { font-weight: 600; }
  `,
  loadingBubble: css`
    background: ${token.colorBgContainer};
    border: 1px solid ${token.colorBorder};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    font-size: 13px;
    color: ${token.colorTextTertiary};
    display: flex;
    align-items: center;
    gap: 8px;
  `,
  loadingDots: css`
    display: flex;
    gap: 4px;
    span {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: #667eea;
      animation: bounce 1.2s infinite;
      &:nth-child(2) { animation-delay: 0.2s; }
      &:nth-child(3) { animation-delay: 0.4s; }
    }
    @keyframes bounce {
      0%, 80%, 100% { transform: scale(0.6); opacity: 0.4; }
      40% { transform: scale(1); opacity: 1; }
    }
  `,

  /* ── Suggestions ── */
  suggestionsWrap: css`
    padding: 12px 16px;
    border-top: 1px solid ${token.colorBorder};
    flex-shrink: 0;
    background: ${token.colorBgContainer};
  `,
  suggestionsLabel: css`
    font-size: 10px;
    color: ${token.colorTextQuaternary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 8px;
    font-weight: 500;
  `,
  suggestionsGrid: css`
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5px;
  `,
  suggestionBtn: css`
    text-align: left;
    font-size: 12px;
    height: auto;
    padding: 6px 10px;
    border-radius: 8px;
    border: 1px solid ${token.colorBorder} !important;
    background: ${token.colorBgLayout} !important;
    color: ${token.colorTextSecondary} !important;
    white-space: normal;
    line-height: 1.4;
    transition: all 0.2s ease;
    &:hover {
      border-color: #667eea !important;
      color: #667eea !important;
      background: rgba(102,126,234,0.06) !important;
      transform: translateX(2px);
    }
  `,

  /* ── Input area ── */
  inputArea: css`
    padding: 12px 16px;
    border-top: 1px solid ${token.colorBorder};
    display: flex;
    gap: 8px;
    align-items: flex-end;
    flex-shrink: 0;
    background: ${token.colorBgContainer};
  `,
  inputBox: css`
    flex: 1;
    .ant-input {
      box-sizing: border-box;
      min-height: 36px;
      max-height: 120px;
      padding: 7px 12px !important;
      border-radius: 10px;
      border: 1px solid ${token.colorBorder} !important;
      background: ${token.colorBgLayout} !important;
      color: ${token.colorText};
      font-family: ${token.fontFamily};
      font-size: 13px;
      resize: none;
      outline: none;
      line-height: 20px;
      transition: border-color 0.2s, box-shadow 0.2s;
      width: 100%;
      display: block;
      &:focus { border-color: #667eea !important; box-shadow: 0 0 0 2px rgba(102,126,234,0.15) !important; }
      &::placeholder { color: ${token.colorTextDescription || token.colorTextSecondary}; }
    }
  `,
  sendBtn: css`
    border-radius: 10px !important;
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    border: none !important;
    width: 44px !important;
    height: 36px !important;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
    transition: transform 0.2s, box-shadow 0.2s !important;
    color: #fff !important;
    .anticon { color: ${token.colorText} !important; opacity: 1 !important; }
    .anticon { color: #fff !important; opacity: 1 !important; }
    .ant-btn-icon { display: flex !important; align-items: center !important; justify-content: center !important; }
    &:hover:not(:disabled) {
      transform: translateY(-1px) !important;
      box-shadow: 0 4px 12px rgba(102,126,234,0.4) !important;
    }
    &:disabled { opacity: 0.5 !important; cursor: not-allowed !important; transform: none !important; box-shadow: none !important; }
  `,

  /* ── Preview panel ── */
  previewPanel: css`
    display: flex;
    flex-direction: column;
    overflow: hidden;
    min-width: 320px;
    min-height: 0;
    height: 100%;
    background: ${token.colorBgLayout};
    position: relative;
  `,
  previewHeader: css`
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 0 16px;
    height: 36px;
    border-bottom: 1px solid ${token.colorBorder};
    flex-shrink: 0;
    font-size: 11px;
    color: ${token.colorTextTertiary};
    background: ${token.colorBgContainer};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
    .ant-btn-icon { margin-inline-end: 1px !important; }
    .ant-btn > .anticon + span, .ant-btn > span + .anticon { margin-inline-start: 1px !important; }
    button > span { gap: 1px !important; display: inline-flex !important; align-items: center !important; }
  `,
  liveDot: css`
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #52c41a;
    box-shadow: 0 0 6px rgba(82,196,26,0.6);
    animation: pulse 2s infinite;
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.4; }
    }
  `,
  previewFrame: css`
    border: none;
    width: 100%;
    height: 100%;
    display: block;
  `,
  previewFrameWrap: css`
    flex: 1;
    min-height: 0;
    position: relative;
    overflow: hidden;
    background: ${token.colorBgLayout};
  `,
  previewEmpty: css`
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 12px;
    color: ${token.colorTextQuaternary};
    padding: 32px;
    text-align: center;
  `,
  previewEmptyIcon: css`
    font-size: 52px;
    opacity: 0.15;
  `,
  codeView: css`
    flex: 1;
    overflow: auto;
    padding: 16px;
    margin: 0;
    font-size: 11.5px;
    font-family: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
    line-height: 1.7;
    background: ${token.colorBgLayout};
    color: ${token.colorText};
    white-space: pre;
    scrollbar-width: thin;
  `,

  /* ── Saved pages strip ── */
  pagesStrip: css`
    flex-shrink: 0;
    border-top: 1px solid ${token.colorBorder};
    background: ${token.colorBgContainer};
    padding: 8px 12px;
    display: flex;
    align-items: center;
    gap: 10px;
    overflow-x: auto;
    scrollbar-width: thin;
    scrollbar-color: ${token.colorBorder} transparent;
    min-height: 90px;
  `,
  pageThumb: css`
    flex-shrink: 0;
    width: 100px;
    height: 70px;
    border-radius: 6px;
    border: 2px solid ${token.colorBorder};
    overflow: hidden;
    cursor: pointer;
    position: relative;
    transition: border-color 0.2s, transform 0.15s;
    background: #fff;
    &:hover { border-color: #667eea; transform: translateY(-2px); }
  `,
  pageThumbActive: css`
    border-color: #667eea !important;
    box-shadow: 0 0 0 2px rgba(102,126,234,0.35);
  `,
  pageThumbLabel: css`
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    background: rgba(0,0,0,0.55);
    color: #fff;
    font-size: 10px;
    padding: 2px 5px;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  `,
  pageThumbDel: css`
    position: absolute;
    top: 2px;
    right: 2px;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: rgba(255,80,80,0.85);
    color: #fff;
    font-size: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    opacity: 0;
    transition: opacity 0.15s;
    cursor: pointer;
    .pageThumb:hover & { opacity: 1; }
  `,
  pageThumbDelVisible: css`
    opacity: 1 !important;
  `,

  themePicker: css`
    cursor: pointer !important;
    .ant-select-selector { cursor: pointer !important; }
    .ant-select-selection-item { cursor: pointer !important; }
  `,

  /* ── Toolbar action buttons ── */
  btnHeaderIcon: css`
    color: ${token.colorText} !important;
    border-radius: 6px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #111827 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  btnNewPage: css`
    color: ${token.colorBgBase?.charCodeAt?.(1) < 58 ? '#34d399' : '#059669'} !important;
    border-radius: 6px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #047857 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  btnClear: css`
    color: ${token.colorBgBase?.charCodeAt?.(1) < 58 ? '#fb923c' : '#ea580c'} !important;
    border-radius: 6px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #c2410c !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  btnEdit: css`
    color: ${token.colorBgBase?.charCodeAt?.(1) < 58 ? '#a78bfa' : '#7c3aed'} !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #6d28d9 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  btnEditActive: css`
    color: #ef4444 !important;
    background: rgba(239,68,68,0.12) !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #dc2626 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  btnDownload: css`
    color: ${token.colorBgBase?.charCodeAt?.(1) < 58 ? '#e879f9' : '#a21caf'} !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #86198f !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
  btnUpload: css`
    color: ${token.colorBgBase?.charCodeAt?.(1) < 58 ? '#38bdf8' : '#0369a1'} !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #075985 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,
}));

const ANSI_RE = /\x1b\[[0-9;]*m/g;
const stripAnsi = s => s.replace(ANSI_RE, '');

const isLightHex = (hex) => {
  const c = hex.replace('#', '');
  if (c.length < 6) return false;
  const r = parseInt(c.slice(0,2),16), g = parseInt(c.slice(2,4),16), b = parseInt(c.slice(4,6),16);
  return (r*299 + g*587 + b*114) / 1000 > 128;
};
const toHex = (c) => c && c.startsWith('linear-gradient') ? (c.match(/#[0-9a-fA-F]{6}/)?.[0] || '#0a0a1a') : c;
const reverseColor = (hex) => isLightHex(toHex(hex)) ? '#374151' : '#d1d5db';

const ROOT_RE = /:root\s*\{[^}]*\}/s;

function injectTheme(html, themeVars, bgColor) {
  if (!themeVars) return html;
  let baseColor = bgColor, cardOverride = null;
  if (bgColor && bgColor.includes('~~')) {
    [baseColor, cardOverride] = bgColor.split('~~');
  }
  const newRoot = `:root{${themeVars}${baseColor ? `--bg-base:${baseColor};--bg-surface:${baseColor};` : ''}${cardOverride ? `--bg-card:${cardOverride};` : ''}}`;
  // Replace existing :root block
  let result = ROOT_RE.test(html) ? html.replace(ROOT_RE, newRoot) : html.replace(/<style/, `<style>\n${newRoot}\n</style>\n<style`);
  // Parse theme colors from vars string
  const get = (key) => (themeVars.match(new RegExp(`${key}:([^;]+)`)) || [])[1]?.trim() || '';
  const bgBase     = baseColor || get('--bg-base')     || '#0a0a1a';
  const bgSurface  = get('--bg-surface')  || '#111827';
  const bgCard     = cardOverride || get('--bg-card')     || '#1a2235';
  const bgElevated = isLightHex(bgCard) ? '#e2e8f0' : (get('--bg-elevated') || '#1f2937');
  const accent     = get('--accent')      || '#4ecdc4';
  const accent2    = get('--accent2')     || '#a29bfe';
  const success    = get('--success')     || '#6bcf7f';
  const warning    = get('--warning')     || '#ffd93d';
  const danger     = get('--danger')      || '#ff6b6b';
  const info       = get('--info')        || '#60a5fa';
  const textPrimary   = get('--text-primary')   || '#f1f5f9';
  const textSecondary = get('--text-secondary')  || '#94a3b8';
  const textMuted     = get('--text-muted')      || '#475569';
  const border        = get('--border')          || '#1f2937';
  // Neutral axis/tick colors — always clearly visible on both dark and light backgrounds
  // For dark cards: pick from white family based on bg-card darkness depth
  const _cardLum = (() => { const c=bgCard.replace('#',''); if(c.length<6)return 0; const r=parseInt(c.slice(0,2),16),g=parseInt(c.slice(2,4),16),b=parseInt(c.slice(4,6),16); return (r*299+g*587+b*114)/1000; })();
  let axisColor, tickColor, textOnCard;
  if (isLightHex(bgCard)) {
    textOnCard = '#374151'; // gray-700
    axisColor  = '#6b7280'; // gray-500
    tickColor  = '#9ca3af'; // gray-400
  } else {
    textOnCard = '#d1d5db'; // gray-300
    axisColor  = '#9ca3af'; // gray-400
    tickColor  = '#6b7280'; // gray-500
  }
  // Compute reverse-contrast tokens based on actual bg colors
  const bgBaseRef = bgBase.startsWith('linear-gradient') ? (bgBase.match(/#[0-9a-fA-F]{6}/)?.[0] || '#0a0a1a') : bgBase;
  const textOnBase = reverseColor(bgBaseRef);
  // text-secondary-base and text-muted-base for bg-base
  const textSecondaryBase = isLightHex(bgBaseRef) ? '#6b7280' : '#9ca3af';
  const textMutedBase     = isLightHex(bgBaseRef) ? '#9ca3af' : '#6b7280';
  // border tokens: reverse of bg — dark bg gets light border, light bg gets dark border
  const borderBase        = isLightHex(bgBaseRef) ? 'rgba(0,0,0,0.15)' : 'rgba(255,255,255,0.12)';
  const borderBaseAccent  = `rgba(${parseInt(accent.slice(1,3)||'4e',16)},${parseInt(accent.slice(3,5)||'cd',16)},${parseInt(accent.slice(5,7)||'c4',16)},0.45)`;
  const borderCard        = isLightHex(bgCard) ? 'rgba(0,0,0,0.12)' : 'rgba(255,255,255,0.10)';
  const borderCardAccent  = `rgba(${parseInt(accent.slice(1,3)||'4e',16)},${parseInt(accent.slice(3,5)||'cd',16)},${parseInt(accent.slice(5,7)||'c4',16)},0.35)`;
  // Color remap: old default hex -> new theme hex
  // Covers both original dark-theme defaults AND PPT light-theme defaults
  const colorRemap = {
    // ── original dark theme colors ──
    '#4ecdc4': accent,   '#4ECDC4': accent,
    '#a29bfe': accent2,  '#A29BFE': accent2,
    '#6bcf7f': success,  '#6BCF7F': success,
    '#ffd93d': warning,  '#FFD93D': warning,
    '#ff6b6b': danger,   '#FF6B6B': danger,
    '#60a5fa': info,     '#60A5FA': info,
    '#f1f5f9': textOnCard,
    '#94a3b8': axisColor,
    '#475569': tickColor,
    '#0a0a1a': bgBaseRef,   '#0A0A1A': bgBaseRef,
    '#111827': bgSurface,
    '#1a2235': bgCard,   '#1A2235': bgCard,
    '#1f2937': bgElevated,    '#1F2937': bgElevated,
    // ── PPT light theme colors (Office 2016 palette) ──
    '#4472C4': accent,   '#4472c4': accent,
    '#ED7D31': accent2,  '#ed7d31': accent2,
    '#70AD47': success,  '#70ad47': success,
    '#FFC000': warning,  '#ffc000': warning,
    '#C00000': danger,   '#c00000': danger,
    '#5B9BD5': info,     '#5b9bd5': info,
    '#262626': textPrimary,
    '#333333': textPrimary,  '#333': textPrimary,
    '#000000': textPrimary,  '#000': textPrimary,
    '#1a1a1a': textPrimary,
    '#222222': textPrimary,  '#222': textPrimary,
    '#444444': textSecondary,'#444': textSecondary,
    '#555555': textSecondary,'#555': textSecondary,
    '#595959': textSecondary,
    '#666666': textMuted,    '#666': textMuted,
    '#777777': textMuted,    '#777': textMuted,
    '#808080': textMuted,
    '#ffffff': bgBaseRef,       '#fff': bgBaseRef,
    '#FFFFFF': bgBaseRef,
    '#f2f2f2': bgSurface,
    '#f9f9f9': bgElevated,
    '#eeeeee': bgElevated,   '#eee': bgElevated,
    '#D9D9D9': border,       '#d9d9d9': border,
  };
  // ── COLORS array remap: categorical palette -> theme colors ──
  // Map each COLORS[i] to a theme-derived color so chart series follow the theme
  const THEME_COLORS = [accent, accent2, success, warning, danger, info];
  const COLORS_SRC = [
    '#878787','#976cf4','#23969a','#e65d6a','#333333',
    '#b98327','#8087ad','#e75fa0','#3E0da9','#9b3213',
    '#5b85d0','#4d0c2b','#d82177','#0c3b35','#7695b0',
    '#74132a','#3e4461','#cf4219','#5b4013','#bd1f44'
  ];
  COLORS_SRC.forEach((c, i) => {
    const mapped = THEME_COLORS[i % THEME_COLORS.length];
    colorRemap[c] = mapped;
    colorRemap[c.toUpperCase()] = mapped;
    colorRemap[c.toLowerCase()] = mapped;
  });
  // Replace PPT palette colorMap entries with current theme colors
  const colorMapPatch = [
    // COLORS array replacement - replace the entire array definition with theme colors
    [`const COLORS = [\n  '#878787','#976cf4','#23969a','#e65d6a','#333333',\n  '#b98327','#8087ad','#e75fa0','#3E0da9','#9b3213',\n  '#5b85d0','#4d0c2b','#d82177','#0c3b35','#7695b0',\n  '#74132a','#3e4461','#cf4219','#5b4013','#bd1f44'\n]`,
     `const COLORS=['${accent}','${accent2}','${success}','${warning}','${danger}','${info}','${accent}','${accent2}','${success}','${warning}','${danger}','${info}','${accent}','${accent2}','${success}','${warning}','${danger}','${info}','${accent}','${accent2}']`],
    [`const COLORS=['#878787','#976cf4','#23969a','#e65d6a','#333333','#b98327','#8087ad','#e75fa0','#3E0da9','#9b3213','#5b85d0','#4d0c2b','#d82177','#0c3b35','#7695b0','#74132a','#3e4461','#cf4219','#5b4013','#bd1f44']`,
     `const COLORS=['${accent}','${accent2}','${success}','${warning}','${danger}','${info}','${accent}','${accent2}','${success}','${warning}','${danger}','${info}','${accent}','${accent2}','${success}','${warning}','${danger}','${info}','${accent}','${accent2}']`],
    // PPT palette -> theme
    ["'var(--accent)':'#4472C4'",   `'var(--accent)':'${accent}'`],
    ["'var(--accent2)':'#ED7D31'",  `'var(--accent2)':'${accent2}'`],
    ["'var(--success)':'#70AD47'",  `'var(--success)':'${success}'`],
    ["'var(--warning)':'#FFC000'",  `'var(--warning)':'${warning}'`],
    ["'var(--danger)':'#C00000'",   `'var(--danger)':'${danger}'`],
    ["'var(--info)':'#5B9BD5'",     `'var(--info)':'${info}'`],
    // original dark palette -> theme
    ["'var(--accent)':'#4ecdc4'",   `'var(--accent)':'${accent}'`],
    ["'var(--accent2)':'#a29bfe'",  `'var(--accent2)':'${accent2}'`],
    ["'var(--success)':'#6bcf7f'",  `'var(--success)':'${success}'`],
    ["'var(--warning)':'#ffd93d'",  `'var(--warning)':'${warning}'`],
    ["'var(--danger)':'#ff6b6b'",   `'var(--danger)':'${danger}'`],
    ["'var(--info)':'#60a5fa'",     `'var(--info)':'${info}'`],
    // stock/pareto hardcoded colors
    ["const UP = '#70AD47'",  `const UP = '${success}'`],
    ["const DN = '#C00000'",  `const DN = '${danger}'`],
    ["const UP = '#6bcf7f'",  `const UP = '${success}'`],
    ["const DN = '#ff6b6b'",  `const DN = '${danger}'`],
    ["BAR_COLOR = '#4472C4'", `BAR_COLOR = '${accent}'`],
    ["LINE_COLOR = '#FFC000'",`LINE_COLOR = '${warning}'`],
    ["LINE80 = '#C00000'",    `LINE80 = '${danger}'`],
    ["BAR_COLOR = '#4ecdc4'", `BAR_COLOR = '${accent}'`],
    ["LINE_COLOR = '#ffd93d'",`LINE_COLOR = '${warning}'`],
    ["LINE80 = '#ff6b6b'",    `LINE80 = '${danger}'`],
    // gauge zones
    [`{from:0,to:50,color:'#C00000'}`,  `{from:0,to:50,color:'${danger}'}`],
    [`{from:50,to:75,color:'#FFC000'}`, `{from:50,to:75,color:'${warning}'}`],
    [`{from:75,to:100,color:'#70AD47'}`,`{from:75,to:100,color:'${success}'}`],
    [`{from:0,to:3,color:'#70AD47'}`,   `{from:0,to:3,color:'${success}'}`],
    [`{from:3,to:6,color:'#FFC000'}`,   `{from:3,to:6,color:'${warning}'}`],
    [`{from:6,to:10,color:'#C00000'}`,  `{from:6,to:10,color:'${danger}'}`],
    // heatmap accent
    ["ACCENT_HEX = '#4472C4'", `ACCENT_HEX = '${accent}'`],
    ["ACCENT = '#4472C4'",     `ACCENT = '${accent}'`],
    ["ACCENT_HEX = '#4ecdc4'", `ACCENT_HEX = '${accent}'`],
    ["ACCENT = '#4ecdc4'",     `ACCENT = '${accent}'`],
  ];
  for (const [from, to] of colorMapPatch) {
    result = result.split(from).join(to);
  }

  const remapScript = `<script id="theme-remap">(function(){
  const remap=${JSON.stringify(colorRemap)};
  const bgBaseVal=${JSON.stringify(bgBase)};
  const bgCardVal=${JSON.stringify(bgCard)};
  const bgSurfaceVal=${JSON.stringify(bgSurface)};
  const textOnBaseVal=${JSON.stringify(textOnBase)};
  const textOnCardVal=${JSON.stringify(textOnCard)};
  // Detect if current theme is light (bg-base is light color)
  function isLight(hex){
    const c=hex.replace('#','');
    if(c.length<6)return false;
    const r=parseInt(c.slice(0,2),16),g=parseInt(c.slice(2,4),16),b=parseInt(c.slice(4,6),16);
    return (r*299+g*587+b*114)/1000 > 128;
  }
  const themeIsLight = isLight(bgBaseVal);
  function isDarkColor(hex){
    if(!hex||!hex.startsWith('#')||hex.length<7)return false;
    return !isLight(hex);
  }
  function isLightColor(hex){
    if(!hex||!hex.startsWith('#')||hex.length<7)return false;
    return isLight(hex);
  }
  function parseInlineColor(val){
    const m=val&&val.match(/^#[0-9a-fA-F]{6}/);
    return m?m[0]:null;
  }
  function applyRemap(el){
    ['fill','stroke','stop-color','flood-color'].forEach(attr=>{
      const v=el.getAttribute(attr);
      if(v&&remap[v])el.setAttribute(attr,remap[v]);
    });
    const s=el.style;
    if(s.fill&&remap[s.fill])s.fill=remap[s.fill];
    if(s.stroke&&remap[s.stroke])s.stroke=remap[s.stroke];
    if(s.background&&remap[s.background])s.background=remap[s.background];
    if(s.color&&remap[s.color])s.color=remap[s.color];
    // Re-correct fill/color based on nearest background context
    const nearestBg = (function(){
      let p=el.parentElement;
      while(p){
        const bg=p.style&&(p.style.backgroundColor||p.style.background);
        if(bg&&bg.startsWith('#')&&bg.length>=7)return bg;
        p=p.parentElement;
      }
      return bgBaseVal;
    })();
    const onBg = isLight(nearestBg)?'#1e293b':'#e2e8f0';
    const fill=el.getAttribute('fill');
    if(fill===textOnBaseVal||fill===textOnCardVal)el.setAttribute('fill',onBg);
    if(s.color===textOnBaseVal||s.color===textOnCardVal)s.color=onBg;
    if(s.borderColor&&remap[s.borderColor])s.borderColor=remap[s.borderColor];
    // Force background contrast: if theme is light, replace dark bg; if dark, replace light bg
    const bg = parseInlineColor(s.backgroundColor||s.background);
    if(bg){
      if(themeIsLight && isDarkColor(bg)){ s.backgroundColor=bgCardVal; s.background=bgCardVal; }
      else if(!themeIsLight && isLightColor(bg)){ s.backgroundColor=bgCardVal; s.background=bgCardVal; }
    }
  }
  function run(){
    document.querySelectorAll('svg *,[style]').forEach(applyRemap);
    document.querySelectorAll('[style]').forEach(el=>{
      let s=el.getAttribute('style');
      Object.entries(remap).forEach(([old,nw])=>{ s=s.split(old).join(nw); });
      el.setAttribute('style',s);
    });
    // Fix card children: ensure all text inside cards uses textOnCard
    document.querySelectorAll('.card,.chart-card,.kpi-card,.panel,.tile,[class*="card"],[class*="chart"],[class*="panel"],[class*="kpi"],[class*="tile"]').forEach(card=>{
      card.querySelectorAll('[style*="color"]').forEach(el=>{
        const s=el.style;
        if(s.color===textOnBaseVal||s.color==='#1e293b'||s.color==='#1a1a1a')s.color=textOnCardVal;
      });
    });
    // Fix SVG text fill: use textOnCard for all SVG text, axisColor for tick/label text
    const axisColorVal=${JSON.stringify(axisColor)};
    document.querySelectorAll('svg text').forEach(el=>{
      const fw=el.getAttribute('font-weight')||el.style.fontWeight||'';
      const fs=parseFloat(el.getAttribute('font-size')||el.style.fontSize||'12');
      const fill=el.getAttribute('fill')||'';
      // Skip data-colored elements (chart series colors)
      const isDataColor=Object.values(remap).some(v=>v===fill)&&fill!==textOnBaseVal&&fill!==textOnCardVal;
      if(!isDataColor){
        if(fw==='700'||fw==='bold'||fw==='600'||fs>=14){
          el.setAttribute('fill',textOnCardVal);
        } else {
          el.setAttribute('fill',axisColorVal);
        }
      }
    });
    const tooltipSel='[class*="tooltip"],[class*="tip"],[id*="tip"],[id*="tooltip"]';
    document.querySelectorAll(tooltipSel).forEach(el=>{
      const s=el.style;
      if(s.background&&(s.background===${JSON.stringify('#ffffff')}||s.background===${JSON.stringify('white')}||s.background===${JSON.stringify('#fff')}))s.background=${JSON.stringify(bgCard)};
      if(s.backgroundColor&&(s.backgroundColor===${JSON.stringify('#ffffff')}||s.backgroundColor===${JSON.stringify('white')}))s.backgroundColor=${JSON.stringify(bgCard)};
      if(!s.color||s.color===${JSON.stringify('#000')}||s.color===${JSON.stringify('#000000')}||s.color===${JSON.stringify('black')})s.color=${JSON.stringify(textOnCard)};
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);
  else run();
  setTimeout(run,100);
  setTimeout(run,500);
  const tooltipSel2='[class*="tooltip"],[class*="tip"],[id*="tip"],[id*="tooltip"]';
  function patchTooltipEl(el){
    const s=el.style;
    if(s.background===${JSON.stringify('#ffffff')}||s.background===${JSON.stringify('white')}||s.background===${JSON.stringify('#fff')})s.background=${JSON.stringify(bgCard)};
    if(s.backgroundColor===${JSON.stringify('#ffffff')}||s.backgroundColor===${JSON.stringify('white')})s.backgroundColor=${JSON.stringify(bgCard)};
    if(!s.color||s.color===${JSON.stringify('#000')}||s.color===${JSON.stringify('#000000')}||s.color===${JSON.stringify('black')})s.color=${JSON.stringify(textOnCard)};
  }
  const mo=new MutationObserver(muts=>{
    muts.forEach(m=>{
      if(m.type==='attributes'&&m.attributeName==='style')patchTooltipEl(m.target);
      if(m.type==='childList')m.addedNodes.forEach(n=>{
        if(n.nodeType===1){
          if(n.matches&&n.matches(tooltipSel2))patchTooltipEl(n);
          n.querySelectorAll&&n.querySelectorAll(tooltipSel2).forEach(patchTooltipEl);
        }
      });
    });
  });
  document.addEventListener('DOMContentLoaded',()=>{
    mo.observe(document.body,{attributes:true,attributeFilter:['style'],subtree:true,childList:true});
    document.querySelectorAll(tooltipSel2).forEach(patchTooltipEl);
  });
  if(document.readyState!=='loading'){
    mo.observe(document.body,{attributes:true,attributeFilter:['style'],subtree:true,childList:true});
    document.querySelectorAll(tooltipSel2).forEach(patchTooltipEl);
  }
})()</scr`+`ipt>`;
  // Inject body background override + remap script
  const override = `<style id="theme-override">
:root{
  --text-primary:${textOnBase};--text-on-base:${textOnBase};--text-on-card:${textOnCard};
  --text-secondary-base:${textSecondaryBase};--text-muted-base:${textMutedBase};
  --text-secondary:${textSecondaryBase};--text-muted:${textMutedBase};
  --bg-elevated:${bgElevated};--bg-hover:${isLightHex(bgCard) ? 'rgba(0,0,0,0.04)' : 'rgba(255,255,255,0.04)'};
  --border-base:${borderBase};--border-base-accent:${borderBaseAccent};
  --border-card:${borderCard};--border-card-accent:${borderCardAccent};
  --border:${borderCard};--border-accent:${borderCardAccent};
}
body,html{background:${bgBase} !important;color:${textOnBase} !important;}
*{color:inherit;scrollbar-width:thin;scrollbar-color:${isLightHex(bgBaseRef) ? 'rgba(0,0,0,0.15)' : 'rgba(255,255,255,0.12)'} transparent;}
::-webkit-scrollbar{width:3px;height:3px;}
::-webkit-scrollbar-thumb{background:${isLightHex(bgBaseRef) ? 'rgba(0,0,0,0.15)' : 'rgba(255,255,255,0.12)'};border-radius:3px;}
::-webkit-scrollbar-track{background:transparent;}
.card ::-webkit-scrollbar-thumb,[class*="card"] ::-webkit-scrollbar-thumb{background:${isLightHex(bgCard) ? 'rgba(0,0,0,0.15)' : 'rgba(255,255,255,0.12)'};}
.card,[class*="card"]{scrollbar-color:${isLightHex(bgCard) ? 'rgba(0,0,0,0.15)' : 'rgba(255,255,255,0.12)'} transparent;}
body{color:${textOnBase} !important;}
p,span,div,li,td,th,h1,h2,h3,h4,h5,h6,label,a:not([style*="color"]){color:inherit;}
.card,.chart-card,.kpi-card,.panel,.tile,[class*="card"],[class*="chart"],[class*="panel"],[class*="kpi"],[class*="tile"]{color:${textOnCard} !important;border-color:${borderCard};overflow:auto;}
.card *,.chart-card *,.kpi-card *,.panel *,.tile *,[class*="card"] *,[class*="chart"] *,[class*="panel"] *,[class*="kpi"] *,[class*="tile"] *{color:${textOnCard};}
.card .gauge-val,.card [class*="val"],[class*="card"] .gauge-val,[class*="card"] [class*="val"]{color:${textOnCard} !important;}
svg text{fill:${textSecondaryBase};}
svg text[font-weight="700"],svg text[font-weight="bold"],svg text[class*="title"],svg text[class*="value"],svg text[class*="label"]{fill:${textOnBase};}
[class*="card"] svg text[font-weight="700"],[class*="card"] svg text[font-weight="bold"],[class*="chart"] svg text[font-weight="700"],[class*="chart"] svg text[font-weight="bold"]{fill:${textOnCard} !important;}
[class*="card"] svg text,[class*="chart"] svg text,[class*="panel"] svg text{fill:${axisColor};}
.tooltip,.tip,.chart-tooltip,.echarts-tooltip,[class*="tooltip"],[class*="tip-"],[id*="tip"],[id*="tooltip"]{background:${bgCard} !important;color:${textOnCard} !important;border-color:${border} !important;box-shadow:0 4px 16px rgba(0,0,0,0.4) !important;}
.tooltip b,.tip b,.chart-tooltip b,[class*="tooltip"] b{color:inherit !important;}
@keyframes __fadeUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
@keyframes __fadeIn{from{opacity:0}to{opacity:1}}
@keyframes __scaleIn{from{opacity:0;transform:scale(0.92)}to{opacity:1;transform:scale(1)}}
@keyframes __slideLeft{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:translateX(0)}}
body>*:not(script):not(style){animation:__fadeIn 0.4s ease both;}
.card,.chart-wrap,.section,.panel,.tile,.node,.bubble,.bar,.ring,.slice,.wave{animation:__fadeUp 0.5s ease both;}
svg{animation:__scaleIn 0.5s ease both;}
</style>`;
  result = result.replace('</head>', override + remapScript + '</head>');
  return result;
}

const editScript = `<script id="html-edit-listener">(function(){
  const TEXT_TAGS=new Set(['p','h1','h2','h3','h4','h5','h6','span','div','li','td','th','label','a','button','caption','figcaption','blockquote','strong','em','b','i']);
  let lastHl=null;
  function getPath(el){
    const parts=[];
    let cur=el;
    while(cur&&cur!==document.body){
      let idx=0;
      let sib=cur;
      while((sib=sib.previousElementSibling))idx++;
      parts.unshift(cur.tagName.toLowerCase()+(idx?':nth-child('+(idx+1)+')':''));
      cur=cur.parentElement;
    }
    return parts.join('>');
  }
  document.addEventListener('click',function(e){
    const el=e.target;
    if(!el||el.tagName==='SCRIPT'||el.tagName==='STYLE')return;
    const tag=el.tagName.toLowerCase();
    if(!TEXT_TAGS.has(tag))return;
    const text=(el.innerText||el.textContent||'').trim();
    if(!text)return;
    e.preventDefault();
    e.stopPropagation();
    if(lastHl){lastHl.style.outline='';lastHl.style.cursor='';}
    el.style.outline='2px solid #667eea';
    el.style.cursor='text';
    lastHl=el;
    const rect=el.getBoundingClientRect();
    window.parent.postMessage({type:'html-edit-select',tag,text,path:getPath(el),rect:{top:rect.top,left:rect.left,width:rect.width,height:rect.height},fontSize:window.getComputedStyle(el).fontSize,fontWeight:window.getComputedStyle(el).fontWeight},'*');
  });
  window.addEventListener('message',function(e){
    if(!e.data||e.data.type!=='html-edit-apply')return;
    const {path,text}=e.data;
    try{
      const el=document.body.querySelector(path);
      if(el){el.innerText=text;}
    }catch(_){}
    if(lastHl){lastHl.style.outline='';lastHl.style.cursor='';lastHl=null;}
  });
  window.addEventListener('message',function(e){
    if(!e.data||e.data.type!=='html-edit-cancel')return;
    if(lastHl){lastHl.style.outline='';lastHl.style.cursor='';lastHl=null;}
  });
})()</scr`+`ipt>`;

const SUGGESTIONS = [
  { emoji: '📊', label: 'Sales Dashboard',  desc: 'Multi-chart analytics with filters and drill-down',    prompt: 'HTML: executive sales dashboard with a grouped bar chart comparing 6 months of revenue across 3 regions, 4 KPI cards (total revenue, YoY growth %, avg deal size, conversion rate) each with sparkline trends and delta indicators, a sortable top-10 products table, and a toggle to switch between monthly/quarterly views. Dark theme, animated transitions.' },
  { emoji: '📋', label: 'Sprint Board',     desc: 'Kanban with burndown chart and team workload',         prompt: 'HTML: sprint management board with a 4-column kanban (Backlog, In Progress, Review, Done) containing 12 task cards with priority badges, assignee avatars and story point labels, a burndown line chart comparing ideal vs actual story points over a 2-week sprint, a team workload horizontal bar chart showing capacity vs assigned points for 5 members, and a summary row with total points completed, remaining, and sprint velocity. Dark theme with drag-style card hover effects and animations.' },
];

// const STUDIO_ALLOWED_EIDS = new Set(["ejiomaa", "eeeeeee", "ebiazha"]);

export default function HtmlStudioPage({ visible }) {
  const { styles, cx } = useStyles();
  const token = useTheme();
  const { eid } = useCommonStore();
  const { t } = useTranslation();

  // if (!STUDIO_ALLOWED_EIDS.has(eid?.toLowerCase())) {
  //   return (
  //     <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh', flexDirection: 'column', gap: 16, paddingBottom: '20vh' }}>
  //       <span style={{ color: '#f85149', fontSize: 18, fontWeight: 500 }}>⛔ {t('genAi.lumina.permissionDenied')}</span>
  //       <span style={{ color: '#8b949e', fontSize: 14 }}>{t('genAi.lumina.noAccess')}</span>
  //     </div>
  //   );
  // }

  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [elapsedSecs, setElapsedSecs] = useState(0);
  useEffect(() => {
    if (!loading) { setElapsedSecs(0); return; }
    setElapsedSecs(0);
    const t = setInterval(() => setElapsedSecs(s => s + 1), 1000);
    return () => clearInterval(t);
  }, [loading]);
  const [llm, setLlm] = useState('claude-sonnet-4.6');
  const [previewHtml, setPreviewHtml] = useState('');
  const [rawHtml, setRawHtml] = useState(''); // original HTML before theme injection
  const rawHtmlRef = useRef('');
  const syncedRef = useRef({ id: null, html: '' });
  const setRawHtmlBoth = (v) => { rawHtmlRef.current = v; setRawHtml(v); };
  const [themeKey, setThemeKey] = useState(() => loadThemeKey());
  const [aiPaletteHint, setAiPaletteHint] = useState('');
  const [activeAiVars, setActiveAiVars] = useState(() => loadActiveAiVars());
  const [savedPals, setSavedPals] = useState(() => loadSavedPalettes());
  const [bgColorKey, setBgColorKey] = useState('');
  const [previewFull, setPreviewFull] = useState(false);
  const [pageFull, setPageFull] = useState(false);
  const [showCode, setShowCode] = useState(false);
  const [previewKey, setPreviewKey] = useState(0);
  const [editMode, setEditMode] = useState(false);
  const [sessionId, setSessionId] = useState(() => localStorage.getItem('lumina_sid') || null);
  const [chatHistory, setChatHistory] = useState([]);
  const [savedPages, setSavedPages] = useState(() => {
    try {
      const s = localStorage.getItem('lumina_pages');
      //       // console.log('[Lumina] lumina_pages raw:', s);
      if (!s) return [];
      const parsed = JSON.parse(s).map(p => ({ ...p, html: p.html || '' }));
      //       console.log('[Lumina] parsed pages:', parsed.length);
      return parsed;
    } catch (e) {
      console.error('[Lumina] failed to load pages:', e);
      return [];
    }
  });
  const [activePageId, setActivePageId] = useState(null);
  const [showPagesStrip, setShowPagesStrip] = useState(true);
  const [hoveredThumbId, setHoveredThumbId] = useState(null);
  const [refPageId, setRefPageId] = useState(null);
  const [showRefMenu, setShowRefMenu] = useState(false);
  const [editingPageId, setEditingPageId] = useState(null);
  const [renamingPageId, setRenamingPageId] = useState(null);
  const renameRef = useRef(null);
  const [tokenEstimate, setTokenEstimate] = useState(0);
  const [editPanel, setEditPanel] = useState(null); // { text, path, rect, fontSize, fontWeight }
  const [editText, setEditText] = useState('');
  const previewIframeRef = useRef(null);
  const dragSrcId = useRef(null);

  // Sync savedPages to localStorage
  useEffect(() => {
      //     console.log('[Lumina] sync effect, savedPages.length:', savedPages.length);
    try {
      if (savedPages.length > 0) {
        localStorage.setItem('lumina_pages', JSON.stringify(
          savedPages.map(({ id, title, raw }) => ({ id, title, raw: raw || '' }))
        ));
      }
    } catch {}
  }, [savedPages]);

  // Sync sessionId to localStorage
  useEffect(() => {
    if (sessionId) localStorage.setItem('lumina_sid', sessionId);
    else localStorage.removeItem('lumina_sid');
  }, [sessionId]);

  // Inject theme into pages loaded from localStorage (html field is empty on init)
  useEffect(() => {
    if (savedPages.length === 0) return;
    const vars = getEffectiveVars();
    setSavedPages(prev => prev.map(p =>
      p.html ? p : { ...p, html: p.raw ? injectTheme(p.raw, vars, '') : '' }
    ));
  }, []);

  // Token estimation (local, same as backend fallback: len/4)
  useEffect(() => {
    const curHtml = rawHtmlRef.current || '';
    const refHtml = refPageId ? (savedPages.find(p => p.id === refPageId)?.raw || '') : '';
    const historyText = chatHistory.map(h => h.question + h.answer).join('');
    const total = input.length + curHtml.length + refHtml.length + historyText.length;
    setTokenEstimate(total ? Math.ceil(total / 4) : 0);
  }, [input, refPageId, activePageId, chatHistory.length]);

  // 切换编辑模式时重新注入/移除 editScript
  useEffect(() => {
    if (!rawHtml) return;
    const vars = getEffectiveVars();
    setPreviewHtml(injectThemeWithEditMode(rawHtml, vars, bgColorKey, editMode));
    if (!editMode) {
      previewIframeRef.current?.contentWindow?.postMessage({ type: 'html-edit-cancel' }, '*');
      setEditPanel(null);
    }
  }, [editMode]);

  useEffect(() => {
    const onMsg = (e) => {
      if (!e.data || e.data.type !== 'html-edit-select') return;
      setEditPanel(e.data);
      setEditText(e.data.text);
    };
    window.addEventListener('message', onMsg);
    return () => window.removeEventListener('message', onMsg);
  }, []);

  const applyEdit = () => {
    if (!editPanel || !previewIframeRef.current) return;
    previewIframeRef.current.contentWindow?.postMessage({ type: 'html-edit-apply', path: editPanel.path, text: editText }, '*');
    try {
      const parser = new DOMParser();
      const doc = parser.parseFromString(rawHtmlRef.current, 'text/html');
      const el = doc.body.querySelector(editPanel.path);
      if (el) {
        el.innerText = editText;
        const serializer = new XMLSerializer();
        const doctype = rawHtmlRef.current.match(/^<!DOCTYPE[^>]*>/i)?.[0] || '<!DOCTYPE html>';
        const updated = doctype + '\n' + doc.documentElement.outerHTML;
        rawHtmlRef.current = updated;
        setRawHtml(updated);
        const vars = getEffectiveVars();
        const newHtml = injectThemeWithEditMode(updated, vars, bgColorKey, true);
        setPreviewHtml(newHtml);
        setPreviewKey(k => k + 1);
        if (activePageId) {
          setSavedPages(prev => prev.map(p => p.id === activePageId ? { ...p, raw: updated, html: injectThemeWithEditMode(updated, vars, bgColorKey, editMode) } : p));
        }
      } else {
        console.warn('[HtmlStudio] applyEdit: element not found for path:', editPanel.path);
      }
    } catch (err) {
      console.error('[HtmlStudio] applyEdit error:', err);
    }
    setEditPanel(null);
  };

  const cancelEdit = () => {
    previewIframeRef.current?.contentWindow?.postMessage({ type: 'html-edit-cancel' }, '*');
    setEditPanel(null);
  };

  const injectThemeWithEditMode = useCallback((html, vars, bg, withEdit) => {
    const injected = injectTheme(html, vars, bg);
    if (!withEdit) return injected;
    // inject editScript only when edit mode is on
    return injected.replace('</head>', editScript + '</head>');
  }, []);

  const applyThemeToHtml = useCallback((html, vars, bg) =>
    injectThemeWithEditMode(html, vars, bg, editMode)
  , [editMode, injectThemeWithEditMode]);

  // Resolve effective vars: for ai-palette use stored AI vars, for named themes use predefined vars
  const getEffectiveVars = useCallback((key = themeKey) => {
    if (key === 'ai-palette') return activeAiVars;
    if (key.startsWith('saved:')) {
      const ts = parseInt(key.split(':')[1], 10);
      const pal = savedPals.find(p => p.ts === ts);
      return pal ? pal.vars : activeAiVars;
    }
    return (THEMES.find(t => t.key === key) || THEMES[0]).vars;
  }, [themeKey, activeAiVars, savedPals]);


  const copyColor = (color, e) => { e.preventDefault(); navigator.clipboard.writeText(color); };

  const themeOptions = [
    ...THEMES.map(t => {
    if (!t.vars) {
      return {
        value: t.key,
        label: (
          <span style={{ display: 'flex', alignItems: 'center', gap: 5 }}>
            <span style={{ fontSize: 13 }}>🎨</span>
            <span style={{ fontSize: 11, opacity: 0.7 }}>{t.label}{aiPaletteHint ? ` · ${aiPaletteHint}` : ''}</span>
            {activeAiVars && (
              <span style={{ marginLeft: 'auto', fontSize: 11, cursor: 'pointer', opacity: 0.5 }}
                onClick={e => {
                  e.stopPropagation();
                  const getV = (k) => (activeAiVars.match(new RegExp(`${k}:([^;]+)`)) || [])[1]?.trim() || '';
                  const bg = getV('--bg-card') || getV('--bg-surface') || '#1a1a2e';
                  const accent = getV('--accent') || '#888';
                  const hex = (bg.match(/#[0-9a-fA-F]{6}/) || ['#1a1a2e'])[0];
                  const r = parseInt(hex.slice(1,3),16), g = parseInt(hex.slice(3,5),16), b = parseInt(hex.slice(5,7),16);
                  const lum = (r*299+g*587+b*114)/1000;
                  const mode = lum > 128 ? 'Light' : 'Dark';
                  const hue = (() => { const mn=Math.min(r,g,b), mx=Math.max(r,g,b); if(mx===mn) return 0; let h; if(mx===r) h=(g-b)/(mx-mn); else if(mx===g) h=2+(b-r)/(mx-mn); else h=4+(r-g)/(mx-mn); h*=60; return h<0?h+360:h; })();
                  const colorName = hue<15?'Crimson':hue<35?'Amber':hue<55?'Gold':hue<80?'Lime':hue<150?'Emerald':hue<190?'Teal':hue<230?'Azure':hue<270?'Indigo':hue<310?'Violet':hue<340?'Rose':'Crimson';
                  const defaultName = `${mode} ${colorName}`;
                  let name = defaultName;
                  Modal.confirm({
                    title: 'Save Palette',
                    content: <AntInput defaultValue={defaultName} placeholder="Palette name" onChange={e => { name = e.target.value; }} />,
                    okText: 'Save',
                    onOk: () => { if (name.trim()) { const ok = savePalette(name.trim(), activeAiVars); if (ok) { setSavedPals(loadSavedPalettes()); } else { message.warning(`最多收藏 ${MAX_SAVED_PALETTES} 个主题`); } } },
                  });
                }}
              >⭐</span>
            )}
          </span>
        ),
      };
    }
    const get = (key) => (t.vars.match(new RegExp(`${key}:([^;]+)`)) || [])[1]?.trim() || '';
    const accentSwatches = [t.accent, get('--accent2'), get('--success'), get('--warning'), get('--danger'), get('--info')];
    const bgBase = get('--bg-base') || '#0a0a1a';
    const bgCard = get('--bg-card') || '#1a2235';
    const textOnBase = get('--text-on-base') || get('--text-primary') || '#f1f5f9';
    const textOnCard = get('--text-on-card') || '#d1d5db';
    const border = get('--border') || '#1f2937';
    return {
      value: t.key,
      label: (
        <Tooltip title={t.labelCN ? `${t.label} / ${t.labelCN}` : t.label} mouseEnterDelay={3} placement="right">
        <span style={{ display: 'flex', alignItems: 'center', gap: 5 }}>
          <span style={{ display: 'flex', gap: 2, flexShrink: 0 }}>
            {accentSwatches.map((c, i) => (
              <span key={i} style={{ width: 10, height: 10, borderRadius: 2, background: c, display: 'inline-block', flexShrink: 0, cursor: 'pointer' }} onContextMenu={e => copyColor(c, e)} />
            ))}
          </span>
          <span style={{ width: 1, height: 12, background: 'rgba(128,128,128,0.3)', flexShrink: 0 }} />
          <span style={{ display: 'flex', alignItems: 'center', gap: 2, flexShrink: 0 }}>
            <span style={{ width: 14, height: 10, borderRadius: 2, background: bgBase, display: 'inline-block', border: '1px solid rgba(128,128,128,0.3)', cursor: 'pointer' }} onContextMenu={e => copyColor(bgBase, e)} />
            <span style={{ width: 6, height: 6, borderRadius: 1, background: border, display: 'inline-block', cursor: 'pointer' }} onContextMenu={e => copyColor(border, e)} />
            <span style={{ width: 6, height: 6, borderRadius: 1, background: textOnBase, display: 'inline-block', cursor: 'pointer' }} onContextMenu={e => copyColor(textOnBase, e)} />
          </span>
          <span style={{ width: 1, height: 12, background: 'rgba(128,128,128,0.3)', flexShrink: 0 }} />
          <span style={{ display: 'flex', alignItems: 'center', gap: 2, flexShrink: 0 }}>
            <span style={{ width: 14, height: 10, borderRadius: 2, background: bgCard, display: 'inline-block', border: '1px solid rgba(128,128,128,0.3)', cursor: 'pointer' }} onContextMenu={e => copyColor(bgCard, e)} />
            <span style={{ width: 6, height: 6, borderRadius: 1, background: textOnCard, display: 'inline-block', cursor: 'pointer' }} onContextMenu={e => copyColor(textOnCard, e)} />
          </span>
          <span style={{ fontSize: 11, opacity: 0.7, marginLeft: 2 }}>{t.label}</span>
        </span>
        </Tooltip>
      ),
    };
    }),
    { value: '_dir_title', label: (<span style={{ display: 'flex', flexDirection: 'column', gap: 4, margin: '-4px 0' }}><span style={{ width: '100%', height: 1, background: token.colorBorderSecondary }} /><span style={{ fontSize: 11, fontWeight: 600, letterSpacing: 0.5, color: token.colorTextSecondary }}>Ask AI for a new palette</span></span>), disabled: true },
    ...(() => {
      const rows = [AI_DIRECTIONS.slice(0, 2), ...Array.from({ length: Math.ceil((AI_DIRECTIONS.length - 2) / 3) }, (_, i) => AI_DIRECTIONS.slice(2 + i * 3, 2 + i * 3 + 3))];
      return rows.map((group, row) => ({
      value: `ai-row:${row}`,
      disabled: true,
      label: (
        <span style={{ display: 'flex', gap: 4, margin: '-4px 0' }}>
          {group.map((d, i) => (
              <Tooltip key={i} title={`${d.label} / ${d.labelCN}`} mouseEnterDelay={3}>
                <span
                  onClick={e => { e.stopPropagation(); if (!loading) { setInput(d.prompt); setAiPaletteHint(d.label); if (themeKey !== 'ai-palette' && !themeKey.startsWith('saved:')) { setThemeKey('ai-palette'); saveThemeKey('ai-palette'); } } }}
                  style={{ flex: 1, cursor: 'pointer', padding: '3px 6px', borderRadius: 6, fontSize: 10, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 4, background: token.colorFillQuaternary, border: `1px solid ${token.colorBorderSecondary}`, whiteSpace: 'nowrap', color: token.colorTextSecondary }}
                  onMouseEnter={e => { e.currentTarget.style.background = 'rgba(102,126,234,0.15)'; e.currentTarget.style.borderColor = 'rgba(102,126,234,0.3)'; }}
                  onMouseLeave={e => { e.currentTarget.style.background = token.colorFillQuaternary; e.currentTarget.style.borderColor = token.colorBorderSecondary; }}
                >
                  <span style={{ width: 14, height: 8, borderRadius: 2, background: d.color, display: 'inline-block', border: '1px solid rgba(128,128,128,0.2)', flexShrink: 0, cursor: 'pointer' }} onContextMenu={e => copyColor(d.color, e)} />
                  {d.label}
                </span>
              </Tooltip>
          ))}
        </span>
      ),
    }));
    })(),
    ...(savedPals.length ? [
      { value: '_saved_title', label: (<span style={{ display: 'flex', flexDirection: 'column', gap: 4, margin: '-4px 0' }}><span style={{ width: '100%', height: 1, background: token.colorBorderSecondary }} /><span style={{ fontSize: 11, fontWeight: 600, letterSpacing: 0.5, color: token.colorTextSecondary }}>Saved palettes</span></span>), disabled: true },
      ...savedPals.map(p => {
        const get = (k) => (p.vars.match(new RegExp(`${k}:([^;]+)`)) || [])[1]?.trim() || '';
        const accentSwatches = [get('--accent') || '#888', get('--accent2') || '#666', get('--success') || '#6bcf7f', get('--warning') || '#ffd93d', get('--danger') || '#ff6b6b', get('--info') || '#60a5fa'];
        const bgBase = get('--bg-base') || '#0a0a1a';
        const bgCard = get('--bg-card') || '#1a2235';
        const textOnBase = get('--text-on-base') || get('--text-primary') || '#f1f5f9';
        const textOnCard = get('--text-on-card') || '#d1d5db';
        const border = get('--border') || '#1f2937';
        return {
          value: `saved:${p.ts}`,
          label: (
            <span style={{ display: 'flex', alignItems: 'center', gap: 5 }}>
              <span style={{ display: 'flex', gap: 2, flexShrink: 0 }}>
                {accentSwatches.map((c, i) => (
                  <span key={i} style={{ width: 10, height: 10, borderRadius: 2, background: c, display: 'inline-block', flexShrink: 0, cursor: 'pointer' }} onContextMenu={e => copyColor(c, e)} />
                ))}
              </span>
              <span style={{ width: 1, height: 12, background: 'rgba(128,128,128,0.3)', flexShrink: 0 }} />
              <span style={{ display: 'flex', alignItems: 'center', gap: 2, flexShrink: 0 }}>
                <span style={{ width: 14, height: 10, borderRadius: 2, background: bgBase, display: 'inline-block', border: '1px solid rgba(128,128,128,0.3)', cursor: 'pointer' }} onContextMenu={e => copyColor(bgBase, e)} />
                <span style={{ width: 6, height: 6, borderRadius: 1, background: border, display: 'inline-block', cursor: 'pointer' }} onContextMenu={e => copyColor(border, e)} />
                <span style={{ width: 6, height: 6, borderRadius: 1, background: textOnBase, display: 'inline-block', cursor: 'pointer' }} onContextMenu={e => copyColor(textOnBase, e)} />
              </span>
              <span style={{ width: 1, height: 12, background: 'rgba(128,128,128,0.3)', flexShrink: 0 }} />
              <span style={{ display: 'flex', alignItems: 'center', gap: 2, flexShrink: 0 }}>
                <span style={{ width: 14, height: 10, borderRadius: 2, background: bgCard, display: 'inline-block', border: '1px solid rgba(128,128,128,0.3)', cursor: 'pointer' }} onContextMenu={e => copyColor(bgCard, e)} />
                <span style={{ width: 6, height: 6, borderRadius: 1, background: textOnCard, display: 'inline-block', cursor: 'pointer' }} onContextMenu={e => copyColor(textOnCard, e)} />
              </span>
              <span style={{ fontSize: 11, opacity: 0.7, marginLeft: 2 }}>⭐ {p.name}</span>
              <span className="saved-pal-delete" style={{ fontSize: 9, opacity: 0.35, marginLeft: 'auto', cursor: 'pointer' }}
                onClick={e => { e.stopPropagation(); Modal.confirm({ title: 'Delete palette', content: `Remove "${p.name}"?`, okText: 'Delete', okType: 'danger', onOk: () => { removeSavedPalette(p.ts); setSavedPals(loadSavedPalettes()); } }); }}>✕</span>
            </span>
          ),
        };
      }),
    ] : []),
  ];

  const pageCountRef = useRef(0);
  const importInputRef = useRef(null);
  const processingPageIdRef = useRef(null);

  const sessionIdRef = useRef(sessionId);
  useEffect(() => { sessionIdRef.current = sessionId; }, [sessionId]);

  // resizable split
  const [splitPct, setSplitPct] = useState(38);
  const isDragging = useRef(false);
  const bodyRef = useRef(null);

  const chatEndRef = useRef(null);
  const chatScrollRef = useRef(null);
  const savedScrollTop = useRef(0);
  useEffect(() => { chatEndRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [messages]);
  useEffect(() => {
    if (visible && chatScrollRef.current) {
      chatScrollRef.current.scrollTop = savedScrollTop.current;
    }
  }, [visible]);

  const onMouseDown = useCallback(() => {
    isDragging.current = true;
    document.body.style.cursor = 'col-resize';
    document.body.style.userSelect = 'none';
    // overlay to capture mousemove over iframe
    const mask = document.createElement('div');
    mask.id = '__resize-mask__';
    mask.style.cssText = 'position:fixed;inset:0;z-index:9999;cursor:col-resize;';
    document.body.appendChild(mask);
  }, []);

  useEffect(() => {
    const onMove = (e) => {
      if (!isDragging.current || !bodyRef.current) return;
      const rect = bodyRef.current.getBoundingClientRect();
      const pct = ((e.clientX - rect.left) / rect.width) * 100;
      setSplitPct(Math.min(Math.max(pct, 25), 50));
    };
    const onUp = () => {
      isDragging.current = false;
      document.body.style.cursor = '';
      document.body.style.userSelect = '';
      document.getElementById('__resize-mask__')?.remove();
    };
    window.addEventListener('mousemove', onMove);
    window.addEventListener('mouseup', onUp);
    return () => { window.removeEventListener('mousemove', onMove); window.removeEventListener('mouseup', onUp); };
  }, []);

  const TOOL_RE = /\n?⚙️\s*`([A-Za-z]+)\s+(\d+)\.html`(?:\s*×(\d+))?\n?/g;
  const TOOL_GENERIC_RE = /\n?⚙️\s*`([^`]+?)`(?:\s*×(\d+))?\n?/g;
  const TOOL_COMMENT_RE = /\n?<!-- TOOL:(tool_call|tool_call_update):(.+?)(?:\s*×(\d+))? -->\n?/g;
  const parseContent = (text) => {
    let clean = stripAnsi(text);
    clean = clean.replace('#HTML_FILE_READY', '').trim();
    // Convert <!-- TOOL:... --> markers to ⚙️ format for TOOL_RE/TOOL_GENERIC_RE parsing
    clean = clean.replace(TOOL_COMMENT_RE, (m, type, name, count) => {
      if (type === 'tool_call') {
        const cnt = count ? ` ×${count}` : '';
        return `\n⚙️ \`${name}\`${cnt}\n`;
      }
      return '';
    });
    const parts = [];
    let last = 0;
    const countMap = {};  // key -> max count seen
    let m;
    // First pass: page-specific tool calls — keep last (highest count) per page id
    while ((m = TOOL_RE.exec(clean)) !== null) {
      if (m.index > last) parts.push(clean.slice(last, m.index));
      const key = m[1] + '_' + m[2];  // action + pageId, e.g. "Editing_1777020742861"
      const count = m[3] ? parseInt(m[3]) : 1;
      const page = savedPages.find(p => String(p.id) === m[2]);
      const name = page?.title || 'page';
      const idx = savedPages.findIndex(p => String(p.id) === m[2]);
      const action = m[1];
      const iconMap = { Creating: '📄', Reading: '📖', Writing: '✍️', Editing: '✏️' };
      if (!countMap[key] || count >= countMap[key]) {
        countMap[key] = count;
        // Remove previous entry for same key and replace
        const prev = parts.findIndex(p => typeof p === 'object' && p._key === key);
        if (prev >= 0) parts.splice(prev, 1);
        parts.push({ action, name, icon: iconMap[action] || '⚙️', index: idx >= 0 ? idx + 1 : null, count, _key: key });
      }
      last = m.index + m[0].length;
    }
    if (last < clean.length) parts.push(clean.slice(last));
    // Second pass: generic tool calls
    const parts2 = [];
    const genericCountMap = {};
    parts.forEach(p => {
      if (typeof p !== 'string') { parts2.push(p); return; }
      let last2 = 0; let m2;
      TOOL_GENERIC_RE.lastIndex = 0;
      while ((m2 = TOOL_GENERIC_RE.exec(p)) !== null) {
        if (m2.index > last2) parts2.push(p.slice(last2, m2.index));
        const label = m2[1];
        const count = m2[2] ? parseInt(m2[2]) : 1;
        if (!genericCountMap[label] || count >= genericCountMap[label]) {
          genericCountMap[label] = count;
          const prev = parts2.findIndex(q => typeof q === 'object' && q._key === label);
          if (prev >= 0) parts2.splice(prev, 1);
          parts2.push({ action: label, name: '', icon: '⚙️', index: null, generic: true, count, _key: label });
        }
        last2 = m2.index + m2[0].length;
      }
      if (last2 < p.length) parts2.push(p.slice(last2));
    });
    const textOnly = parts2.filter(p => typeof p === 'string').join('').trim();
    const tools = parts2.filter(p => typeof p === 'object');
    return { textOnly, tools };
  };

  const fetchHtmlFile = useCallback(async (pageId) => {
    try {
      const res = await fetch(`/solu/tools/vizcraft/file?page_id=${pageId}&t=${Date.now()}`);
      if (!res.ok) return;
      const data = await res.json();
      if (!data.html) return;
      let vars = getEffectiveVars();
      const raw = data.html;
      // AI Palette mode: extract AI-generated :root vars, store, and apply to all pages
      const extracted = extractRootVars(raw);
      if (extracted) {
        vars = extracted;
        setActiveAiVars(extracted);
        saveActiveAiVars(extracted);
        pushAiPalette(extracted);
        if (themeKey !== 'ai-palette') {
          setThemeKey('ai-palette');
          saveThemeKey('ai-palette');
        }
      }
      const pid = Number(pageId) || pageId;
      setRawHtmlBoth(raw);
      syncedRef.current = { id: String(pageId), html: raw };
      setPreviewHtml(injectThemeWithEditMode(raw, vars, bgColorKey, editMode));
      setPreviewKey(k => k + 1);
      setSavedPages(prev => {
        const exists = prev.find(p => p.id === pid);
        const updated = exists
          ? prev.map(p => p.id === pid ? { ...p, html: injectThemeWithEditMode(raw, vars, bgColorKey, editMode), raw } : p)
          : [...prev, { id: pid, title: extractTitle(raw) || `Page ${++pageCountRef.current}`, html: injectThemeWithEditMode(raw, vars, bgColorKey, editMode), raw }];
        // Apply extracted AI palette to all other pages
        if ((themeKey === 'ai-palette' || themeKey.startsWith('saved:')) && vars) {
          return updated.map(p => p.id === pid ? p : { ...p, html: injectThemeWithEditMode(p.raw || p.html, vars, bgColorKey, editMode) });
        }
        return updated;
      });
      setActivePageId(pid);
    } catch (e) { console.warn('fetchHtmlFile failed:', e); }
  }, [themeKey, activeAiVars, bgColorKey, editMode, injectThemeWithEditMode]);

  const sendMessage = async (question) => {
    if (!question.trim() || loading) return;
    const editPage = editingPageId ? savedPages.find(p => p.id === editingPageId) : null;
    setEditingPageId(null);
    setInput('');
    const refPage = refPageId ? savedPages.find(p => p.id === refPageId) : null;
    setRefPageId(null);
    setShowRefMenu(false);
    processingPageIdRef.current = null;
    setLoading(true);
    setMessages(prev => [...prev,
      { role: 'user', content: editPage ? `✏️ Editing "${editPage.title}": ${question}` : question, ref: refPage ? { title: refPage.title, id: refPage.id } : null },
      { role: 'ai', content: '', loading: true }
    ]);

    try {
      let sid = sessionIdRef.current;
      if (!sid) {
        const res = await addSession({ eid });
        if (res.code === 200) { sid = res.data; setSessionId(sid); sessionIdRef.current = sid; }
      }
      // Use activePageId as page_id, or generate a new one for a fresh page
      const pageId = activePageId || Date.now();
      processingPageIdRef.current = String(pageId);
      // Sync current HTML to page-specific file (skip if unchanged)
      const htmlToSync = rawHtmlRef.current || '';
      const pid = String(pageId);
      if (syncedRef.current.id !== pid || syncedRef.current.html !== htmlToSync) {
        await fetch('/solu/tools/vizcraft/file', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ page_id: pid, html: htmlToSync }),
        });
        syncedRef.current = { id: pid, html: htmlToSync };
      }
      const filePath = `/tmp/lumina_studio/${pageId}.html`;
      const currentHtml = rawHtmlRef.current || '';
      const currentPage = savedPages.find(p => p.id === pageId);
      const pageTitle = currentPage?.title || '';
      const refPage = refPageId ? savedPages.find(p => p.id === refPageId) : null;
      const refSection = refPage
        ? `\nReference page title: ${refPage.title || ''}\nReference HTML:\n${refPage.raw || refPage.html}\n`
        : '';
      // Build color direction for AI based on selected theme
      const themeObj = THEMES.find(x => x.key === themeKey);
      const colorDir = themeObj?.colorDirection ? `\nColor direction: ${themeObj.colorDirection}` : '';
      const themeReminder = /theme|palette|color|style|light|dark|amber|cyan|lavender|ocean|forest|cosmic|rosé|rose/i.test(question)
        ? '\nIMPORTANT: When changing theme, you MUST update ALL :root CSS variables together as a complete set — ALL backgrounds (--bg-base, --bg-surface, --bg-card, --bg-elevated, --bg-hover), ALL text colors (--text-on-base, --text-on-card, --text-primary, --text-secondary, --text-muted, --text-secondary-base, --text-muted-base), ALL border colors (--border-base, --border-card, --border), and ALL accent colors. Every variable must harmonize. Do NOT only change --bg-base while leaving --bg-card/--bg-surface unchanged. Light themes need light backgrounds + dark text; dark themes need dark backgrounds + light text.'
        : '';
      const fullQuestion = currentHtml
        ? `HTML file: ${filePath}${pageTitle ? `\nPage title: ${pageTitle}` : ''}${colorDir}${themeReminder}${refSection}\nCurrent HTML:\n${currentHtml}\n\nUser request: ${question}`
        : `HTML file: ${filePath}${colorDir}${themeReminder}${refSection}\nUser request: ${question}`;
      const currentHistory = [...chatHistory, { question: fullQuestion, answer: '', status: 1, id: '' }];
      let fullText = '';
      await agentChatStream('vizcraft', { eid, sessionId: sid, chatHistory: currentHistory, llm, agent: '@vizcraft' }, (chunk, full) => {
        fullText = full;
        setMessages(prev => { const u = [...prev]; u[u.length - 1] = { role: 'ai', content: full, loading: false }; return u; });
      });

      // Always fetch the file after stream — agent may forget #HTML_FILE_READY
      await fetchHtmlFile(String(pageId));

      setChatHistory(prev => [...prev, { question: fullQuestion, answer: fullText, status: 1, id: '' }]);
    } catch (e) {
      setMessages(prev => { const u = [...prev]; u[u.length - 1] = { role: 'ai', content: `Error: ${e.message}`, loading: false }; return u; });
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => { setMessages([]); setPreviewHtml(''); setRawHtmlBoth(''); setSessionId(null); setChatHistory([]); setShowCode(false); setActivePageId(null); };

  const handleNewPage = () => {
    const id = Date.now();
    pageCountRef.current += 1;
    const title = `Page ${pageCountRef.current}`;
    setSavedPages(prev => [...prev, { id, title, html: '', raw: '' }]);
    setActivePageId(id);
    setRawHtmlBoth('');
    setPreviewHtml('');
    setSessionId(null);
    sessionIdRef.current = null;
    setMessages([]);
    setChatHistory([]);
    setShowCode(false);
    setEditMode(false);
    setEditPanel(null);
    setEditingPageId(null);
  };

  const extractTitle = (html) => {
    const stripTags = s => s.replace(/<[^>]+>/g, '').replace(/[\u{1F300}-\u{1FFFF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}]/gu, '').trim();
    const titleMatch = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
    if (titleMatch) {
      const t = stripTags(titleMatch[1]);
      if (t && t.toLowerCase() !== 'untitled' && t.length > 1) return t;
    }
    const h1Match = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
    if (h1Match) { const t = stripTags(h1Match[1]); if (t && t.length > 1) return t; }
    const h2Match = html.match(/<h2[^>]*>([\s\S]*?)<\/h2>/i);
    if (h2Match) { const t = stripTags(h2Match[1]); if (t && t.length > 1) return t; }
    return null;
  };

  const handleSavePage = () => {
    if (!previewHtml) return;
    pageCountRef.current += 1;
    const id = Date.now();
    const title = extractTitle(previewHtml) || `Page ${pageCountRef.current}`;
    setSavedPages(prev => [...prev, { id, title, html: previewHtml, raw: rawHtml }]);
    setActivePageId(id);
  };

  const handleSelectPage = (page) => {
    // Save current changes back to the active page before switching
    if (previewHtml && activePageId) {
      setSavedPages(prev => prev.map(p => p.id === activePageId ? { ...p, html: previewHtml, raw: rawHtml } : p));
    }
    setPreviewHtml(page.html);
    setRawHtmlBoth(page.raw || page.html);
    setActivePageId(page.id);
    setShowCode(false);
  };

  const handleDeletePage = (e, id) => {
    e.stopPropagation();
    const page = savedPages.find(p => p.id === id);
    Modal.confirm({
      title: t('genAi.lumina.deletePage'),
      content: t('genAi.lumina.deletePageConfirm', { title: page?.title || t('genAi.lumina.thisPage') }),
      okText: t('genAi.delete'),
      okButtonProps: { danger: true },
      onOk: () => {
        if (editingPageId === id) setEditingPageId(null);
        if (refPageId === id) setRefPageId(null);
        setSavedPages(prev => {
          const next = prev.filter(p => p.id !== id);
          if (activePageId === id) {
            const last = next[next.length - 1];
            if (last) { setPreviewHtml(last.html); setRawHtmlBoth(last.raw || last.html); setActivePageId(last.id); }
            else { setPreviewHtml(''); setRawHtmlBoth(''); setActivePageId(null); }
          }
          return next;
        });
      },
    });
  };

  const handleImport = (e) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = (ev) => {
      try {
        const html = ev.target.result;
        // Extract PAGES array from exported demo HTML
        const match = html.match(/const PAGES = (\[\s*\{[\s\S]*?\}\s*\]);/);
        if (!match) { alert(t('genAi.lumina.invalidFile')); return; }
        const pages = JSON.parse(match[1]);
        if (!Array.isArray(pages) || pages.length === 0) { alert(t('genAi.lumina.noPagesFound')); return; }
        // Extract palette from first uploaded page and switch to ai-palette
        const firstRaw = pages[0].html.replace(/<script id="html-edit-listener">[\s\S]*?<\/script>/, '');
        const uploadedVars = extractRootVars(firstRaw);
        if (uploadedVars) {
          setActiveAiVars(uploadedVars);
          saveActiveAiVars(uploadedVars);
          pushAiPalette(uploadedVars);
          setThemeKey('ai-palette');
          saveThemeKey('ai-palette');
        }
        const imported = pages.map((p, idx) => {
          pageCountRef.current += 1;
          const raw = p.html.replace(/<script id="html-edit-listener">[\s\S]*?<\/script>/, '');
          return {
            id: Date.now() + idx,
            title: p.title || `Page ${pageCountRef.current}`,
            raw,
            html: injectThemeWithEditMode(raw, uploadedVars || '', bgColorKey, false),
          };
        });
        if (savedPages.length > 0) {
          const modal = Modal.confirm({
            title: t('genAi.lumina.importPages'),
            content: t('genAi.lumina.importMergePrompt'),
            okText: t('genAi.lumina.replace'),
            okButtonProps: { danger: true },
            cancelText: t('genAi.cancel'),
            footer: (_, { OkBtn, CancelBtn }) => (
              <>
                <CancelBtn />
                <Button onClick={() => {
                  setSavedPages(prev => [...prev, ...imported]);
                  const last = imported[imported.length - 1];
                  setPreviewHtml(last.html);
                  setRawHtmlBoth(last.raw);
                  setActivePageId(last.id);
                  modal.destroy();
                }}>{ t('genAi.lumina.merge')}</Button>
                <OkBtn />
              </>
            ),
            onOk: () => {
              setSavedPages(imported);
              const last = imported[imported.length - 1];
              setPreviewHtml(last.html);
              setRawHtmlBoth(last.raw);
              setActivePageId(last.id);
            },
          });
        } else {
          setSavedPages(imported);
          const last = imported[imported.length - 1];
          setPreviewHtml(last.html);
          setRawHtmlBoth(last.raw);
          setActivePageId(last.id);
        }
      } catch (err) {
        alert(t('genAi.lumina.parseFailed', { error: err.message }));
      }
    };
    reader.readAsText(file);
    e.target.value = '';
  };

  const handleExportDemo = () => {
    if (savedPages.length === 0) return;
    const defaultName = savedPages[0] ? (savedPages[0].title || 'vizcraft-demo') : 'vizcraft-demo';
    let fileName = defaultName;
    Modal.confirm({
      title: 'Download Demo',
      content: <AntInput defaultValue={defaultName} placeholder="File name" onChange={e => { fileName = e.target.value; }} addonAfter=".html" />,
      okText: 'Download',
      onOk: () => {
        const name2 = (fileName.trim() || defaultName).replace(/\.html$/i, '');
        const pagesJson = JSON.stringify(savedPages.map(p => ({ title: p.title, html: p.html.replace(/<script id="html-edit-listener">[\s\S]*?<\/script>/, '') }))).replace(/<\/script>/gi, '<\\/script>');
    const demoHtml = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>${name2}</title>
<style>
  *{box-sizing:border-box;margin:0;padding:0}
  body{display:flex;height:100vh;overflow:hidden;font-family:'Segoe UI',sans-serif;background:#0a0a1a;color:#f1f5f9}
  #sidebar{width:200px;flex-shrink:0;background:#111827;border-right:1px solid #1f2937;display:flex;flex-direction:column;overflow:hidden;transition:width 0.25s ease}
  #sidebar.collapsed{width:0;border-right:none}
  #sidebar-header{padding:16px;font-size:13px;font-weight:600;color:#94a3b8;text-transform:uppercase;letter-spacing:.5px;border-bottom:1px solid #1f2937;display:flex;align-items:center;justify-content:space-between;gap:8px;white-space:nowrap}
  #sidebar-header span{background:linear-gradient(90deg,#667eea,#764ba2);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text}
  #toggle-btn{background:none;border:none;color:#94a3b8;cursor:pointer;font-size:14px;padding:2px 4px;border-radius:4px;flex-shrink:0;transition:color 0.15s}
  #toggle-btn:hover{color:#f1f5f9}
  #nav{flex:1;overflow-y:auto;padding:8px}
  .nav-item{padding:9px 12px;border-radius:8px;cursor:pointer;font-size:13px;color:#94a3b8;transition:all .15s;margin-bottom:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border:1px solid transparent;position:relative}
  .nav-item:hover{background:rgba(102,126,234,.1);color:#f1f5f9;border-color:rgba(102,126,234,.2)}
  .nav-item.active{background:rgba(102,126,234,.18);color:#a5b4fc;border-color:rgba(102,126,234,.4);font-weight:500}
  .nav-preview{position:fixed;left:208px;width:280px;height:180px;background:#111827;border:1px solid rgba(102,126,234,.4);border-radius:10px;overflow:hidden;box-shadow:0 8px 32px rgba(0,0,0,.6);pointer-events:none;opacity:0;transition:opacity 0.15s;z-index:200}
  .nav-preview.show{opacity:1}
  .nav-preview iframe{width:400%;height:400%;transform:scale(0.25);transform-origin:0 0;border:none;pointer-events:none}
  .nav-preview-label{position:absolute;bottom:0;left:0;right:0;background:rgba(0,0,0,.6);color:#a5b4fc;font-size:10px;padding:3px 8px;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  #sidebar-footer{padding:12px;border-top:1px solid #1f2937;font-size:10px;color:#475569;text-align:center;white-space:nowrap}
  #main{flex:1;display:flex;flex-direction:column;overflow:hidden;min-width:0}
  #topbar{height:44px;background:#111827;border-bottom:1px solid #1f2937;display:flex;align-items:center;padding:0 16px;gap:12px;flex-shrink:0}
  #show-sidebar-btn{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.1);color:#94a3b8;padding:4px 8px;border-radius:6px;cursor:pointer;font-size:13px;transition:all .15s;display:none}
  #show-sidebar-btn:hover{color:#f1f5f9;background:rgba(255,255,255,.12)}
  #page-title{font-size:14px;font-weight:500;color:#f1f5f9}
  #page-counter{font-size:11px;color:#475569;margin-left:auto}
  #prev-btn,#next-btn{background:rgba(102,126,234,.15);border:1px solid rgba(102,126,234,.3);color:#a5b4fc;padding:4px 12px;border-radius:6px;cursor:pointer;font-size:12px;transition:all .15s;opacity:.3}
  #prev-btn:hover,#next-btn:hover{background:rgba(102,126,234,.3);opacity:1}
  #prev-btn:disabled,#next-btn:disabled{opacity:.15;cursor:default}
  #fs-btn{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.15);color:#94a3b8;padding:4px 10px;border-radius:6px;cursor:pointer;font-size:12px;transition:all .15s}
  #fs-btn:hover{background:rgba(255,255,255,.15);color:#f1f5f9}
  #frame-wrap{flex:1;overflow:hidden;position:relative}
  iframe{width:100%;height:100%;border:none}
  body.fullscreen #sidebar,body.fullscreen #topbar{display:none}
  body.fullscreen #main{position:fixed;inset:0;z-index:9999}
  body.fullscreen #frame-wrap{height:100vh}
  #fs-nav{display:none;position:fixed;top:16px;right:16px;z-index:10000;background:rgba(17,24,39,0.92);border:none;border-radius:12px;padding:8px 16px;gap:12px;align-items:center;backdrop-filter:blur(8px);box-shadow:0 8px 32px rgba(0,0,0,.5);opacity:.1;transition:opacity .25s}
  #fs-nav::before{content:'';position:fixed;top:0;right:0;width:200px;height:80px;z-index:-1}
  #fs-nav:hover,#fs-nav:focus-within{opacity:1}
  body.fullscreen #fs-nav{display:flex}
  #fs-nav span{font-size:12px;color:#94a3b8;min-width:48px;text-align:center}
  .fn-btn{background:rgba(102,126,234,.2);border:none;color:#a5b4fc;padding:5px 14px;border-radius:8px;cursor:pointer;font-size:13px;transition:all .15s;position:relative;overflow:hidden}
  .fn-btn:hover{background:rgba(102,126,234,.4);color:#fff}
  .fn-btn:active::after{content:'';position:absolute;inset:0;background:radial-gradient(circle at var(--x,50%) var(--y,50%),rgba(255,255,255,.4) 0%,transparent 60%);animation:ripple .5s ease-out}
  .fn-btn:disabled{opacity:.3;cursor:default}
  #fs-exit{background:rgba(255,255,255,.06);border:none;color:#64748b;padding:5px 10px;border-radius:8px;cursor:pointer;font-size:12px;transition:all .15s;margin-left:8px;position:relative;overflow:hidden}
  #fs-exit:hover{color:#f1f5f9;background:rgba(255,255,255,.12)}
  #fs-exit:active::after{content:'';position:absolute;inset:0;background:radial-gradient(circle at var(--x,50%) var(--y,50%),rgba(255,255,255,.3) 0%,transparent 60%);animation:ripple .5s ease-out}
  @keyframes ripple{from{transform:scale(0);opacity:1}to{transform:scale(2.5);opacity:0}}
</style>
</head>
<body>
<div id="sidebar">
  <div id="sidebar-header">🎨 <span>Lumina Studio</span><button id="toggle-btn" onclick="toggleSidebar()" title="Collapse sidebar">&#x276E;</button></div>
  <div id="nav"></div>
  <div id="nav-preview" class="nav-preview">
    <iframe id="nav-preview-frame" sandbox="allow-scripts"></iframe>
    <div class="nav-preview-label" id="nav-preview-label"></div>
  </div>
  <div id="sidebar-footer">Generated by Lumina Studio AI</div>
</div>
<div id="main">
  <div id="topbar">
    <span id="page-title">—</span>
    <button id="show-sidebar-btn" onclick="toggleSidebar()" title="Show sidebar">&#x276F;</button>
    <span id="page-counter"></span>
    <button id="prev-btn" onclick="go(-1)">&#8592; Prev</button>
    <button id="next-btn" onclick="go(1)">Next &#8594;</button>
    <button id="fs-btn" onclick="toggleFullscreen()">&#x26F6; Fullscreen</button>
  </div>
  <div id="frame-wrap"><iframe id="preview" sandbox="allow-scripts allow-same-origin"></iframe></div>
</div>
<div id="fs-nav">
  <button class="fn-btn" id="fn-prev" onclick="go(-1)">&#8592; Prev</button>
  <span id="fn-counter"></span>
  <button class="fn-btn" id="fn-next" onclick="go(1)">Next &#8594;</button>
  <button id="fs-exit" onclick="toggleFullscreen()">&#x2716; Exit</button>
</div>
<script>
const PAGES = ${pagesJson};
let cur = 0;
function render(i){
  cur=i;
  var frame=document.getElementById('preview');
  frame.srcdoc=PAGES[i].html;
  frame.onload=function(){try{frame.contentDocument.addEventListener('keydown',handleKey)}catch(e){}};
  document.getElementById('page-title').textContent=PAGES[i].title;
  const counter=(i+1)+' / '+PAGES.length;
  document.getElementById('page-counter').textContent=counter;
  document.getElementById('fn-counter').textContent=counter;
  document.getElementById('prev-btn').disabled=i===0;
  document.getElementById('next-btn').disabled=i===PAGES.length-1;
  document.getElementById('fn-prev').disabled=i===0;
  document.getElementById('fn-next').disabled=i===PAGES.length-1;
  document.querySelectorAll('.nav-item').forEach((el,idx)=>el.classList.toggle('active',idx===i));
}
function go(d){if(cur+d>=0&&cur+d<PAGES.length){render(cur+d);document.activeElement&&document.activeElement.blur();var fw=document.getElementById('frame-wrap');fw.style.pointerEvents='none';document.addEventListener('mousemove',function rm(){fw.style.pointerEvents='';document.removeEventListener('mousemove',rm);},{once:true});}}
function toggleSidebar(){
  const sb=document.getElementById('sidebar');
  const btn=document.getElementById('toggle-btn');
  const showBtn=document.getElementById('show-sidebar-btn');
  const collapsed=sb.classList.toggle('collapsed');
  btn.innerHTML=collapsed?'&#x276F;':'&#x276E;';
  btn.title=collapsed?'Expand sidebar':'Collapse sidebar';
  showBtn.style.display=collapsed?'block':'none';
}

function toggleFullscreen(){
  if(!document.fullscreenElement){
    document.documentElement.requestFullscreen();
    document.body.classList.add('fullscreen');
    document.getElementById('fs-btn').textContent='\u2716 Exit Fullscreen';
  } else {
    document.exitFullscreen();
    document.body.classList.remove('fullscreen');
    document.getElementById('fs-btn').textContent='\u26F6 Fullscreen';
  }
}
document.addEventListener('fullscreenchange',()=>{
  if(!document.fullscreenElement){
    document.body.classList.remove('fullscreen');
    document.getElementById('fs-btn').textContent='\u26F6 Fullscreen';
  }
});
document.addEventListener('keydown',handleKey);
function handleKey(e){
  if(e.key==='ArrowLeft')go(-1);
  if(e.key==='ArrowRight')go(1);
  if(e.key==='F11'||e.key==='f'){e.preventDefault();toggleFullscreen();}
  if(e.key==='Escape'&&document.body.classList.contains('fullscreen')){
    document.body.classList.remove('fullscreen');
    document.getElementById('fs-btn').textContent='\u26F6 Fullscreen';
  }
}
const nav=document.getElementById('nav');
const navPreview=document.getElementById('nav-preview');
const navPreviewFrame=document.getElementById('nav-preview-frame');
const navPreviewLabel=document.getElementById('nav-preview-label');
let previewTimer=null;
PAGES.forEach((p,i)=>{
  const el=document.createElement('div');
  el.className='nav-item';
  el.textContent=(i+1)+'. '+p.title;
  el.onclick=()=>render(i);
  el.onmouseenter=()=>{
    clearTimeout(previewTimer);
    previewTimer=setTimeout(()=>{
      const rect=el.getBoundingClientRect();
      navPreview.style.top=Math.min(rect.top, window.innerHeight-190)+'px';
      navPreviewFrame.srcdoc=p.html;
      navPreviewLabel.textContent=p.title;
      navPreview.classList.add('show');
    },120);
  };
  el.onmouseleave=()=>{
    clearTimeout(previewTimer);
    navPreview.classList.remove('show');
  };
  nav.appendChild(el);
});
document.querySelectorAll('.fn-btn,#fs-exit').forEach(function(b){b.addEventListener('mousedown',function(e){var r=b.getBoundingClientRect();b.style.setProperty('--x',(e.clientX-r.left)+'px');b.style.setProperty('--y',(e.clientY-r.top)+'px');})});
render(0);
<\/script>
</body>
</html>`;
    const blob = new Blob([demoHtml], { type: 'text/html' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = name2 + '.html';
        a.click();
        URL.revokeObjectURL(url);
      },
    });
  };

  const chatW = previewFull ? '0%' : `${splitPct}%`;
  const previewW = previewFull ? '100%' : `${100 - splitPct}%`;

  return (
    <div className={pageFull ? styles.pageFull : styles.page}>
      <style>{`.ant-select-selection-item .saved-pal-delete{display:none}.lumina-theme-dropdown .rc-virtual-list-holder{scrollbar-width:thin;scrollbar-color:${token.colorBorder} transparent}.lumina-theme-dropdown .rc-virtual-list-holder::-webkit-scrollbar{width:3px}.lumina-theme-dropdown .rc-virtual-list-holder::-webkit-scrollbar-thumb{background:${token.colorBorder};border-radius:3px}.lumina-theme-dropdown .rc-virtual-list-holder::-webkit-scrollbar-track{background:transparent}`}</style>

      {/* ── Color tooltip ── */}
      {/* ── Header ── */}
      <div className={styles.header}>
        <div className={styles.headerTitle}>
          <span>{t('genAi.lumina.title')}</span>
          <span className={styles.headerBadge}>AI</span>
        </div>
        <Divider type="vertical" style={{ height: 20, margin: '0 4px' }} />
        <span style={{ fontSize: 11, color: token.colorTextQuaternary }}>
          {messages.length > 0 ? t('genAi.lumina.turnCount', { count: Math.ceil(messages.length / 2) }) : t('genAi.lumina.newSession')}
        </span>

        <div className={styles.headerRight}>
          <Select
            value={llm} onChange={setLlm} size="small"
            style={{ width: 160 }} options={luminaLlmList}
            variant="borderless"
          />
          <Divider type="vertical" style={{ height: 16, margin: '0 2px' }} />
          <Select
            value={themeKey}
            size="small"
            style={{ width: 280 }}
            variant="borderless"
            popupMatchSelectWidth={false}
            listHeight={400}
            classNames={{ popup: { root: "lumina-theme-dropdown" } }}
            onChange={(val) => {
              // Saved palette: apply vars and switch to ai-palette
              if (val.startsWith('saved:')) {
                const ts = parseInt(val.split(':')[1], 10);
                const pal = savedPals.find(p => p.ts === ts);
                if (pal) {
                  setThemeKey(val); saveThemeKey(val);
                  const effVars = pal.vars;
                  setSavedPages(prev => {
                    const newPages = prev.map(p => ({ ...p, html: injectThemeWithEditMode(p.raw || p.html, effVars, bgColorKey, editMode) }));
                    if (rawHtml) setPreviewHtml(injectThemeWithEditMode(rawHtml, effVars, bgColorKey, editMode));
                    else if (activePageId) { const active = newPages.find(p => p.id === activePageId); if (active) setPreviewHtml(active.html); }
                    return newPages;
                  });
                }
                return;
              }
              setThemeKey(val);
              saveThemeKey(val);
              const effVars = getEffectiveVars(val);
              setSavedPages(prev => {
                const newPages = prev.map(p => ({ ...p, html: injectThemeWithEditMode(p.raw || p.html, effVars, bgColorKey, editMode) }));
                if (rawHtml) { setPreviewHtml(injectThemeWithEditMode(rawHtml, effVars, bgColorKey, editMode)); }
                else if (activePageId) { const active = newPages.find(p => p.id === activePageId); if (active) setPreviewHtml(active.html); }
                return newPages;
              });
            }}
            options={themeOptions}
          />
          <Button size="small" type="text" className={styles.btnHeaderIcon} icon={<ColumnWidthOutlined />} onClick={() => setPreviewFull(v => !v)} />
          <Button size="small" type="text" className={styles.btnHeaderIcon} icon={pageFull ? <FullscreenExitOutlined /> : <FullscreenOutlined />}
              onClick={() => setPageFull(v => !v)} />
        </div>
      </div>

      {/* ── Body ── */}
      <div className={styles.body} ref={bodyRef}>

        {/* Left: Chat */}
        {!previewFull && (
          <div className={styles.chatPanel} style={{ width: chatW }}>
            <div className={styles.chatPanelHeader}>
              <span>{t('genAi.lumina.conversation')}</span>
              {tokenEstimate > 0 && (() => {
                const maxT = getMaxTokens(llm);
                const pct = ((tokenEstimate / maxT) * 100).toFixed(1);
                const color = pct > 80 ? '#ff6b6b' : pct > 50 ? '#ffd93d' : '#8b949e';
                return (
                  <span style={{ marginLeft: 'auto', fontSize: 10, color, opacity: 0.9 }}>
                    ~{tokenEstimate > 1000 ? `${(tokenEstimate/1000).toFixed(1)}k` : tokenEstimate} / {maxT > 1000 ? `${(maxT/1000).toFixed(0)}k` : maxT} ({pct}%)
                  </span>
                );
              })()}
            </div>

            <div className={styles.chatMessages}
              ref={chatScrollRef}
              onScroll={() => { savedScrollTop.current = chatScrollRef.current?.scrollTop || 0; }}
            >
              {messages.length === 0 ? (
                <div className={styles.emptyState}>
                  <CodeOutlined className={styles.emptyIcon} />
                  <p className={styles.emptyTitle}>{t('genAi.lumina.startCreating')}</p>
                  <p className={styles.emptyDesc}>{t('genAi.lumina.startCreatingDesc')}</p>
                </div>
              ) : (
                messages.map((msg, i) => {
                  if (msg.role === 'user') return (
                    <div key={i} className={styles.userRow}>
                      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 4, maxWidth: '82%' }}>
                        {msg.ref && (
                          <span style={{ fontSize: 10, color: '#a5b4fc', background: 'rgba(102,126,234,0.1)', padding: '2px 8px', borderRadius: 6 }}>
                            📎 ref: {msg.ref.title} <span style={{ opacity: 0.5 }}>#{String(msg.ref.id).slice(-4)}</span>
                          </span>
                        )}
                        <div className={styles.userBubble}>{msg.content}</div>
                      </div>
                      <div className={cx(styles.avatar, styles.userAvatar)}><UserOutlined /></div>
                    </div>
                  );
                  if (msg.loading) return (
                    <div key={i} className={styles.aiRow}>
                      <div className={cx(styles.avatar, styles.aiAvatar)}><RobotOutlined /></div>
                      <div className={styles.loadingBubble}>
                        <div className={styles.loadingDots}><span /><span /><span /></div>
                        <span>Generating...</span>
                        <span style={{ fontSize: 11, opacity: 0.5, marginLeft: 4 }}>{elapsedSecs}s</span>
                      </div>
                    </div>
                  );
                  const { textOnly, tools } = parseContent(msg.content);
                  const isLastAndLoading = loading && i === messages.length - 1;
                  return (
                    <div key={i} className={styles.aiRow}>
                      <div className={cx(styles.avatar, styles.aiAvatar)}><RobotOutlined /></div>
                      <div style={{ display: 'flex', flexDirection: 'column', gap: 8, maxWidth: '88%' }}>
                        {tools.length > 0 && (
                          <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
                            {tools.map((t, ti) => (
                              <span key={ti} style={{
                                display: 'inline-flex', alignItems: 'center', gap: 5,
                                background: t.generic ? 'rgba(148,163,184,0.1)' : t.action === 'Creating' ? 'rgba(78,205,196,0.1)' : 'rgba(162,155,254,0.1)',
                                border: `1px solid ${t.generic ? 'rgba(148,163,184,0.2)' : t.action === 'Creating' ? 'rgba(78,205,196,0.25)' : 'rgba(162,155,254,0.25)'}`,
                                borderRadius: 8, padding: '4px 10px', fontSize: 12,
                                color: t.generic ? '#94a3b8' : t.action === 'Creating' ? '#4ecdc4' : '#a29bfe',
                              }}>
                                <span>{t.icon}</span>
                                <span style={{ opacity: 0.7 }}>{t.action}</span>
                                {t.name && <span style={{ fontWeight: 600 }}>{t.name}</span>}
                                {t.index != null && <span style={{ opacity: 0.45, fontSize: 11 }}>#{t.index}</span>}
                                {!t.generic && <span style={{ opacity: 0.45, fontSize: 11 }}>(page)</span>}
                                {t.count > 1 && <span style={{ fontWeight: 700, fontSize: 11, opacity: 0.85 }}>×{t.count}</span>}
                              </span>
                            ))}
                          </div>
                        )}
                        {textOnly && <div className={styles.aiBubble} dangerouslySetInnerHTML={{ __html: md.render(textOnly.replace(/\n(?!\n)/g, '\n\n')) }} />}
                        {isLastAndLoading && (
                          <div className={styles.loadingBubble}>
                            <div className={styles.loadingDots}><span /><span /><span /></div>
                            <span>Working...</span>
                            <span style={{ fontSize: 11, opacity: 0.5, marginLeft: 4 }}>{elapsedSecs}s</span>
                          </div>
                        )}
                      </div>
                    </div>
                  );
                })
              )}
              <div ref={chatEndRef} />
            </div>

            {/* Suggestions */}
            {messages.length === 0 && (
              <div className={styles.suggestionsWrap}>
                <div className={styles.suggestionsLabel}>Quick start</div>
                <div className={styles.suggestionsGrid}>
                  {SUGGESTIONS.map((s, i) => (
                    <Button key={i} className={styles.suggestionBtn} onClick={() => sendMessage(s.prompt)}>
                      <span style={{ fontSize: 16 }}>{s.emoji}</span>
                      <span style={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                        <span style={{ fontWeight: 600, fontSize: 12 }}>{s.label}</span>
                        <span style={{ fontSize: 10, opacity: 0.65 }}>{s.desc}</span>
                      </span>
                    </Button>
                  ))}
                </div>
              </div>
            )}

            {/* Edit context banner */}
            {editingPageId && (() => {
              const ep = savedPages.find(p => p.id === editingPageId);
              return ep ? (
                <div style={{ padding:'6px 16px', background:'rgba(102,126,234,0.12)', borderTop:'1px solid rgba(102,126,234,0.25)', display:'flex', alignItems:'center', gap:8, fontSize:12, color:'#a5b4fc', flexShrink:0 }}>
                  <span style={{ fontSize:13 }}>✏️</span>
                  <span style={{ flex:1 }}>{t('genAi.lumina.editing')} <b>{ep.title}</b></span>
                  <span style={{ cursor:'pointer', opacity:0.6, fontSize:14 }} onClick={() => setEditingPageId(null)}>✕</span>
                </div>
              ) : null;
            })()}

            {/* Input */}
            <div className={styles.inputArea}>
              <div className={styles.inputBox} style={{ display: 'flex', flexDirection: 'column', gap: 0 }}>
                {refPageId && (() => {
                  const rp = savedPages.find(p => p.id === refPageId);
                  return rp ? (
                    <div style={{ display: 'flex', alignItems: 'center', gap: 6, padding: '4px 10px', background: 'rgba(102,126,234,0.12)', border: `1px solid rgba(102,126,234,0.25)`, borderRadius: '8px 8px 0 0', fontSize: 11, color: '#a5b4fc' }}>
                      <span>📎 {rp.title} <span style={{ opacity: 0.5, fontSize: 10 }}>#{String(rp.id)}</span></span>
                      <span style={{ cursor: 'pointer', opacity: 0.6, marginLeft: 'auto' }} onClick={() => setRefPageId(null)}>✕</span>
                    </div>
                  ) : null;
                })()}
                <div style={{ position: 'relative' }}>
                  <Input.TextArea
                    value={input}
                    onChange={e => {
                      const val = e.target.value;
                      setInput(val);
                      if (val.endsWith('@') && savedPages.length > 0) setShowRefMenu(true);
                      else setShowRefMenu(false);
                    }}
                    onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey && !showRefMenu) { e.preventDefault(); sendMessage(input); } if (e.key === 'Escape' && showRefMenu) { setShowRefMenu(false); } }}
                    onBlur={() => { setTimeout(() => { setShowRefMenu(false); setInput(prev => prev.endsWith('@') ? prev.slice(0, -1) : prev); }, 150); }}
                    placeholder={t('genAi.lumina.refPlaceholder')}
                    autoSize={{ minRows: 1, maxRows: 5 }}
                    disabled={loading}
                  />
                  {showRefMenu && (
                    <div style={{
                      position: 'absolute', bottom: '100%', left: 0, right: 0, marginBottom: 4,
                      background: token.colorBgElevated, border: `1px solid ${token.colorBorder}`,
                      borderRadius: 8, boxShadow: '0 4px 16px rgba(0,0,0,0.5)', zIndex: 100, overflow: 'hidden',
                    }}>
                      {savedPages.map(p => (
                        <div
                          key={p.id}
                          onClick={() => {
                            setRefPageId(p.id);
                            setInput(prev => prev.slice(0, -1));
                            setShowRefMenu(false);
                          }}
                          style={{
                            padding: '7px 12px', cursor: 'pointer', fontSize: 12,
                            color: token.colorText, display: 'flex', alignItems: 'center', gap: 8,
                          }}
                          onMouseEnter={e => e.currentTarget.style.background = token.colorFillSecondary}
                          onMouseLeave={e => e.currentTarget.style.background = ''}
                        >
                          <span style={{ opacity: 0.5 }}>📄</span>
                          <span>{p.title || `Page ${p.id}`}</span>
                          <span style={{ opacity: 0.4, fontSize: 10, marginLeft: 'auto' }}>#{String(p.id).slice(-4)}</span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              </div>
              <Button
                className={styles.sendBtn}
                icon={<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" style={{ color: '#fff', transform: 'rotate(-45deg)', display: 'block' }}><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>}
                onClick={() => sendMessage(input)}
                loading={loading}
                disabled={!input.trim()}
              />
            </div>
          </div>
        )}

        {/* Resize handle */}
        {!previewFull && (
          <div className={styles.resizeHandle} onMouseDown={onMouseDown} />
        )}

        {/* Right: Preview */}
        <div className={styles.previewPanel} style={{ width: previewW, flex: previewFull ? 1 : undefined }}>
          <div className={styles.previewHeader}>
            <span>{t('genAi.lumina.livePreview')}</span>
            {previewHtml && (
              <>
                <div className={styles.liveDot} />
                <span style={{ color: '#52c41a' }}>{t('genAi.lumina.live')}</span>
                <Divider type="vertical" style={{ height: 16, margin: '0 2px' }} />
                <Button size="small" type="text" icon={<PlusOutlined />} onClick={handleNewPage}
                  className={styles.btnNewPage}
                  title={t('genAi.lumina.newPage')}
                >
                  {t('genAi.lumina.newPage')}
                </Button>
                <Divider type="vertical" style={{ height: 16, margin: '0 2px' }} />
                <Button size="small" type="text" icon={<ClearOutlined />} onClick={handleClear}
                  className={styles.btnClear}
                  title={t('genAi.lumina.clearConversation')}
                >
                  {t('genAi.lumina.clear')}
                </Button>
              </>
            )}
            <div style={{ marginLeft: 'auto', display: 'flex', alignItems: 'center', background: 'rgba(255,255,255,0.04)', border: `1px solid ${token.colorBorder}`, borderRadius: 6, overflow: 'hidden' }}>
              {previewHtml && (
                <Button
                  size="small" type="text"
                  icon={<EditOutlined />}
                  disabled={loading}
                  onClick={() => setEditMode(v => {
                    const next = !v;
                    if (!next && previewHtml) {
                      if (activePageId) {
                        setSavedPages(prev => prev.map(p => p.id === activePageId ? { ...p, html: previewHtml } : p));
                      } else {
                        pageCountRef.current += 1;
                        const id = Date.now();
                        const title = extractTitle(previewHtml) || `Page ${pageCountRef.current}`;
                        setSavedPages(prev => [...prev, { id, title, html: previewHtml, raw: rawHtml }]);
                        setActivePageId(id);
                      }
                    }
                    return next;
                  })}
                  className={editMode ? styles.btnEditActive : styles.btnEdit}
                >
                  {editMode ? t('genAi.lumina.disableEdit') : t('genAi.edit')}
                </Button>
              )}
              {savedPages.length > 0 && (
                <Button size="small" type="text" icon={<DownloadOutlined />} onClick={handleExportDemo}
                  className={styles.btnDownload}
                  style={{ borderLeft: `1px solid ${token.colorBorder}` }}
                >
                  {t('genAi.lumina.download')}
                </Button>
              )}
              <Button size="small" type="text" icon={<UploadOutlined />} onClick={() => importInputRef.current?.click()}
                className={styles.btnUpload}
                style={{ borderLeft: `1px solid ${token.colorBorder}` }}
              >
                {t('genAi.lumina.upload')}
              </Button>
            </div>
            <input ref={importInputRef} type="file" accept=".html" style={{ display: 'none' }} onChange={handleImport} />

          </div>

          {previewHtml ? (
            showCode ? (
              <pre className={styles.codeView}>{previewHtml}</pre>
            ) : (
              <div className={styles.previewFrameWrap}>
                <iframe
                  key={previewKey}
                  ref={previewIframeRef}
                  className={styles.previewFrame}
                  title="preview"
                  sandbox="allow-scripts allow-same-origin"
                  srcDoc={previewHtml}
                />
                {editPanel && (
                  <div
                    style={{
                      position: 'fixed', top: 0, left: 0, right: 0, bottom: 0,
                      zIndex: 9998, background: 'rgba(0,0,0,0.3)',
                    }}
                  >
                    <div
                      style={{
                        position: 'fixed', top: '50%', left: '50%',
                        transform: 'translate(-50%,-50%)',
                        zIndex: 9999, background: 'whitesmoke',
                        border: '1px solid rgba(102,126,234,0.5)',
                        borderRadius: 8, boxShadow: '0 8px 24px rgba(0,0,0,0.5)',
                        padding: '10px 12px', width: 420,
                        display: 'flex', flexDirection: 'column', gap: 8,
                      }}
                      onClick={e => e.stopPropagation()}
                    >
                      <div style={{ fontSize: 10, color: '#475569', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
                        {t('genAi.lumina.editTag', { tag: editPanel.tag })}
                      </div>
                      <Input.TextArea
                        value={editText}
                        onChange={e => setEditText(e.target.value)}
                        onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); applyEdit(); } if (e.key === 'Escape') cancelEdit(); }}
                        autoSize={{ minRows: 4, maxRows: 10 }}
                        autoFocus
                        style={{ fontSize: 13, borderColor: 'rgba(102,126,234,0.5)', background: 'white', color: '#1e293b', borderRadius: 6 }}
                      />
                      <div style={{ display: 'flex', gap: 6, justifyContent: 'flex-end' }}>
                        <Button size="small" onClick={cancelEdit} style={{ fontSize: 12, color: '#ef4444', borderColor: '#fca5a5', background: 'rgba(239,68,68,0.06)' }}>{t('genAi.cancel')}</Button>
                        <Button size="small" type="primary" onClick={applyEdit} style={{ fontSize: 12, background: '#10b981', borderColor: '#10b981', color: '#fff', fontWeight: 600 }}>{t('genAi.lumina.apply')}</Button>
                      </div>
                    </div>
                  </div>
                )}
              </div>
            )
          ) : (
            <div className={styles.previewEmpty}>
              <CodeOutlined className={styles.previewEmptyIcon} />
              <p style={{ margin: 0, fontSize: 13, fontWeight: 500, color: token.colorTextTertiary }}>{t('genAi.lumina.noPreviewYet')}</p>
              <p style={{ margin: 0, fontSize: 12, color: token.colorTextQuaternary, lineHeight: 1.6, whiteSpace: 'pre-line' }}>
                {t('genAi.lumina.noPreviewDesc')}
              </p>
            </div>
          )}

          {/* Saved pages strip */}
          {savedPages.length > 0 && !showPagesStrip && (
            <Button
              size="small" type="text"
              icon={<UpOutlined />}
              onClick={() => setShowPagesStrip(true)}
              title={t('genAi.lumina.showPages')}
              style={{ position: 'absolute', bottom: 8, right: 8, color: '#0891b2', zIndex: 10, background: 'rgba(255,255,255,0.85)', borderRadius: 6, boxShadow: '0 1px 4px rgba(0,0,0,0.15)' }}
            />
          )}
          {savedPages.length > 0 && showPagesStrip && (
            <div style={{ display: 'flex', flexDirection: 'column' }}>
              {(() => {
                const ap = savedPages.find(p => p.id === activePageId);
                return ap ? (
                  <div style={{ padding: '3px 10px', fontSize: 11, color: '#667eea', fontWeight: 600, display: 'flex', alignItems: 'center', gap: 6, cursor: 'default' }}>
                    <span style={{ opacity: 0.5 }}>📄</span>
                    {renamingPageId === ap.id ? (
                      <input ref={renameRef} defaultValue={ap.title} autoFocus
                        onBlur={(e) => {
                          const t = e.target.value.trim();
                          if (t && t !== ap.title) setSavedPages(prev => prev.map(p => p.id === ap.id ? { ...p, title: t } : p));
                          setRenamingPageId(null);
                        }}
                        onKeyDown={(ev) => { if (ev.key === 'Enter') ev.target.blur(); }}
                        style={{ background: 'rgba(102,126,234,0.12)', border: 'none', borderBottom: '2px solid #667eea', outline: 'none', color: '#667eea', fontWeight: 600, fontSize: 11, padding: '1px 6px', borderRadius: 4, flex: 1, minWidth: 0 }}
                      />
                    ) : (
                      <span>{ap.title}</span>
                    )}
                    <span style={{ opacity: 0.35, fontSize: 10, flexShrink: 0 }}>#{String(ap.id)}</span>
                    <span style={{
                      cursor: 'pointer', fontSize: 12, marginLeft: 4,
                      ...(renamingPageId === ap.id ? { background: 'rgba(107,207,127,0.2)', padding: '0 4px', borderRadius: 4, opacity: 1 } : { opacity: 0.5 })
                    }} title={renamingPageId === ap.id ? t('genAi.save') : t('genAi.lumina.rename')} onClick={() => {
                      if (renamingPageId === ap.id) {
                        const t = renameRef.current?.value.trim();
                        if (t && t !== ap.title) setSavedPages(prev => prev.map(p => p.id === ap.id ? { ...p, title: t } : p));
                        setRenamingPageId(null);
                      } else {
                        setRenamingPageId(ap.id);
                      }
                    }}>{renamingPageId === ap.id ? '✓' : '✏️'}</span>
                  </div>
                ) : null;
              })()}
            <div className={styles.pagesStrip} style={{ position: 'relative' }}>
              <Button
                size="small" type="text"
                icon={<DownOutlined />}
                onClick={() => setShowPagesStrip(false)}
                title={t('genAi.lumina.hidePages')}
                style={{ position: 'absolute', top: 4, right: 6, color: '#0891b2', zIndex: 1 }}
              />
              <Button
                size="small" type="text"
                icon={<DeleteOutlined />}
                onClick={() => { Modal.confirm({ title: t('genAi.lumina.clearAllPages'), content: t('genAi.lumina.clearAllPagesConfirm'), okText: t('genAi.lumina.clear'), okButtonProps: { danger: true }, onOk: () => { setSavedPages([]); localStorage.removeItem('lumina_pages'); setActivePageId(null); setPreviewHtml(''); setRawHtmlBoth(''); setMessages([]); setChatHistory([]); setSessionId(null); setShowCode(false); setEditingPageId(null); setRefPageId(null); trimAiPalettes(5); } }); }}
                title={t('genAi.lumina.clearAllPages')}
                style={{ position: 'absolute', top: 4, right: 28, color: '#ef4444', zIndex: 1 }}
              />
              {savedPages.map((page) => (
                <div
                  key={page.id}
                  className={cx(styles.pageThumb, activePageId === page.id && styles.pageThumbActive)}
                  onClick={() => handleSelectPage(page)}
                  onMouseEnter={() => setHoveredThumbId(page.id)}
                  onMouseLeave={() => setHoveredThumbId(null)}
                  draggable
                  onDragStart={() => { dragSrcId.current = page.id; }}
                  onDragOver={e => e.preventDefault()}
                  onDrop={() => {
                    if (!dragSrcId.current || dragSrcId.current === page.id) return;
                    setSavedPages(prev => {
                      const arr = [...prev];
                      const fromIdx = arr.findIndex(p => p.id === dragSrcId.current);
                      const toIdx = arr.findIndex(p => p.id === page.id);
                      if (fromIdx < 0 || toIdx < 0) return prev;
                      const [item] = arr.splice(fromIdx, 1);
                      arr.splice(toIdx, 0, item);
                      return arr;
                    });
                    dragSrcId.current = null;
                  }}
                  title={page.title}
                >
                  <iframe
                    srcDoc={page.html}
                    sandbox="allow-scripts"
                    style={{ width: '400%', height: '400%', transform: 'scale(0.25)', transformOrigin: '0 0', border: 'none', pointerEvents: 'none' }}
                    title={page.title}
                  />
                  <div className={styles.pageThumbLabel}>
                    <span style={{ opacity: 0.5, fontSize: 9 }}>#{String(page.id).slice(-4)}</span>
                  </div>
                  <div
                    className={cx(styles.pageThumbDel, hoveredThumbId === page.id && styles.pageThumbDelVisible)}
                    onClick={(e) => { e.stopPropagation(); setRefPageId(page.id); }}
                    style={{ right: 20, background: refPageId === page.id ? 'rgba(78,205,196,0.95)' : 'rgba(78,205,196,0.7)' }}
                    title={t('genAi.lumina.referenceInChat')}
                  >@</div>
                  <div
                    className={cx(styles.pageThumbDel, hoveredThumbId === page.id && styles.pageThumbDelVisible)}
                    onClick={(e) => handleDeletePage(e, page.id)}
                  >✕</div>
                </div>
              ))}
            </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
