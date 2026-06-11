import { theme } from "antd";
import { useWelcomeStyles } from "./welcomeStyle";
import { useState, useEffect } from "react";
import { getAgentCount } from "@/servers/api/bai";

const { useToken } = theme;

const SOLUGEN_SHAREPOINT_URL = "https://ericsson.sharepoint.com/sites/PEG2AISite/SitePages/SoluGen.aspx?xsdata=MDV8MDJ8fGQ5ODk3OTM2MWUzNjRhMGM2M2UxMDhkZGQ0YzAzZDdhfDkyZTg0Y2ViZmJmZDQ3YWJiZTUyMDgwYzZiODc5NTNmfDB8MHw2Mzg5MDA2NDQyODY3MTg5NDV8VW5rbm93bnxWR1ZoYlhOVFpXTjFjbWwwZVZObGNuWnBZMlY4ZXlKRFFTSTZJbFJsWVcxelgwRlVVRk5sY25acFkyVmZVMUJQVEU5R0lpd2lWaUk2SWpBdU1DNHdNREF3SWl3aVVDSTZJbGRwYmpNeUlpd2lRVTRpT2lKUGRHaGxjaUlzSWxkVUlqb3hNWDA9fDF8TDJOb1lYUnpMekU1T21WbU56RTJOell5WWpKaU56UTVZalU0T0RVNU5HVm1aamc0Tm1ObVl6azNRSFJvY21WaFpDNTJNaTl0WlhOellXZGxjeTh4TnpVME5EWTNOakkzTmpBNXxlZTY4ZTM0NmE3Y2M0YTJiNjNlMTA4ZGRkNGMwM2Q3YXwyM2Y4NWU1ZTAxYzU0YjIxYjJkZDQ4ZWE4ZmVlNTljNw%3D%3D&sdata=NUQ3eTZ5dnM4bkgxaFkvMUU0aTBObGplL1k0OXpBZy91R2VURHhxQXRHVT0%3D&ovuser=92e84ceb-fbfd-47ab-be52-080c6b87953f%2Cskyler.ma%40ericsson.com&OR=Teams-HL&CT=1754467742904&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNTA3MDMxODgwOSIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D";
const TEAMS_CHANNEL_URL = "https://teams.microsoft.com/l/channel/19%3Aeee9e52c88524567bc93ebb3ed4d4bd9%40thread.tacv2/AI-Community%20Kiro%20CLI%20Agents%20Users?groupId=47a2e146-1483-4999-807d-52b33c7f3fa2&tenantId=92e84ceb-fbfd-47ab-be52-080c6b87953f";

const INFO_ITEMS = [
  { icon: '🤖', label: 'AI Agents', value: null },
  { icon: '⚡', label: 'Model APIs', value: 'EricAI · KiroCLI' },
  { icon: '💬', label: 'Support Channel', value: 'Teams', link: TEAMS_CHANNEL_URL },
  { icon: '📚', label: 'Docs', value: 'View Docs', nav: true },
];

const FEATURES = [
  { icon: '🧠', title: 'Multi-Agent Orchestration', desc: 'Coordinate specialized AI agents to tackle complex telecom engineering tasks end-to-end.' },
  { icon: '📡', title: 'Telecom Expertise', desc: 'Purpose-built for 5G/LTE network engineering with deep domain knowledge and tooling.' },
  { icon: '⚡', title: 'Real-time Processing', desc: 'Instant analysis, solution generation and parameter optimization powered by EricAI.' },
];

