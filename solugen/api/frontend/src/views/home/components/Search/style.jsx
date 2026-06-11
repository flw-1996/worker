import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    genAiPanel: css`
      padding: 1 !important;
      height: 100% !important;
      width: 100% !important;
      overflow: hidden !important;
      flex: 1;
      box-sizing: border-box !important;
      background-color: ${token.colorBgLayout} !important;
      color: ${token.colorText} !important;
      padding-top: 1px !important;

      .llm-selector-dropdown {
        > .btn {
          color: ${token.colorTextSecondary} !important;
        }
        .menu {
          background-color: ${token.colorBgBase} !important;
          min-width: 320px !important;
          max-height: 60vh !important;
          overflow-y: auto !important;
          border-radius: ${token.borderRadiusLG}px !important;
          padding: 5px 0 !important;
          .item {
            background-color: ${token.colorBgBase} !important;
            transition: background-color 0.2s ease !important;
            &:hover {
              background-color: ${token.colorFillQuaternary} !important;
            }
          }
        }
      }

      &, .tile, .multi-panel-tile {
        padding-top: 6px !important;
      }

      .content {
        max-height: 100%;
        box-sizing: border-box !important;
        overflow: hidden;

        .multi-panel-tile {
          height: 100% !important;
          //flex: 1;
          box-sizing: border-box !important;

          .left-panel {
            box-sizing: border-box !important;
          }

          .right-panel {
            box-sizing: border-box !important;
            border-left: 1px solid ${token.colorBorder} !important;
            display: flex;
            flex-direction: column;
            max-height: 98vh !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.3s ease;
            transform-origin: right center;

            .header {
              height: 30px !important;
              display: flex !important;
              background-color: inherit;
              color: ${token.colorText} !important;

              span {
                .btn {
                  color: ${token.colorText} !important;
                  background-color: transparent !important;
                }
              }
            }

            .content {
              height: auto !important;
              max-height: calc(70vh - 50px) !important;
              overflow-y: auto !important;
            }
          }

          .mid-panel {
            height: 100% !important;
            box-sizing: border-box !important;
            width: 100%;

            .header { //设置height=0，不显示
              height: 0 !important;
              padding: 0 !important;
              box-sizing: border-box !important;
            }

            .content {
              height: 100%;
              box-sizing: border-box !important;
            }
          }
        }
      }

      .right-panel {
        //border: none !important;
        padding: 16px;
        box-sizing: border-box !important;
        border-radius: ${token.borderRadiusLG}px !important;
        border: 1px solid ${token.colorBorder} !important;
        transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.3s ease;
        transform-origin: right center;
        
        &.panel-enter {
          transform: translateX(100%);
          opacity: 0;
        }
        
        &.panel-enter-active {
          transform: translateX(0);
          opacity: 1;
        }
        
        &.panel-exit {
          transform: translateX(0);
          opacity: 1;
        }
        
        &.panel-exit-active {
          transform: translateX(100%);
          opacity: 0;
        }

        .header { //设置height=0，不显示
            height: 0 !important;
            padding: 0 !important;
            box-sizing: border-box !important;
          }

        .content {
          height:100% !important;
          box-sizing: border-box !important;

          .ant-conversations {
            height: calc(100vh - 350px) !important;
            overflow-y: auto !important;
            box-sizing: border-box !important;
          }
        }
      }
    `,

    layout: css`
      width: 100%;
      height: 100%;
      flex: 1;
      display: flex;
      justify-content: center;
      font-family: ${token.fontFamily} !important;
      box-sizing: border-box !important;
      position: relative;

      .ant-prompts {
        color: ${token.colorText};
      }
    `,


    menu: css`
      background: ${token.colorBgLayout};
      width: 280px;
      min-height: 100%;
      display: flex;
      flex-direction: column;
      box-sizing: border-box !important;
    `,

    conversations: css`
      padding: 0 12px;
      flex: 1;
      overflow-y: auto;
      box-sizing: border-box !important;
    `,

    placeholder: css`
      padding-top: 2px; //welcome距离顶部
    `,

    chat: css`
      max-height: 100%;
      box-sizing: border-box !important;
      width: 63vw;
      display: flex;
      flex-direction: column;
      overflow: auto;
      padding: ${token.paddingSM}px;
      padding-top: 5px;
      border-radius: ${token.borderRadiusLG}px;
      gap: 16px;
      flex-shrink: 0;
      transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
      position: relative;

      .messagesId {
        flex: 1;
        overflow-y: auto;
        scrollbar-width: thin;
        scrollbar-color: ${token.colorBorderSecondary} ${token.colorBgLayout};
        padding: 2px 16px 16px 16px;
        padding-top: 32px;
        background-color: ${token.colorBgLayout};
        color: ${token.colorText} !important;
        border-radius: ${token.borderRadiusSM}px;
        margin-bottom: 24px;
        box-sizing: border-box;
        max-height: 100%;
        min-height: 0;
        animation: fadeIn 0.4s ease-in;
        position: relative;
        
        &::-webkit-scrollbar {
          width: 12px;
        }
        
        &::-webkit-scrollbar-track {
          background: ${token.colorBgLayout};
          border-radius: 6px;
        }
        
        &::-webkit-scrollbar-thumb {
          background: ${token.colorBorderSecondary};
          border-radius: 6px;
          border: 2px solid ${token.colorBgLayout};
          
          &:hover {
            background: ${token.colorBorder};
          }
        }
        
        &::-webkit-scrollbar-button {
          display: none;
        }
      }

      .newChatPromptsId {
        flex-shrink: 0;
        height: auto;
        text-align: center;
        box-sizing: border-box;
        margin-bottom: 0;
        justify-content: center;
        align-items: center;
        animation: fadeIn 0.3s ease-in;
      }

      .ant-suggestion-wrapper {
        flex-shrink: 0;
        display: flex;
        align-items: center;
        justify-content: flex-end;
        box-sizing: border-box !important;
        padding: 0 12px;
        animation: none;
      }
      
      &.chat-empty {
        justify-content: flex-start;
        
        .messagesId {
          flex: 0 0 auto;
          margin-bottom: 0;
          margin-top: 10%;
          min-height: auto;
          overflow: visible;
        }
        
        .ant-suggestion-wrapper {
          margin-top: 1vh;
          animation: slideUpToCenter 0.5s cubic-bezier(0.4, 0, 0.2, 1);
          
          .ant-sender {
            .ant-sender-content {
              min-height: 90px !important;
              height: auto !important;
              max-height: 300px !important;
            }
          }
        }
      }
      
      @keyframes slideUpToCenter {
        from {
          transform: translateY(30vh);
          opacity: 0;
        }
        to {
          transform: translateY(0);
          opacity: 1;
        }
      }
    `,

    messages: css`
      .chatId.chat-empty & {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
      }
      
      .ant-bubble {
        box-sizing: border-box;
        animation: fadeInUp 0.3s ease-out;
        
        @keyframes fadeInUp {
          from {
            opacity: 0;
            transform: translateY(10px);
          }
          to {
            opacity: 1;
            transform: translateY(0);
          }
        }

      .ant-bubble-footer {
        margin-top: 2px; //消息下面复制，评分，刷新按钮离消息距离
        padding-left: 20px;
        .ant-space {
          padding-top: 0px; //消息下面复制，评分，刷新按钮离消息距离
          gap: 6px !important; //减小按钮之间的间距
        }
        .icon {
          opacity: 0.8;
          color: ${token.colorTextSecondary} !important;
          font-size: 16px;
          
          &.thumb-rated {
            color: #722ed1 !important;
            opacity: 1 !important;
          }
        }
        .ant-btn {
          font-size: 16px; //增大按钮尺寸
          padding: 4px 6px; //减小按钮内边距
        }
      }
        .ant-welcome .ant-typography { //欢迎词那里
          color: ${token.colorText} !important;
          font-family: ${token.fontFamily} !important;
          box-sizing: border-box;
        }
      }

      .ant-welcome-content-wrapper {
        h4 {
          background: ${token.accentGradient};
          background-size: 200% auto;
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
          font-weight: 600;
        }
      }

      .ant-bubble-start { //AI 回复背景设置
          .ant-bubble-content-wrapper {
            .ant-bubble-content {
              background-color: ${token.colorBgLayout} !important;
              border-radius: ${token.borderRadiusSM} !important;
              border: none !important;
              max-width: 95%;
              width: 100%;
            }
          }
          .ant-bubble-content.ant-bubble-content-filled,
          .ant-bubble-content,
          .ant-bubble-content-filled {
            background-color: ${token.colorBgLayout} !important;
            background: ${token.colorBgLayout} !important;
            &.ant-bubble-content-filled {
              background-color: ${token.colorBgLayout} !important;
              background: ${token.colorBgLayout} !important;
            }
            background-color: ${token.colorBgLayout} !important;
            position: relative;
            .ant-bubble-dot {
              &::before { //隐藏默认加载文字
                content: '' !important;
                display: none !important;
              }
              
              i {
                display: none !important;
              }
            }
          }
        }

      .ant-bubble-end {//用户发送问题背景设置
        .ant-bubble-content-wrapper {
          .ant-bubble-header {
            padding: 0;
            margin: 0;
            background: transparent;
          }
          
          .ant-bubble-content {
            background-color: ${token.questionBgColor} !important;
            border-radius: 20px 20px 4px 20px !important;
            border: 1.5px solid ${token.colorBorder} !important;
            max-width: 80%;
            text-align: left;
            white-space: pre-wrap;
            word-wrap: break-word;
          }
        }
      }
    `,

    mdTable: css`
      @keyframes sparkle-spin {
        0%, 100% {
          transform: scale(1) rotate(0deg);
        }
        25% {
          transform: scale(1.5) rotate(25deg);
        }
        50% {
          transform: scale(0.3) rotate(-25deg);
        }
        75% {
          transform: scale(1.4) rotate(20deg);
        }
      }
      
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
      
      table {
        width: auto;
        border: 1px solid ${token.colorBorder} !important;
        max-width: 100%;
        margin-bottom: 20px;
        border-collapse: collapse;
        background-color: transparent;

        thead > tr > th {
          padding: 8px;
          line-height: 1.6;
        }

        thead > tr > th {
          border: 1px solid ${token.colorBorder} !important;
          background-color: ${token.colorFill} !important;
        }

        tbody > tr:nth-child(2n) > td,
        tbody > tr:nth-child(2n) > th {
          background-color: ${token.colorFillSecondary} !important;;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${token.colorFillSecondary} !important;;
        }

        thead > tr > td,
        tbody > tr > th,
        tbody > tr > td,
        tfoot > tr > th,
        tfoot > tr > td {
          padding: 8px;
          line-height: 1.4285714;
          vertical-align: top;
          border: 1px solid ${token.colorBorder} !important;
        }
      }
      p {
        font-family: ${token.fontFamily} !important;
        color: ${token.colorText} !important;
        font-size: 14px;
        //font-weight: 450;

        strong {
          font-size: 15px;
          font-weight: 600;
        }
        
      }

      li {
        font-family: ${token.fontFamily} !important;
        color: ${token.colorText} !important;
        font-weight: 450;
        font-size: 13px;

        code {
          color: ${token.colorText} !important;
          background-color: ${token.colorFillSecondary};
          padding: 1px 5px;
          border-radius: 3px;
          font-size: 12px;
        }
      }

      h1, h2, h3, h4, h5, h6 {
        font-family: ${token.fontFamily} !important;
        //background-color: ${token.colorFill} !important;
        color: ${token.colorText} !important;
        margin-top: 16px;
        margin-bottom: 8px;
      }
      
      h1 {
        font-size: 18px !important;
        font-weight: 600;
      }
      
      h2 {
        font-size: 17px !important;
        font-weight: 600;
      }
      
      h3 {
        font-size: 16px !important;
        font-weight: 550;
      }
      
      h4 {
        font-size: 15px !important;
        font-weight: 550;
      }
      
      h5 {
        font-size: 14px !important;
        font-weight: 500;
      }
      
      h6 {
        font-size: 13px !important;
        font-weight: 500;
      }

      .code-block-wrapper {
        position: relative;
        margin: 12px 0;
        
        .code-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          background: ${token.colorFillSecondary};
          border: 1px solid ${token.colorBorder};
          border-bottom: none;
          border-radius: 6px 6px 0 0;
          padding: 10px 14px;
          font-size: 14px;
          font-weight: 500;
          
          .code-lang {
            color: ${token.colorTextSecondary};
            font-family: ${token.fontFamilyCode};
            text-transform: uppercase;
          }
          
          .code-copy-btn {
            background: transparent;
            border: none;
            border-radius: 4px;
            padding: 6px 8px;
            cursor: pointer;
            opacity: 0.7;
            transition: opacity 0.2s, background-color 0.2s;
            
            &:hover {
              opacity: 1;
              background: ${token.colorFillTertiary};
            }
            
            i {
              font-size: 14px;
              color: ${token.colorTextSecondary};
            }
          }
        }
        
        .code-copy-btn {
          position: absolute;
          top: 8px;
          right: 8px;
          background: ${token.colorBgLayout};
          border: none;
          border-radius: 4px;
          padding: 4px 8px;
          cursor: pointer;
          opacity: 0.7;
          transition: opacity 0.2s;
          z-index: 1;
          
          &:hover {
            opacity: 1;
            background: ${token.colorBgLayout};
          }
          
          i {
            font-size: 14px;
            color: ${token.colorText};
          }
        }
      }

      /* Moshell syntax highlight tokens */
      --moshell-comment: ${token.moshellComment};
      --moshell-keyword: ${token.moshellKeyword};
      --moshell-variable: ${token.moshellVariable};
      --moshell-placeholder: ${token.moshellPlaceholder};
      --moshell-function: ${token.moshellFunction};
      --moshell-control: ${token.moshellControl};
      --moshell-print: ${token.moshellPrint};
      --moshell-text: ${token.moshellText};

      pre {
        font-family: ${token.fontFamily} !important;
        background-color: ${token.colorBgLayout} !important;
        color: inherit;
        padding: 16px;
        border-radius: 6px;
        overflow-x: auto;
        line-height: 1.6;
        margin: 0;
        border: 1px dashed rgba(128, 128, 128, 0.15) !important;
        font-size: 12px;
        font-weight: 410;
        scrollbar-width: thin;
        scrollbar-color: ${token.colorBorderSecondary} ${token.colorBgLayout};
        will-change: contents;
        contain: layout style paint;
        width: 100%;
        
        .code-block-wrapper & {
          border-radius: 0 0 6px 6px;
          border-top: none;
        }
        
        &::-webkit-scrollbar {
          height: 6px;
        }
        
        &::-webkit-scrollbar-track {
          background: ${token.colorBgLayout};
        }
        
        &::-webkit-scrollbar-thumb {
          background: ${token.colorBorder};
          border-radius: 3px;
        }
        
        &::-webkit-scrollbar-thumb:hover {
          background: ${token.colorFill};
        }
        
        code {
          background-color: transparent !important;
          padding: 0 !important;
          font-weight: 410;
          color: inherit;

          &::selection, *::selection {
            background-color: rgba(118, 75, 162, 0.35) !important;
            color: inherit !important;
          }

          /* Prism token colors - defined here to override any inherited color */
          .token.comment, .token.prolog, .token.doctype, .token.cdata {
            color: ${token.colorTextTertiary} !important;
            font-style: italic;
          }
          .token.punctuation { color: ${token.colorTextSecondary} !important; }
          .token.tag { color: ${token.prismTag} !important; }
          .token.attr-name { color: ${token.prismAttrName} !important; }
          .token.attr-value, .token.string, .token.char, .token.inserted { color: ${token.prismString} !important; }
          .token.keyword, .token.atrule { color: ${token.prismKeyword} !important; }
          .token.function, .token.class-name { color: ${token.prismFunction} !important; }
          .token.number, .token.boolean, .token.constant, .token.symbol { color: ${token.prismNumber} !important; }
          .token.operator, .token.entity, .token.url { color: ${token.prismOperator} !important; }
          .token.regex, .token.important, .token.variable { color: ${token.prismVariable} !important; }
          .token.selector, .token.builtin { color: ${token.prismAttrName} !important; }
          .token.deleted { color: ${token.prismTag} !important; }
        }
      }
    `,

    userInputMessage: css` //用户输入消息内容样式
      font-size: 14px;
      font-weight: 400;
    `,

    userMessageMeta: css` //用户消息元数据（Ask agent · time）
      margin-bottom: 8px;
      font-size: 14px;
      color: #8c8c8c;
      display: flex;
      align-items: baseline;
      justify-content: flex-end;
      gap: 4px;
      -webkit-user-select: none;
      -moz-user-select: none;
      -ms-user-select: none;
      user-select: none;
      font-weight: 400;
      
      .time-text {
        font-size: 13px;
      }
    `,

    answerTime: css` //AI回复时间
      font-size: 13px;
    `,

    userMessageSparkle: css` //用户消息中的小星星样式
      background: linear-gradient(90deg, #065eeb 0%, #10b981 15%, #764ba2 30%, #45074c 45%, #9ab903 60%, #a14ffe 75%, #667eea 90%);
      background-size: 200% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      animation: gradient-shift 8s linear infinite;
      
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
    `,

    thinkingLoader: css` //AI思考中加载容器
      display: inline-block;
      font-size: 15px;
      font-family: ${token.fontFamily} !important;
      margin-bottom: 12px;
      padding-bottom: 8px;
      user-select: none;
    `,

    sparkleIcon: css` //✨图标动画
      display: inline-block;
      margin-right: 0.3em;
      background: linear-gradient(90deg, #065eeb 0%, #10b981 15%, #764ba2 30%, #45074c 45%, #9ab903 60%, #a14ffe 75%, #667eea 90%, #10b981 100%);
      background-size: 200% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      animation: sparkle-spin 1s ease-in-out infinite, gradient-shift 3s linear infinite;
      
      @keyframes sparkle-spin {
        0%, 100% {
          transform: scale(1) rotate(0deg);
        }
        25% {
          transform: scale(1.5) rotate(25deg);
        }
        50% {
          transform: scale(0.3) rotate(-25deg);
        }
        75% {
          transform: scale(1.4) rotate(20deg);
        }
      }
      
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
    `,

    thinkingText: css` //思考文字样式
      display: inline;
      color: #878787;
      font-weight: 450;
      font-size: 13px;
    `,

    toolSpinIcon: css`
      display: inline-block;
      margin-right: 0.3em;
      animation: tool-spin 1.5s linear infinite;
      @keyframes tool-spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
      }
    `,

    newChatPrompts: css`
      text-align: center;
      box-sizing: border-box !important;
      justify-content: center;
      animation: fadeIn 0.3s ease-in;
      
      @keyframes fadeIn {
        from {
          opacity: 0;
        }
        to {
          opacity: 1;
        }
      }
      
      @keyframes slideInRight {
        from {
          opacity: 0;
          transform: translateX(20px);
        }
        to {
          opacity: 1;
          transform: translateX(0);
        }
      }
      
      .ant-btn {
        border: 1px solid transparent !important;
        background: ${token.primaryGradient};
        background-size: 200% auto !important;
        color: white !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        
        &:hover {
          background: ${token.primaryGradient} !important;
          background-size: 200% auto !important;
          color: white !important;
          border: 1px solid transparent !important;
          transform: translateY(-2px) !important;
          box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
        }
        
        &:active {
          transform: translateY(0) !important;
          box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
        }
      }
      
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
    `,

    sender: css` //发送消息框
      //background-color: ${token.colorBgLayout} !important;
      background-color: ${token.colorFillQuaternary} !important;
      color: ${token.colorText} !important;
      font-family: ${token.fontFamily} !important;
      box-sizing: border-box !important;
      border: 1px solid transparent !important;
      border-radius: ${token.borderRadiusLG} !important;
      flex-shrink: 0;
      outline: none !important;
      background-image:
        linear-gradient(to bottom, ${token.colorBgLayout}, ${token.colorBgLayout}),
        ${token.accentGradient} !important;
      background-size: padding-box, 200% auto !important;
      background-clip: padding-box, border-box !important;
      background-origin: padding-box, border-box !important;

      &:hover,
      &:focus,
      &:focus-visible,
      &:active,
      &:not(:hover):not(:focus) {
        background-image:
          linear-gradient(to bottom, ${token.colorBgLayout}, ${token.colorBgLayout}),
          linear-gradient(90deg, #047ef9 0%, #b683ea 20%, #4c2b50 40%, #b886f0 60%, #66c7ea 80%, #2847f8 100%, #09aafa 120%) !important;
        background-size: padding-box, 200% auto !important;
        animation: gradient-shift 10s linear infinite !important;
        border-radius: ${token.borderRadiusLG} !important;
        flex-shrink: 0;
        outline: none !important;
      }

      .ant-sender-content { //配置发送消息框内容
        flex-direction: column;
        height: auto;
        min-height: 90px;
        max-height: 300px;
        box-sizing: border-box !important;
        padding: 10px 10px 5px 10px;
        textarea {
          font-size: 13px;
        }
        &:hover,
        &:focus,
        &:active {
        }

        .ant-sender-input {
          background-color: inherit !important;
          color: inherit !important;
          font-family: ${token.fontFamily} !important;
          border: none;
          width: 100% !important;
          margin: 0 0 8px 0;
          box-sizing: border-box !important;
          &:hover,
          &:focus,
          &:active {
            color: ${token.colorText} !important;
            font-family: ${token.fontFamily} !important;
          }
        }

        .ant-sender-actions-list { //配置发送消息框底部选项
          align-items: flex-end;
          justify-content: space-between;
          width: 100%;
          box-sizing: border-box !important;
          display: flex;
          flex-direction: row;


          .badge-actions { //发送框左下部相关按钮等
            display: flex;
            align-items: flex-end;
            justify-content: flex-start;
            gap: 10px;

            .icon {
              font-size: 16px;
            }

            .mindInsight { //inspiration exploration button
              display: inline-flex;
              align-items: center;
              justify-content: center;
              gap: 6px;
              cursor: pointer;
              border: 1px solid ${token.colorBorder} !important;
              background: ${token.colorBgContainer} !important;
              font-family: ${token.fontFamily} !important;
              font-size: 13px;
              font-weight: 400;
              padding: 6px 12px;
              border-radius: ${token.borderRadiusLG} !important;
              transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
              box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
              outline: none;
              opacity: 0.7;

              &:hover {
                border-color: #065eeb !important;
                background: linear-gradient(135deg, rgba(6, 94, 235, 0.05) 0%, rgba(169, 182, 248, 0.05) 100%) !important;
                box-shadow: 0 4px 12px rgba(6, 94, 235, 0.15);
                transform: translateY(-1px);
                color: ${token.colorText} !important;
              }
            }


            .mkr-mode-btn {
              color: #fa8c16 !important;
            }



            .mindInsightPrimary {
              display: inline-flex;
              align-items: center;
              justify-content: center;
              gap: 6px;
              cursor: pointer;
              border: 1px solid transparent !important;
              background: ${token.primaryGradient};
              background-size: 200% auto !important;
              color: white !important;
              font-family: ${token.fontFamily} !important;
              font-size: 13px;
              font-weight: 500;
              padding: 6px 12px;
              border-radius: ${token.borderRadiusLG}px !important;
              box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3);
              transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
              
              &:hover {
                background: ${token.primaryGradient} !important;
                background-size: 200% auto !important;
                color: white !important;
                border: 1px solid transparent !important;
                box-shadow: 0 6px 16px rgba(6, 94, 235, 0.4);
                transform: translateY(-1px);
              }
              
              &:active {
                transform: translateY(0);
                box-shadow: 0 2px 8px rgba(6, 94, 235, 0.3);
              }
            }

            .dropDownAgent { //agent select dropdown
              display: inline-flex;
              align-items: center;
              justify-content: center;
              padding: 0;
              margin: 0;
              border: none;
              background: transparent;

              .menu {
                background: ${token.colorBgContainer} !important;  
                border-radius: ${token.borderRadiusLG}px !important;
                .item {
                  color: ${token.colorText} !important;
                  border-radius: ${token.borderRadiusLG}px !important;
                }
              }

              .btn {
                display: inline-flex;
                width: 120px;
                align-items: center;
                justify-content: center;
                gap: 6px;
                border: 1px solid ${token.colorBorder} !important;
                background: ${token.colorBgContainer} !important;
                color: ${token.colorText} !important;
                font-family: ${token.fontFamily} !important;
                font-size: 13px;
                font-weight: 400;
                height: 32px;
                padding: 6px 12px;
                border-radius: ${token.borderRadiusLG}px !important;
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
                cursor: pointer;
                user-select: none;
                -webkit-user-select: none;
                opacity: 0.7;

                &:hover {
                  border-color: #065eeb !important;
                  background: linear-gradient(135deg, rgba(6, 94, 235, 0.05) 0%, rgba(169, 182, 248, 0.05) 100%) !important;
                  box-shadow: 0 4px 12px rgba(6, 94, 235, 0.15);
                  transform: translateY(-1px);
                  color: ${token.colorText} !important;
                }
                
                &:active {
                  transform: translateY(0);
                  box-shadow: 0 2px 4px rgba(6, 94, 235, 0.1);
                }
                
                &:focus {
                  outline: none;
                  border-color: #065eeb !important;
                }
              }
            }
          }

          .ant-space { //发送信息按钮
            display: flex;
            align-items: center;
            text-align: center;
            justify-content: center;

            .ant-space-item {
              display: flex;
              align-items: center;
              justify-content: center;
              
              .ant-sender-actions-btn-loading-icon {
                width: 20px;
                height: 20px;
              }
              
              Button {
                border: 1px solid transparent !important;
                background: ${token.primaryGradient};
                background-size: 200% auto !important;
                color: white !important;
                border-radius: 12px;
                font-size: 16px;
                height: 34px;
                width: 38px;
                padding: 0;
                box-sizing: border-box;
                display: flex;
                align-items: center;
                justify-content: center;
                transition: transform 0.2s ease, box-shadow 0.2s ease !important;
                
                .icon {
                  display: flex;
                  align-items: center;
                  justify-content: center;
                  line-height: 1;
                  height: 100%;
                }
                
                &:hover {
                  background: ${token.primaryGradient} !important;
                  background-size: 200% auto !important;
                  color: white !important;
                  border: 1px solid transparent !important;
                  transform: translateY(-2px) !important;
                  box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
                }
                
                &:active {
                  transform: translateY(0) !important;
                  box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
                }
              }
            }
          }
        }
      }
      
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
    `,

    logo: css`
      font-size: 28px;
      box-sizing: border-box !important;
    `,

    addBtn: css`
      background: #1677ff0f;
      border: 1px solid #1677ff34;
      width: calc(100% - 24px);
      margin: 0 12px 24px 12px;
      box-sizing: border-box !important;
    `,

    mindmap: css`
      margin-right: 20px;
      display: flex;
      gap: 10px;
      flex-direction: column;
      line-height: 20px;
      padding-top: 10px;

      .mindmap-item-level1 {
        display: flex !important;
        flex-direction: row !important;
        justify-content: space-between !important;
        .mindmap-item-text {
          max-width: 210px;
          font-weight: 700 !important;
          font-size: 14px !important;
          font-family: ${token.fontFamily} !important;
        }
      }

      .mindmap-item-level2 {
        display: flex !important;
        flex-direction: row !important;
        justify-content: space-between !important;
        padding-left: 12px;
        margin: 2px 0 2px 0;
        cursor: pointer;
        .mindmap-item-text {
          max-width: 210px;
          font-weight: 400 !important;
          font-size: 13px !important;
          font-family: ${token.fontFamily} !important;
        }
      }
    `,
    loading: css`
        color: ${token.colorTextQuaternary} !important;
        animation: pulse-scale 1.5s ease-in-out infinite;
        
        @keyframes pulse-scale {
          0%, 100% {
            transform: scale(0.3);
          }
          50% {
            transform: scale(0.8);
          }
        }
    `,

    uploadIcon: css`
      font-size: 20px;
      cursor: pointer;
      transition: transform 0.2s, opacity 0.2s;
      opacity: 0.8;
      
      &:hover {
        transform: scale(1.01);
        opacity: 1;
      }
      
      &.disabled {
        cursor: not-allowed;
        
        &:hover {
          transform: scale(1);
        }
      }
    `,

    actionDivider: css`
      height: 24px;
      margin: 0 2px;
    `,

    uploadButton: css`
      border: 1px solid transparent !important;
      background: ${token.primaryGradient};
      background-size: 200% auto !important;
      animation: gradient-shift 10s linear infinite !important;
      color: white !important;
      
      &:hover {
        background: ${token.primaryGradient} !important;
        background-size: 200% auto !important;
        animation: gradient-shift 1s linear infinite !important;
        color: white !important;
        border: 1px solid transparent !important;
      }
      
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
    `,

    answerMeta: css`
      margin-bottom: 12px;
      font-size: 13px;
      color: #8c8c8c;
      display: flex;
      align-items: center;
      gap: 8px;
      user-select: none;
      -webkit-user-select: none;
      -moz-user-select: none;
      -ms-user-select: none;
      
      .sparkle {
        display: inline-block;
        background: linear-gradient(90deg, #065eeb 0%, #10b981 15%, #764ba2 30%, #45074c 45%, #9ab903 60%, #a14ffe 75%, #667eea 90%, #10b981 100%);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
      }
      
      .agent {
        font-weight: 500;
      }
    `,

    llmSelectorBar: css`
      background-color: ${token.colorBgLayout};
      .btn {
        opacity: 0.6;
      }
    `,

    activeSelectionBadge: css`
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 2px 10px;
      border-radius: 12px;
      background: linear-gradient(135deg, rgba(151,108,244,0.15) 0%, rgba(35,150,154,0.15) 100%);
      border: 1px solid rgba(151,108,244,0.4);
      color: #976cf4;
      font-weight: 600;
      font-size: 13px;
      font-family: ${token.fontFamily};
    `,

    selectorBar: css`
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 4px 12px 0 12px;
      flex-shrink: 0;

      .active-selector {
        border: 1px solid ${token.colorPrimary} !important;
        color: ${token.colorPrimary} !important;
        opacity: 1 !important;
      }
    `,

    quickEntryBar: css`
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 12px;
      padding: 16px 12px 4px 12px;
      flex-shrink: 0;
      animation: fadeIn 0.4s ease-in;
    `,

    quickEntryCard: css`
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 8px;
      width: 88px;
      height: 80px;
      border-radius: ${token.borderRadiusLG}px;
      border: none;
      background: transparent;
      cursor: pointer;
      transition: all 0.2s ease;
      user-select: none;

      &:hover {
        background: linear-gradient(135deg, rgba(6,94,235,0.06) 0%, rgba(169,182,248,0.06) 100%);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(6,94,235,0.12);
      }
    `,

    quickEntryIcon: css`
      font-size: 24px;
      opacity: 0.9;
    `,

    quickEntryLabel: css`
      font-size: 12px;
      color: ${token.colorTextSecondary};
      text-align: center;
      line-height: 1.3;
      max-width: 76px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-family: ${token.fontFamily};
    `,

    agentNameHighlight: css`
      background: ${token.accentGradient};
      background-size: 200% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      font-weight: 600;
    `,

    scrollToBottomBtn: css`
      background-color: transparent !important;
      background: transparent !important;
      overflow: visible !important;
      
      &::before {
        content: '';
        position: absolute;
        top: -2px;
        left: -2px;
        right: -2px;
        bottom: -2px;
        border-radius: 50%;
        border: 1px solid transparent;
        border-top-color: #878787;
        border-right-color: #878787;
        animation: rotateBorder 1.5s linear infinite;
      }
      
      &.hovered::before {
        border-top-color: #10b981;
        border-right-color: #10b981;
      }
      
      &.ant-btn-variant-outlined:hover,
      &.ant-btn-text:not(:disabled):hover,
      &.ant-btn-variant-outlined:focus,
      &.ant-btn-text:not(:disabled):focus,
      &.ant-btn-default:hover,
      &.ant-btn-default:focus,
      &:hover,
      &:focus {
        background-color: transparent !important;
        background: transparent !important;
        border-color: transparent !important;
        color: inherit !important;
      }
      
      &::after {
        display: none !important;
      }
      
      @keyframes rotateBorder {
        0% { 
          transform: rotate(0deg);
        }
        100% { 
          transform: rotate(360deg);
        }
      }
    `,
  };
});

export default useStyles;

