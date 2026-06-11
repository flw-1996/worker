import { useState, useEffect, useRef } from "react";
import { message, theme } from "antd";
import { marked } from 'marked';
import * as echarts from 'echarts';
import { useDocsStyles } from './docsStyle.jsx';
import { getMarkdownFiles, getMarkdownContent } from "@/servers/api";
import { THEME_KEY } from "@/utils/config";
import { getStorage } from "@/utils/storage";

const { useToken } = theme;

const MARKED_OPTIONS = {
  breaks: true,
  gfm: true,
  headerIds: true,
  mangle: false
};

const ERROR_MESSAGES = {
  LOADING: '<p>Error loading content</p>',
  FAILED: '<p>Failed to load content</p>'
};

export default function DocsComponent({ docsCache }) {
  const { styles: docsStyles } = useDocsStyles();
  const { token } = useToken();
  
  const getPageParam = () => {
    const hash = window.location.hash;
    const queryStart = hash.indexOf('?');
    if (queryStart === -1) return null;
    
    const queryString = hash.substring(queryStart + 1);
    const params = new URLSearchParams(queryString);
    return params.get('page');
  };
  
  const [pageParam, setPageParam] = useState(getPageParam());
  
  useEffect(() => {
    const handleHashChange = () => setPageParam(getPageParam());
    
    window.addEventListener('hashchange', handleHashChange);
    return () => window.removeEventListener('hashchange', handleHashChange);
  }, []);

  const processMoshellCode = (html) => {
    return html.replace(/<pre><code[^>]*>([\s\S]*?)<\/code><\/pre>/g, (match, code) => {
      const decoded = code
        .replace(/&lt;/g, '<')
        .replace(/&gt;/g, '>')
        .replace(/&amp;/g, '&')
        .replace(/&quot;/g, '"')
        .replace(/&#039;/g, "'")
        .replace(/&#39;/g, "'");
      
      if (!decoded.includes('#MOSHELL_CODE_START')) return match;
      
      const lines = decoded.split('\n');
      let inMoshell = false;
      const processedLines = lines.map(line => {
        if (line.trim() === '#MOSHELL_CODE_START') {
          inMoshell = true;
          return `<span style="color: #6c757d; font-style: italic;">${line}</span>`;
        }
        if (line.trim() === '#MOSHELL_CODE_STOP') {
          inMoshell = false;
          return `<span style="color: #6c757d; font-style: italic;">${line}</span>`;
        }
        if (!inMoshell) return line;
        
        const trimmed = line.trim();
        if (trimmed.startsWith('$')) {
          return `<span style="color: #039eb6;">${line}</span>`;
        }
        if (trimmed.startsWith('#')) {
          return `<span style="color: #6c757d; font-style: italic;">${line}</span>`;
        }
        if (trimmed.startsWith('print')) {
          return line.replace(/^(\s*)(print)\b/, '$1<span style="color: #c7b49f;">$2</span>')
            .replace(/\$(\w+)/g, '<span style="color: #039eb6;">$&</span>');
        }
        if (trimmed.startsWith('func ')) {
          return line.replace(/^(\s*)(func)(\s+)/, '$1<span style="color: #b83682;">$2</span>$3')
            .replace(/\$(\w+)/g, '<span style="color: #039eb6;">$&</span>');
        }
        if (trimmed.startsWith('for') || trimmed === 'done') {
          return line.replace(/^(\s*)(for|done)\b/, '$1<span style="color: #b40af8;">$2</span>')
            .replace(/\$(\w+)/g, '<span style="color: #039eb6;">$&</span>');
        }
        if (/^\s*(if|else|fi)\b/.test(line)) {
          return line.replace(/^(\s*)(if|else|fi)\b/, '$1<span style="color: #ff7f00;">$2</span>')
            .replace(/\$(\w+)/g, '<span style="color: #039eb6;">$&</span>');
        }
        return line
          .replace(/\b(endfunc)\b/g, '<span style="color: #b83682;">$1</span>')
          .replace(/\$(\w+)/g, '<span style="color: #039eb6;">$&</span>');
      });
      
      return `<pre><code>${processedLines.join('\n')}</code></pre>`;
    });
  };



  const processCurlCode = (html) => {
    let decoded = html;
    // 处理可能的双重编码，最多解码两次
    for (let i = 0; i < 2; i++) {
      const next = decoded
        .replace(/&amp;/g, '&')
        .replace(/&lt;/g, '<').replace(/&gt;/g, '>')
        .replace(/&quot;/g, '"').replace(/&#039;/g, "'").replace(/&#39;/g, "'");
      if (next === decoded) break;
      decoded = next;
    }
    const result = decoded.replace(/<pre><code([^>]*)>([\s\S]*?)<\/code><\/pre>/g, (match, attrs, code) => {
      const firstLine = code.split('\n')[0].trim();
      const isCurlBlock = firstLine.startsWith('curl') || firstLine.startsWith('kiro-cli');
      const hasSlashCmd = /^[ \t]*\/\S+/m.test(code);
      if (!isCurlBlock && !hasSlashCmd) return match;

      const argColor = token.docsArgColor || '#ffb347';
      let processed = code;

      if (isCurlBlock) {
        processed = processed.replace(/^([ \t]*)(curl|kiro-cli)(.*)/m, (_, indent, cmd, rest) => {
          const coloredRest = rest
            .replace(/(-fsSLk\S*)/g, '<span style="color:#80F4FF">$1</span>')
            .replace(/(--\S+)/g, `<span style="color:${argColor}">$1</span>`)
            .replace(/\b(bash)\s*$/g, '<span style="color:#808AFF">$1</span>');
          return `${indent}<span style="color:#808AFF">${cmd}</span>${coloredRest}`;
        });
      }

      processed = processed.replace(/^([ \t]*)(\/\S+)(.*)/mg, (_, indent, cmd, rest) =>
        `${indent}<span style="color:${argColor}">${cmd}</span>${rest}`
      );

      return `<pre><code${attrs}>${processed}</code></pre>`;
    });

    return result;
  };

  const addCopyButtonsToCodeBlocks = (html) => {
    const generateCodeId = () => 'code-' + Math.random().toString(36).substr(2, 9);
    const copyButtonHTML = (codeId) => `
      <div class="code-block-wrapper">
        <button class="copy-button" onclick="copyCode('${codeId}')" title="Copy code">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
            <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
            <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1"></path>
          </svg>
        </button>
        <pre><code`;
    
    let result = html;
    
    // Handle code blocks
    result = result.replace(/<pre><code([^>]*)>/g, (match, attributes) => {
      if (attributes.includes('language-moshell')) return match;
      const codeId = generateCodeId();
      return copyButtonHTML(codeId) + `${attributes} id="${codeId}">`;
    });
    
    result = result.replace(/<\/code><\/pre>(?!<\/div>)/g, '</code></pre></div>');
    
    return result;
  };

  const ECHARTS_COLORS = ['#5B8FF9', '#5AD8A6', '#F6BD16', '#E86452', '#6DC8EC', '#945FB9'];
  const echartsCleanupRef = useRef([]);

  const processEchartsBlocks = (html) => {
    return html.replace(/<pre><code[^>]*class="[^"]*language-echarts[^"]*"[^>]*>([\s\S]*?)<\/code><\/pre>/g, (_, raw) => {
      const json = raw.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;/g, "'");
      const escaped = json.replace(/'/g, '&#39;');
      return `<div class="echarts-container" data-echarts='${escaped}' style="width:70%;height:350px;margin:16px 0;"></div>`;
    });
  };

  const initEcharts = () => {
    // cleanup previous instances
    echartsCleanupRef.current.forEach(({ chart, ro }) => {
      ro.disconnect();
      chart.dispose();
    });
    echartsCleanupRef.current = [];

    const scope = contentRef.current;
    if (!scope) return;
    const containers = scope.querySelectorAll('.echarts-container');
    const isDark = (getStorage(THEME_KEY) || 'dark') === 'dark';
    containers.forEach(el => {
      try {
        const cfg = JSON.parse(el.getAttribute('data-echarts').replace(/&#39;/g, "'"));
        const chart = echarts.init(el, isDark ? 'dark' : undefined);
        const series = (cfg.series || []).map((s, i) => ({
          name: s.name,
          type: 'bar',
          data: s.values,
          itemStyle: { color: ECHARTS_COLORS[i % ECHARTS_COLORS.length] },
          barMaxWidth: 40,
          label: { show: true, position: 'top', fontSize: 12 }
        }));
        chart.setOption({
          title: { text: cfg.title, left: 'center', textStyle: { fontSize: 14 } },
          tooltip: { trigger: 'axis' },
          legend: series.length > 1 ? { bottom: 0 } : undefined,
          grid: { left: '3%', right: '4%', bottom: series.length > 1 ? '15%' : '3%', containLabel: true },
          xAxis: { type: 'category', data: cfg.categories, axisLabel: { interval: 0, fontSize: 11 } },
          yAxis: { type: 'value', max: cfg.yMax || undefined },
          series
        });
        const ro = new ResizeObserver(() => chart.resize());
        ro.observe(el);
        echartsCleanupRef.current.push({ chart, ro });
      } catch (e) {
        console.error('ECharts render error:', e);
      }
    });
  };

  const copyCode = (codeId) => {
    const codeElement = document.getElementById(codeId);
    if (!codeElement) return;
    const btn = codeElement.closest('.code-block-wrapper')?.querySelector('.copy-button');
    
    navigator.clipboard.writeText(codeElement.textContent).then(() => {
      if (!btn) return;
      const orig = btn.innerHTML;
      btn.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#3fb950" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>';
      setTimeout(() => { btn.innerHTML = orig; }, 1500);
    }).catch(() => {});
  };

  useEffect(() => {
    window.copyCode = copyCode;
    return () => delete window.copyCode;
  }, []);
  const [markdownFiles, setMarkdownFiles] = useState([]);
  const [filesLoaded, setFilesLoaded] = useState(false);
  const [expandedDirs, setExpandedDirs] = useState(new Set());
  const contentRef = useRef(null);
  
  const initializeContent = () => {
    if (!docsCache?.size) {
      return { selectedFile: null, htmlContent: '', contentCache: new Map() };
    }
    
    const introPath = Array.from(docsCache.keys()).find(path => path.includes('Introduction'));
    if (!introPath) {
      return { selectedFile: null, htmlContent: '', contentCache: new Map() };
    }
    
    const content = docsCache.get(introPath);
    marked.setOptions(MARKED_OPTIONS);
    let html = marked(content);
    html = processEchartsBlocks(html);
    html = processMoshellCode(html);
    html = processCurlCode(html);
    html = addCopyButtonsToCodeBlocks(html);
    
    return {
      selectedFile: introPath,
      htmlContent: html,
      contentCache: new Map([[introPath, html]])
    };
  };
  
  const initialState = initializeContent();
  const [selectedFile, setSelectedFile] = useState(initialState.selectedFile);
  const [htmlContent, setHtmlContent] = useState(initialState.htmlContent);
  const [contentCache, setContentCache] = useState(initialState.contentCache);

  useEffect(() => {
    if (htmlContent) {
      window.Prism?.highlightAll();
      initEcharts();
    }
  }, [htmlContent]);

  const toggleDirectory = (dirName) => {
    setExpandedDirs(prev => {
      const newSet = new Set(prev);
      newSet.has(dirName) ? newSet.delete(dirName) : newSet.add(dirName);
      return newSet;
    });
  };

  const organizeFiles = (files) => {
    const rootFiles = [];
    // topDirs: { dirName: { files: [], subDirs: { subDirName: [files] } } }
    const topDirs = {};

    files.forEach(file => {
      if (!file.directory) {
        rootFiles.push(file);
      } else if (!file.parent_directory) {
        // depth=1: 直接在顶级目录下
        topDirs[file.directory] = topDirs[file.directory] || { files: [], subDirs: {} };
        topDirs[file.directory].files.push(file);
      } else {
        // depth=2: 在子目录下，parent_directory 是顶级目录
        topDirs[file.parent_directory] = topDirs[file.parent_directory] || { files: [], subDirs: {} };
        const sub = topDirs[file.parent_directory].subDirs;
        sub[file.directory] = sub[file.directory] || [];
        sub[file.directory].push(file);
      }
    });

    return { organized: topDirs, rootFiles };
  };

  const loadMarkdownFiles = async () => {
    if (filesLoaded || markdownFiles.length > 0) return;
    
    setFilesLoaded(true);
    
    try {
      const result = await getMarkdownFiles();
      if (result.code === 200) {
        setMarkdownFiles(result.data);
      }
    } catch (error) {
      console.error('Failed to load markdown files:', error);
      setFilesLoaded(false);
    }
  };

  const processAndSetContent = (filePath, content) => {
    marked.setOptions(MARKED_OPTIONS);
    let html = marked(content);
    html = processEchartsBlocks(html);
    html = processMoshellCode(html);
    html = processCurlCode(html);
    html = addCopyButtonsToCodeBlocks(html);
    setContentCache(prev => new Map(prev).set(filePath, html));
    setHtmlContent(html);
    setSelectedFile(filePath);
  };
  
  const expandFileDirectory = (filePath) => {
    const targetFile = markdownFiles.find(file => file.path === filePath);
    if (!targetFile?.directory) return;
    if (targetFile.parent_directory) {
      setExpandedDirs(prev => {
        const next = new Set(prev);
        next.add(targetFile.parent_directory);
        next.add(`${targetFile.parent_directory}/${targetFile.directory}`);
        return next;
      });
    } else {
      setExpandedDirs(prev => new Set(prev).add(targetFile.directory));
    }
  };
  
  const updateUrlParam = (filePath) => {
    const fileName = filePath.split('/').pop().replace(/\.(md|markdown)$/, '');
    const newHash = `#/app/docs?page=${encodeURIComponent(fileName)}`;
    window.history.replaceState(null, '', newHash);
    setPageParam(fileName);
  };
  
  const loadFileContent = async (filePath) => {
    expandFileDirectory(filePath);
    updateUrlParam(filePath);
    contentRef.current?.scrollTo({ top: 0 });
    
    if (contentCache.has(filePath)) {
      setHtmlContent(contentCache.get(filePath));
      setSelectedFile(filePath);
      return;
    }

    if (docsCache?.has(filePath)) {
      const content = docsCache.get(filePath);
      processAndSetContent(filePath, content);
      return;
    }

    try {
      const result = await getMarkdownContent({ file: filePath });
      if (result.code === 200) {
        let content = result.data
          .replace(/^---[\s\S]*?---\n?/, '')
          .replace(/\\n/g, '\n');
        
        processAndSetContent(filePath, content);
      } else {
        setHtmlContent(ERROR_MESSAGES.LOADING);
      }
    } catch (error) {
      console.error('Failed to load file content:', error);
      setHtmlContent(ERROR_MESSAGES.FAILED);
    }
  };

  useEffect(() => {
    if (!filesLoaded && markdownFiles.length === 0) {
      loadMarkdownFiles();
    }
  }, [filesLoaded, markdownFiles.length]);

  const findMatchingFile = (pageParam) => {
    const decodedParam = decodeURIComponent(pageParam);
    
    return markdownFiles.find(file => {
      const fileName = file.name || file.path.split('/').pop().replace(/\.(md|markdown)$/, '');
      
      if (fileName === decodedParam) return true;
      
      const fileNameWithoutPrefix = fileName.replace(/^\d+_/, '');
      const paramWithoutPrefix = decodedParam.replace(/^\d+_/, '');
      return fileNameWithoutPrefix === paramWithoutPrefix;
    });
  };
  
  const loadFileContentWithoutNavigation = async (filePath) => {
    expandFileDirectory(filePath);
    
    if (contentCache.has(filePath)) {
      setHtmlContent(contentCache.get(filePath));
      setSelectedFile(filePath);
      return;
    }

    if (docsCache?.has(filePath)) {
      const content = docsCache.get(filePath);
      processAndSetContent(filePath, content);
      return;
    }

    try {
      const result = await getMarkdownContent({ file: filePath });
      if (result.code === 200) {
        let content = result.data
          .replace(/^---[\s\S]*?---\n?/, '')
          .replace(/\\n/g, '\n');
        
        processAndSetContent(filePath, content);
      } else {
        setHtmlContent(ERROR_MESSAGES.LOADING);
      }
    } catch (error) {
      console.error('Failed to load file content:', error);
      setHtmlContent(ERROR_MESSAGES.FAILED);
    }
  };

  useEffect(() => {
    if (markdownFiles.length === 0 || selectedFile) return;
    
    const currentPageParam = getPageParam();
    
    if (currentPageParam) {
      const targetFile = findMatchingFile(currentPageParam);
      if (targetFile) {
        loadFileContentWithoutNavigation(targetFile.path);
        return;
      }
    }
    
    const introFile = markdownFiles.find(file => file.name === 'Get started');
    if (introFile) {
      loadFileContentWithoutNavigation(introFile.path);
    }
  }, [markdownFiles, selectedFile]);


  useEffect(() => {
    const container = contentRef.current;
    if (!container) return;
    const handleClick = (e) => {
      const link = e.target.closest('a[href]');
      if (!link) return;
      const match = link.getAttribute('href').match(/[#/]*app\/docs\?page=([^&"]+)/);
      if (!match) return;
      e.preventDefault();
      const targetFile = findMatchingFile(decodeURIComponent(match[1]));
      if (targetFile) loadFileContent(targetFile.path);
    };
    container.addEventListener('click', handleClick);
    return () => container.removeEventListener('click', handleClick);
  }, [markdownFiles, contentCache]);
  return (
    <div className={docsStyles.docsContainer}>
      <div className={docsStyles.sidebar}>
        <h3>Documentation</h3>
        {(() => {
          const { organized, rootFiles } = organizeFiles(markdownFiles);
          const isFileActive = (filePath) => selectedFile === filePath;
          const getNavItemClass = (filePath, additionalClass = '') => 
            `${docsStyles.navItem} ${additionalClass} ${isFileActive(filePath) ? `${docsStyles.navItemActive} active` : ''}`;
          
          return (
            <div>
              {rootFiles.map((file, index) => (
                <div 
                  key={`root-${index}`}
                  onClick={() => loadFileContent(file.path)}
                  className={getNavItemClass(file.path, docsStyles.rootFileItem)}
                >
                  {file.name}
                </div>
              ))}
              
              {Object.entries(organized).map(([dirName, dirData]) => {
                const isExpanded = expandedDirs.has(dirName);
                
                return (
                  <div key={dirName} className={`${docsStyles.directoryContainer} ${isExpanded ? 'expanded' : ''}`}>
                    <div 
                      className={`${docsStyles.navItem} ${docsStyles.directoryItem}`}
                      onClick={() => toggleDirectory(dirName)}
                    >
                      <span>{dirName}</span>
                      <span className={`expand-icon ${isExpanded ? 'expanded' : ''}`}>
                        <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                          <polyline points="9,18 15,12 9,6"></polyline>
                        </svg>
                      </span>
                    </div>
                    {isExpanded && (
                      <>
                        {dirData.files.map((file, index) => (
                          <div
                            key={`${dirName}-${index}`}
                            onClick={() => loadFileContent(file.path)}
                            className={getNavItemClass(file.path, docsStyles.fileItem)}
                            style={{ marginLeft: '20px' }}
                          >
                            {file.name}
                          </div>
                        ))}
                        {Object.entries(dirData.subDirs).map(([subDirName, subFiles]) => {
                          const subKey = `${dirName}/${subDirName}`;
                          const isSubExpanded = expandedDirs.has(subKey);
                          return (
                            <div key={subKey} className={`${docsStyles.directoryContainer} ${isSubExpanded ? 'expanded' : ''}`} style={{ marginLeft: '20px' }}>
                              <div
                                className={`${docsStyles.navItem} ${docsStyles.directoryItem}`}
                                onClick={() => toggleDirectory(subKey)}
                              >
                                <span>{subDirName}</span>
                                <span className={`expand-icon ${isSubExpanded ? 'expanded' : ''}`}>
                                  <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                                    <polyline points="9,18 15,12 9,6"></polyline>
                                  </svg>
                                </span>
                              </div>
                              {isSubExpanded && subFiles.map((file, index) => (
                                <div
                                  key={`${subKey}-${index}`}
                                  onClick={() => loadFileContent(file.path)}
                                  className={getNavItemClass(file.path, docsStyles.fileItem)}
                                  style={{ marginLeft: '20px' }}
                                >
                                  {file.name}
                                </div>
                              ))}
                            </div>
                          );
                        })}
                      </>
                    )}
                  </div>
                );
              })}
            </div>
          );
        })()}
      </div>
      
      <div ref={contentRef} className={docsStyles.content}>
        {selectedFile && htmlContent ? (
          <div>
            <div className={docsStyles.contentHeader}>
              <h2>{selectedFile.split('/').pop().replace(/\.(md|markdown)$/, '').replace(/^\d+_/, '')}</h2>
            </div>
            <div className={`${docsStyles.markdownWrapper} ${docsStyles.markdownContent}`} dangerouslySetInnerHTML={{ __html: htmlContent }} />
          </div>
        ) : (
          <div className={docsStyles.emptyState}>
            Select a document to view
          </div>
        )}
      </div>
    </div>
  );
}