export default function WelcomeComponent({ styles, onClose, onDocs }) {
  const token_theme = useToken();
  const { styles: welcomeStyles } = useWelcomeStyles();
  const [copied, setCopied] = useState(false);
  const [agentCount, setAgentCount] = useState('...');

  useEffect(() => {
    getAgentCount().then(res => {
      if (res?.code === 200) setAgentCount(res.data);
    }).catch(() => {});
  }, []);

  const infoItems = INFO_ITEMS.map(item =>
    item.label === 'AI Agents' ? { ...item, value: String(agentCount) } : item
  );

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(SOLUGEN_SHAREPOINT_URL);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch (err) {
      console.error('Failed to copy: ', err);
    }
  };

  const handleLogin = () => {
    if (onClose) onClose();
  };

  const handleJump = () => {
    window.open(SOLUGEN_SHAREPOINT_URL, "_blank");
  };

  return (
    <div className={welcomeStyles.container}>
      {/* Ericsson Logo */}
      <div style={{ position: 'absolute', top: '20px', left: '20px', zIndex: 2 }}>
        <i className="icon icon-econ" style={{ fontSize: '28px', background: token_theme.token.headerLogoGradient, WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }} />
      </div>
      <div className={welcomeStyles.content}>

        {/* Hero */}
        <div className={welcomeStyles.badge}>✦ Agentic AI Platform</div>
        <h1 className={welcomeStyles.title}>
          <span className={welcomeStyles.titleLine1}>Solution Generation</span>
          <span className={welcomeStyles.titleLine2}>Agentic AI</span>
        </h1>
        <p className={welcomeStyles.subtitle}>Your AI-powered solution generation platform for telecom engineering</p>

        {/* Stats Row */}
        <div className={welcomeStyles.statsRow}>
          {infoItems.map((item, i) => (
            <div key={i} className={welcomeStyles.statItem}
              onClick={item.link ? () => window.open(item.link, '_blank') : item.nav ? onDocs : undefined}
              style={{ cursor: item.link || item.nav ? 'pointer' : 'default' }}
            >
              <span className={welcomeStyles.statIcon}>{item.icon}</span>
              <div>
                <div className={welcomeStyles.statValue}>{item.value}</div>
                <div className={welcomeStyles.statLabel}>{item.label}</div>
              </div>
            </div>
          ))}
        </div>

        {/* Action Cards */}
        <div className={welcomeStyles.sectionDivider} />
        <div className={welcomeStyles.grid}>
          <div className={welcomeStyles.card}>
            <div className={welcomeStyles.cardHeader}>
              <span className={welcomeStyles.cardIcon}>🏛️</span>
              <div>
                <h3 className={welcomeStyles.cardTitle}>eSoluGen Hub</h3>
                <p className={welcomeStyles.cardText}>Watch demo & explore resources</p>
              </div>
            </div>
            <div className={welcomeStyles.urlContainer}>
              <div className={welcomeStyles.urlContent}>
                <code className={welcomeStyles.urlCode}>{SOLUGEN_SHAREPOINT_URL}</code>
              </div>
              <div className={welcomeStyles.btnGroup}>
                <button className={welcomeStyles.iconBtn} onClick={handleCopy} title="Copy">
                  {copied ? (
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41L9 16.17z" fill="currentColor"/></svg>
                  ) : (
                    <svg width="16" height="16" viewBox="0 0 21 21" fill="none">
                      <path d="M7.96875 3.75C7.96875 2.50736 8.97611 1.5 10.2188 1.5H17.25C18.4926 1.5 19.5 2.50736 19.5 3.75V10.7812C19.5 12.0239 18.4926 13.0312 17.25 13.0312H13.7344V14.5312H17.25C19.3211 14.5312 21 12.8523 21 10.7812V3.75C21 1.67893 19.3211 0 17.25 0H10.2188C8.14768 2.90759e-07 6.46875 1.67893 6.46875 3.75V7.26562H7.96875V3.75Z" fill="currentColor"/>
                      <path d="M1.5 10.2188C1.5 8.97611 2.50736 7.96875 3.75 7.96875H10.7812C12.0239 7.96875 13.0312 8.97611 13.0312 10.2188V17.25C13.0312 18.4926 12.0239 19.5 10.7812 19.5H3.75C2.50736 19.5 1.5 18.4926 1.5 17.25V10.2188ZM0 17.25C1.41957e-07 19.3211 1.67893 21 3.75 21H10.7812C12.8523 21 14.5312 19.3211 14.5312 17.25V10.2188C14.5312 8.14768 12.8523 6.46875 10.7812 6.46875H3.75C1.67893 6.46875 3.69946e-08 8.14768 0 10.2188V17.25Z" fill="currentColor"/>
                    </svg>
                  )}
                </button>
                <button className={welcomeStyles.primaryBtn} onClick={handleJump}><span>Go →</span></button>
              </div>
            </div>
          </div>

          <div className={welcomeStyles.card}>
            <div className={welcomeStyles.cardHeader}>
              <span className={welcomeStyles.cardIcon}>🚀</span>
              <div>
                <h3 className={welcomeStyles.cardTitle}>Get Started</h3>
                <p className={welcomeStyles.cardText}>Sign in to access your workspace</p>
              </div>
            </div>
            <button className={welcomeStyles.loginButton} onClick={handleLogin}><span>Sign In →</span></button>
          </div>
        </div>
      </div>
    </div>
  );
}