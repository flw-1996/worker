import { createStyles } from 'antd-style';

export const useDocsStyles = createStyles(({ token, css }) => ({
  docsContainer: css`
    display: flex;
    height: calc(100vh - 46px);
  `,
  
  sidebar: css`
    width: 300px;
    background-color: ${token.colorBgContainer};
    border-right: 1px solid ${token.colorBorder};
    border-top-right-radius: 15px;
    border-bottom-right-radius: 15px;
    padding: 20px;
    overflow-y: auto;
    user-select: none;
    
    h3 {
      margin: 0 0 16px 0;
      color: ${token.colorText};
      font-size: 16px;
      font-weight: 500;
      font-family: ${token.docsNavFontFamily};
      padding-bottom: 8px;
      border-bottom: 1px solid ${token.colorBorder};
    }
  `,
  
  navItem: css`
    cursor: pointer;
    border-radius: 4px;
    margin-bottom: 2px;
    transition: all 0.2s;
    
    &:hover {
      background-color: ${token.colorBgTextHover};
    }
  `,
  
  directoryItem: css`
    padding: 8px 12px;
    font-size: ${token.docsNavFontSize};
    line-height: 1.3rem;
    font-weight: ${token.docsNavFontWeight};
    font-family: ${token.docsNavFontFamily};
    color: ${token.docsNavFontColor || token.colorText};
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: relative;
    
    .expand-icon {
      font-size: 12px;
      transition: transform 0.2s;
      
      &.expanded {
        transform: rotate(90deg);
      }
    }
  `,
  
  fileItem: css`
    padding: 6px 12px;
    font-size: calc(${token.docsNavFontSize} - 1px);
    font-weight: ${token.docsNavFontWeight};
    font-family: ${token.docsNavFontFamily};
    color: ${token.docsNavFontColor || token.colorText};
    position: relative;
    
    &:hover {
      background-color: ${token.colorBgTextHover};
    }
    
    &::before {
      content: '';
      position: absolute;
      left: -16px;
      top: 0;
      width: 3px;
      height: 0;
      background-color: rgb(157, 96, 249);
      border-radius: 2px;
      transition: height 0.2s ease;
    }
    
    &.active::before {
      height: 100%;
    }
  `,
  
  directoryContainer: css`
    position: relative;
    
    &::before {
      content: '';
      position: absolute;
      left: 4px;
      top: 32px;
      bottom: 0;
      width: 1px;
      background-color: ${token.colorBorder};
      z-index: 1;
    }
    
    &:not(.expanded)::before {
      display: none;
    }
  `,
  
  rootFileItem: css`
    padding: 8px 12px;
    font-size: ${token.docsNavFontSize};
    line-height: 1.3rem;
    font-weight: ${token.docsNavFontWeight};
    font-family: ${token.docsNavFontFamily};
    color: ${token.docsNavFontColor || token.colorText};
    position: relative;
    
    &::before {
      content: '';
      position: absolute;
      left: -16px;
      top: 0;
      width: 3px;
      height: 0;
      background-color: rgb(157, 96, 249);
      border-radius: 2px;
      transition: height 0.2s ease;
    }
    
    &.active::before {
      height: 100%;
    }
  `,
  
  navItemActive: css`
    font-weight: 700 !important;
  `,
  
  content: css`
    flex: 1;
    background-color: ${token.colorBgBase};
    padding: 20px;
    overflow-y: auto;
  `,
  
  contentHeader: css`
    margin-bottom: 20px;
    padding-bottom: 10px;
    border-bottom: 1px solid ${token.colorBorder};
    
    h2 {
      margin: 0;
      color: ${token.colorText};
      font-size: 24px;
      font-weight: 600;
    }
  `,
  
  markdownWrapper: css`
    background-color: ${token.colorBgContainer};
    padding: 24px;
    border-radius: 8px;
    border: 1px solid ${token.colorBorder};
    line-height: 1.6;
    min-height: 400px;
  `,
  
  emptyState: css`
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    color: ${token.colorTextSecondary};
    font-size: 16px;
  `,
  
  markdownContent: css`
    font-family: ${token.docsContentFontFamily};
    font-size: ${token.docsContentFontSize};
    line-height: 1.6;
    color: ${token.docsContentFontColor || token.colorText};
    
    h1 {
      font-size: 1.8em;
      margin: 1em 0 0.5em 0;
      font-weight: 520;
      border-bottom: 2px solid ${token.colorBorder};
      padding-bottom: 0.3em;
    }
    
    h2 {
      font-size: 1.5em;
      margin: 1.2em 0 0.5em 0;
      font-weight: 500;
      border-bottom: 1px solid ${token.colorBorder};
      padding-bottom: 0.2em;
    }
    
    h3 {
      font-size: 1.3em;
      margin: 1em 0 0.5em 0;
      font-weight: 480;
    }
    
    h4 {
      font-size: 1.1em;
      margin: 1em 0 0.5em 0;
      font-weight: 450;
    }
    
    p {
      margin: 1em 0;
      text-align: justify;
    }
    
    ul, ol {
      margin: 1em 0;
      padding-left: 2em;
    }
    
    li {
      margin: 0.3em 0;
    }
    
    strong {
      font-weight: 500;
    }
    
    code {
      background-color: ${token.colorFill};
      padding: 2px 6px;
      border-radius: 4px;
      font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
      font-size: 0.85em;
      color: ${token.colorError};
    }
    
    pre {
      background-color: ${token.colorFill};
      padding: 16px;
      border-radius: 20px;
      overflow-x: auto;
      margin: 1.5em 0;
      border: 1px solid ${token.colorBorder};
      
      code {
        background: none;
        padding: 0;
        color: ${token.docsCodeColor};
        font-size: 13px;
      }
      
      .token.function,
      .token.class-name { color: ${token.docsFunctionColor}; }
      .token.parameter { color: ${token.docsParameterColor}; }
    }
    
    a {
      color: ${token.colorPrimary};
      text-decoration: none;
      
      &:hover {
        text-decoration: underline;
      }
    }
    
    hr {
      border: none;
      border-top: 1px solid ${token.colorBorder};
      margin: 2em 0;
    }
    
    blockquote {
      border-left: 4px solid ${token.colorPrimary};
      margin: 1.5em 0;
      padding: 0 1em;
      color: ${token.colorTextSecondary};
      background-color: ${token.colorFillSecondary};
      border-radius: 0 4px 4px 0;
    }
    
    table {
      border-collapse: collapse;
      width: 100%;
      margin: 1.5em 0;
    }
    
    th, td {
      border: 1px solid ${token.colorBorder};
      padding: 8px 12px;
      text-align: left;
    }
    
    th {
      background-color: ${token.colorFillSecondary};
      font-weight: 600;
    }
    
    td {
    }
    
    .code-block-wrapper {
      position: relative;
      margin: 1.5em 0;
      border: 1px solid ${token.colorBorder};
      border-radius: 20px;
      overflow: hidden;
    }
    
    .copy-button {
      position: absolute;
      top: 0;
      right: 0;
      background: transparent;
      border: none;
      border-radius: 0 20px 0 0;
      padding: 12px 16px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: all 0.2s;
      color: ${token.colorTextSecondary};
      opacity: 0.8;
      z-index: 1;
      
      &:hover {
        color: #9d60f9;
        opacity: 1;
        transform: scale(1.15);
      }
      
      svg {
        width: 20px;
        height: 20px;
      }
    }
    
    .code-block-wrapper pre {
      margin: 0;
      border: none;
      border-radius: 20px;
    }
  `
}));