// ── Lumina Studio Theme Definitions ─────────────────────────────────────────
// Single source of truth for all theme color configurations.
// Must stay in sync with: solu_agent/agent_html_studio/PROMPT.md

export const THEMES = [
  {
    key: 'ai-palette',
    label: 'AI Palette',
    accent: '',
    vars: '',
  },
  {
    key: 'warm-light',
    label: 'Light Warm Sand',
    labelCN: '暖沙色',
    accent: '#b85c20',
    vars: `--bg-base:linear-gradient(148deg,#fdf6e8 0%,#f9edd6 50%,#f4e2c4 100%);--bg-surface:#fef8ed;--bg-card:#fffdf7;--bg-elevated:#faefd8;--bg-hover:rgba(180,90,30,0.07);--bg-disabled:#ecdcc0;--bg-selected:rgba(180,90,30,0.10);--accent:#b85c20;--accent-dim:rgba(184,92,32,0.13);--accent2:#7a4010;--accent2-dim:rgba(122,64,16,0.13);--accent3:#c47c00;--accent4:#5a7a3a;--accent5:#a0522d;--accent6:#8b6914;--success:#4a7c3a;--success-dim:rgba(74,124,58,0.13);--warning:#c47c00;--warning-dim:rgba(196,124,0,0.13);--danger:#b83020;--danger-dim:rgba(184,48,32,0.13);--info:#3a6a8a;--info-dim:rgba(58,106,138,0.13);--text-on-base:#2c1a08;--text-on-card:#261408;--text-secondary-base:#6b3a18;--text-muted-base:#9a7a58;--text-primary:#2c1a08;--text-secondary:#6b3a18;--text-muted:#9a7a58;--text-disabled:#c8a882;--border-base:rgba(180,90,30,0.16);--border-base-accent:rgba(180,90,30,0.40);--border-card:rgba(180,90,30,0.12);--border-card-accent:rgba(180,90,30,0.32);--border:rgba(180,90,30,0.12);--border-accent:rgba(180,90,30,0.32);--r-sm:6px;--r:10px;--r-lg:16px;--overlay:rgba(30,14,4,0.5);--shadow:0 4px 20px rgba(140,70,20,0.18);--glow:0 0 24px rgba(196,124,0,0.30);`,
    colorDirection: 'warm sand tone (暖沙色): light cream/amber background, warm terracotta accents, earthy tones',
  },
  {
    key: 'dark-starry',
    label: 'Dark Starry Night',
    labelCN: '星夜蓝',
    accent: '#3b9eff',
    vars: `--bg-base:linear-gradient(148deg,#080e1f 0%,#0b1228 50%,#0e1535 100%);--bg-surface:#0d1530;--bg-card:#111c3a;--bg-elevated:#162040;--bg-hover:rgba(64,148,255,0.08);--bg-disabled:#1a2545;--bg-selected:rgba(59,158,255,0.12);--accent:#3b9eff;--accent-dim:rgba(59,158,255,0.14);--accent2:#a78bfa;--accent2-dim:rgba(167,139,250,0.14);--accent3:#60d0ff;--accent4:#34d399;--accent5:#f472b6;--accent6:#818cf8;--success:#34d399;--success-dim:rgba(52,211,153,0.13);--warning:#fbbf24;--warning-dim:rgba(251,191,36,0.13);--danger:#f87171;--danger-dim:rgba(248,113,113,0.13);--info:#60d0ff;--info-dim:rgba(96,208,255,0.13);--text-on-base:#e8eeff;--text-on-card:#dde6ff;--text-secondary-base:#a0b4d8;--text-muted-base:#5a7099;--text-primary:#e8eeff;--text-secondary:#a0b4d8;--text-muted:#5a7099;--text-disabled:#2e4068;--border-base:rgba(59,158,255,0.14);--border-base-accent:rgba(59,158,255,0.38);--border-card:rgba(59,158,255,0.10);--border-card-accent:rgba(59,158,255,0.30);--border:rgba(59,158,255,0.10);--border-accent:rgba(59,158,255,0.30);--r-sm:6px;--r:10px;--r-lg:16px;--overlay:rgba(4,8,20,0.6);--shadow:0 4px 24px rgba(0,10,40,0.50);--glow:0 0 28px rgba(59,158,255,0.32);`,
    colorDirection: 'starry night blue tone (星夜蓝): deep navy/indigo dark background, electric blue accents, soft lavender secondary',
  },
];

// ── AI direction presets (quick-pick for chat input) ────────────────────────
export const AI_DIRECTIONS = [
  { label: 'Auto Light', labelCN: '自动浅色', color: '#f5f0e8', prompt: 'Surprise me with a creative light theme! Pick any unique color palette you like — be bold and original. The only rule: it must look completely different from the current theme. Light background, your choice of accent colors.' },
  { label: 'Auto Dark', labelCN: '自动深色', color: '#1a1a2e', prompt: 'Surprise me with a creative dark theme! Pick any unique color palette you like — be bold and original. The only rule: it must look completely different from the current theme. Dark background, your choice of accent colors.' },
  { label: 'Light Amber', labelCN: '琥珀色', color: '#d4920b', prompt: 'Please change the theme to a Light Amber style: warm amber/honey background, golden accents, soft cream tones (琥珀色暖光风格)' },
  { label: 'Light Rosé', labelCN: '玫瑰金', color: '#e8a0bf', prompt: 'Please change the theme to a Light Rosé Gold style: soft blush/rose background, rose-gold accents, warm pink tones (玫瑰金浅色风格)' },
  { label: 'Light Lavender', labelCN: '薰衣草', color: '#a78bfa', prompt: 'Please change the theme to a Light Lavender style: soft lavender/lilac background, purple accents, gentle pastel tones (薰衣草浅紫风格)' },
  { label: 'Dark Ocean', labelCN: '深海蓝', color: '#0ea5e9', prompt: 'Please change the theme to a Dark Ocean Blue style: deep navy background, cyan/teal accents, cool blue tones (深海蓝暗色风格)' },
  { label: 'Dark Forest', labelCN: '森林绿', color: '#22c55e', prompt: 'Please change the theme to a Dark Forest Green style: deep emerald background, lime/mint accents, earthy greens (森林绿暗色风格)' },
  { label: 'Dark Cosmic', labelCN: '星空紫', color: '#a855f7', prompt: 'Please change the theme to a Dark Cosmic Purple style: deep violet background, magenta/lavender accents, nebula tones (星空紫暗色风格)' },
];

// ── localStorage helpers for AI palettes ────────────────────────────────────
const AI_PALETTES_KEY = 'lumina_ai_palettes';
const THEME_KEY_STORAGE = 'lumina_theme_key';
const ACTIVE_AI_VARS_KEY = 'lumina_active_ai_vars';

export function loadThemeKey() {
  try { return localStorage.getItem(THEME_KEY_STORAGE) || 'ai-palette'; } catch { return 'ai-palette'; }
}
export function saveThemeKey(key) {
  try { localStorage.setItem(THEME_KEY_STORAGE, key); } catch {}
}

export function loadActiveAiVars() {
  try { return localStorage.getItem(ACTIVE_AI_VARS_KEY) || ''; } catch { return ''; }
}
export function saveActiveAiVars(vars) {
  try { localStorage.setItem(ACTIVE_AI_VARS_KEY, vars); } catch {}
}

export function loadAiPalettes() {
  try { return JSON.parse(localStorage.getItem(AI_PALETTES_KEY) || '[]'); } catch { return []; }
}
export function pushAiPalette(vars) {
  try {
    const arr = loadAiPalettes();
    arr.push({ vars, ts: Date.now() });
    localStorage.setItem(AI_PALETTES_KEY, JSON.stringify(arr));
  } catch {}
}
export function trimAiPalettes(maxCount = 5) {
  try {
    let arr = loadAiPalettes();
    if (arr.length > maxCount) arr = arr.slice(-maxCount);
    localStorage.setItem(AI_PALETTES_KEY, JSON.stringify(arr));
  } catch {}
}

// ── Saved (favorited) AI palettes ───────────────────────────────────────────
const SAVED_PALETTES_KEY = 'lumina_saved_palettes';

export function loadSavedPalettes() {
  try { return JSON.parse(localStorage.getItem(SAVED_PALETTES_KEY) || '[]'); } catch { return []; }
}
export const MAX_SAVED_PALETTES = 8;

export function savePalette(name, vars) {
  try {
    const arr = loadSavedPalettes();
    if (arr.length >= MAX_SAVED_PALETTES) return false;
    arr.push({ name, vars, ts: Date.now() });
    localStorage.setItem(SAVED_PALETTES_KEY, JSON.stringify(arr));
    return true;
  } catch { return false; }
}
export function removeSavedPalette(ts) {
  try {
    const arr = loadSavedPalettes().filter(p => p.ts !== ts);
    localStorage.setItem(SAVED_PALETTES_KEY, JSON.stringify(arr));
  } catch {}
}

// Extract :root CSS vars string from HTML
export function extractRootVars(html) {
  const m = html.match(/:root\s*\{([^}]*)\}/s);
  return m ? m[1].trim() : '';
}
