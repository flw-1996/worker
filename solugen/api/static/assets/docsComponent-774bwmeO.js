import{y as J,t as ie,r as p,j as l,aY as ae,aZ as S}from"./vendor-PZX2tW2U.js";import{g as se,e as le}from"./index-Bw2v1sdw.js";import{a as ce,b as Y}from"./bai-DMGpYjii.js";const be=J(({token:e,css:i})=>({aiBg:i`
            background-color: ${e.colorBgBase} !important;
            height:100%;
            width:100%;
            box-sizing: border-box;
            padding-top: 0px;
            position: relative;
            overflow: hidden;

            &::before {
                content: '';
                position: fixed;
                inset: -50%;
                background:
                    radial-gradient(ellipse 80% 60% at 10% 20%, rgba(102, 205, 170, 0.2) 0%, transparent 50%),
                    radial-gradient(ellipse 70% 55% at 90% 10%, rgba(32, 178, 170, 0.16) 0%, transparent 50%),
                    radial-gradient(ellipse 75% 60% at 50% 90%, rgba(102, 205, 170, 0.14) 0%, transparent 50%),
                    radial-gradient(ellipse 60% 50% at 80% 60%, rgba(60, 180, 138, 0.1) 0%, transparent 45%);
                pointer-events: none;
                z-index: 0;
                animation: aurora1 12s ease-in-out infinite alternate;
            }

            &::after {
                content: '';
                position: fixed;
                inset: -50%;
                background:
                    radial-gradient(ellipse 65% 55% at 70% 30%, rgba(102, 205, 170, 0.16) 0%, transparent 50%),
                    radial-gradient(ellipse 70% 50% at 20% 70%, rgba(32, 178, 170, 0.12) 0%, transparent 50%),
                    radial-gradient(ellipse 55% 45% at 60% 10%, rgba(102, 205, 170, 0.13) 0%, transparent 45%);
                pointer-events: none;
                z-index: 0;
                animation: aurora2 16s ease-in-out infinite alternate-reverse;
            }

            @keyframes aurora1 {
                0%   { transform: translate(0%, 0%) rotate(0deg) scale(1); }
                33%  { transform: translate(5%, -3%) rotate(3deg) scale(1.05); }
                66%  { transform: translate(-4%, 5%) rotate(-2deg) scale(0.96); }
                100% { transform: translate(3%, 4%) rotate(4deg) scale(1.08); }
            }

            @keyframes aurora2 {
                0%   { transform: translate(0%, 0%) rotate(0deg) scale(1.05); }
                33%  { transform: translate(-6%, 4%) rotate(-4deg) scale(0.95); }
                66%  { transform: translate(5%, -5%) rotate(3deg) scale(1.08); }
                100% { transform: translate(-3%, -4%) rotate(-3deg) scale(0.97); }
            }
        `,loginPanel:i`
            background-color: ${e.colorBgBase} !important;
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 820px;
            height: 470px;
            padding: 32px;
            border-radius: ${e.borderRadius}px;
            color: ${e.colorText} !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            overflow: hidden;
            border: 1px solid ${e.colorBorder};
            box-sizing: border-box;
            margin-top: -23px;

            &::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                width: 100%;
                height: 100%;
                background: linear-gradient(135deg, ${e.colorPrimary}15 0%, ${e.colorSuccess}12 25%, ${e.colorWarning}10 50%, ${e.colorPrimary}18 75%, ${e.colorInfo}12 100%);
                transform: scale(0);
                transform-origin: top left;
                transition: transform 0.2s ease-out;
                z-index: 0;
            }

            &:hover {
                transform: translate(-50%, -50%) scale(1.001);
                box-shadow: 0 3px 6px rgba(144, 141, 141, 0.12);
            }

            &:hover::before {
                transform: scale(1);
                transform-origin: top left;
            }
            `,loginPanelRight:i`
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding-left: 1%;
            padding-right: 1%;
            width: 400px;
            box-sizing: border-box;

            #register {
                width: 90%;
                font-family: ${e.fontFamily} !important;
                box-sizing: border-box;

                .ant-input  {
                    background-color: ${e.colorBgContainer} !important;
                    color: ${e.colorText} !important;
                    font-family: ${e.fontFamily} !important;
                    border-radius: 5px !important;
                    border: 1px solid ${e.colorBorderSecondary} !important;
                }
                .ant-input-affix-wrapper  {
                    background-color: ${e.colorBgContainer} !important;
                    color: ${e.colorText} !important;
                    font-family: ${e.fontFamily} !important;
                    border-radius: 5px !important;
                    border: 1px solid ${e.colorBorderSecondary} !important;
                    height: 32px;
                    padding-top: 0;
                    padding-bottom: 0;
                    box-sizing: border-box;
                    


                    #register_password, #register_confirm {
                        border: transparent !important;
                        height: 28px;
                        padding: 0;
                    }
                }
            }


            #login {
                width:90%;
                font-family: ${e.fontFamily} !important;
                box-sizing: border-box;

                input {
                    background-color: ${e.colorBgContainer} !important;
                    color: ${e.colorText} !important;
                    font-family: ${e.fontFamily} !important;
                    border-radius: 5px !important;
                }
            }
            .warning {
                color: red;
                text-align:center;
            }
            `,loginPanelLeft:i`
            font-size: 18px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            padding-left: 1%;
            padding-right: 1%;
            padding-top: 0%;
            width: 400px;
            font-family: ${e.fontFamily} !important;
            box-sizing: border-box;

            .logo {
                font-size: 40px;
                padding-bottom: 30px;
            }

            .leftHead {
                font-size: 20px;
                padding: 2%;
                box-sizing: border-box;

            }

            .leftContent {
                text-align: center;
                width: 100%;
                font-size: 14px;
                padding: 2%;
                box-sizing: border-box;
            }

            .leftPanelBtm {
                width: 100%;
                font-size: 14px;
                padding: 2%;
                color: ${e.colorText} !important;
                box-sizing: border-box;

                a {
                    border: none;
                    background-color: transparent;
                    color: inherit;
                    text-decoration: none;
                }
            }
        `,checkbox:i`
            color: ${e.colorText} !important;
            font-family: ${e.fontFamily} !important;
        `,elogo:i`
            //background-color: ${e.colorBgContainer} !important;
            font-size: 50px;
            padding-top: 50px;
            margin-left: 50px;
            width: 200px;
            color: ${e.colorText} !important;
        `,loginTitle:i`
            font-size: 24px;
            font-weight: 800;
            padding-bottom: 20px;
            margin-top: 10px;
            font-family: ${e.fontFamily} !important;
            background: linear-gradient(90deg, #66CDAA 0%, #3cb48a 40%, #20b2aa 80%, #66CDAA 100%);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            user-select: none;
        `,header:i`
            background: transparent !important;
            backdrop-filter: none !important;
            -webkit-backdrop-filter: none !important;
            color: ${e.colorText} !important;
            font-size: 18px !important;
            font-weight: ${e.headerNavFontWeight} !important;
            padding: 0 0 !important;
            border: none !important;
            height: 46px !important;
            text-transform: uppercase;
            font-family: ${e.headerNavFontFamily};
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            border-bottom: none !important;
            box-shadow: 0 1px 20px rgba(102, 205, 170, 0.08) !important;
            box-sizing: border-box !important;
            position: relative;
            z-index: 10;
        `,headerCenter:i`
            width: 40%;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            box-sizing: border-box !important;
        `,headerLeft:i`
            height: 100%;
            width: 30%;
            display: flex;
            justify-content: flex-start;
            align-items: center;
            padding-left: 5px;
            box-sizing: border-box !important;
            cursor: pointer;

            div {
                height: 100%;
                display: flex;
                justify-content:space-between;
                align-items: center;
                font-family: Showcard Gothic !important;
                padding-left: 1%;
                box-sizing: border-box !important;
                user-select: none;
                background: ${e.headerLogoGradient};
                background-size: 200% auto;
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                animation: gradient-shift 30s linear infinite;

                i {
                    font-size: 24px;
                    font-weight: 600;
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
        `,headerRight:i`
            height: 100%;
            width: 30%;
            display: flex;
            justify-content: flex-end;
            align-items: center;
            padding-right: 20px;
            box-sizing: border-box !important;
        `,headerRightContainer:i`
            display: flex;
            height:100%;
            align-items: center;
            cursor: pointer;
            gap: 8px;
            box-sizing: border-box !important;
        `,notificationIconStyle:i`
            background: linear-gradient(90deg, #065eeb 0%, #b683ea 20%, #4c2b50 40%, #b886f0 60%, #66c7ea 80%, #2847f8 100%, #065eeb 120%);
            background-size: 200% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: gradient-shift 5s linear infinite;
            cursor: pointer;
            transition: transform 0.3s ease;

            &:hover {
                transform: scale(1.1);
            }
        `,ellipseContainer:i`
            width: 42px;
            height: 80%;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: ${e.colorText} !important;
            font-size: 12px;
            font-weight: bold;
            background-color: ${e.colorBgLayout} !important;
            border: 1px solid ${e.colorBorder} !important;
            box-sizing: border-box !important;
            position: relative;
            overflow: hidden;
            transition: color 0.3s ease;

            &::before {
                content: '';
                position: absolute;
                bottom: 0;
                left: 0;
                width: 100%;
                height: 0;
                background: linear-gradient(90deg, #20B2AA 0%, #20B2AA 100%);
                border-radius: 16px;
                transition: height 0.3s ease;
                z-index: 1;
            }

            &:hover::before {
                height: 100%;
            }

            &:hover {
                color: white !important;
            }

            &:hover i {
                background: none !important;
                -webkit-text-fill-color: white !important;
                color: white !important;
            }

            i {
                position: relative;
                z-index: 2;
            }
        `,userAvatar:i`
            width: 80px;
            height: 80%;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: ${e.colorText} !important;
            font-size: 10px;
            font-weight: ${e.headerNavFontWeight};
            font-family: ${e.headerNavFontFamily};
            background: transparent !important;
            border: none !important;
            box-sizing: border-box !important;
            position: relative;
            overflow: hidden;
            transition: color 0.3s ease, transform 0.3s ease;
            z-index: 0;

            &::before {
                content: '';
                position: absolute;
                bottom: 0;
                left: 0;
                width: 100%;
                height: 0;
                background: linear-gradient(90deg, #20B2AA 0%, #20B2AA 100%);
                border-radius: 16px;
                transition: height 0.3s ease;
                z-index: -1;
            }

            &:hover::before {
                height: 100%;
            }

            &:hover {
                color: white !important;
                transform: scale(1.1);
                -webkit-text-fill-color: white !important;
            }
        `,cliButton:i`
            width: 70px;
            min-width: 50px;
            height: 36px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: ${e.headerNavFontColor} !important;
            font-size: 13px;
            font-weight: 600;
            background: transparent !important;
            border: none !important;
            box-sizing: border-box !important;
            cursor: pointer;
            transition: color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
            position: relative;
            overflow: hidden;

            &::after {
                content: '';
                position: absolute;
                inset: 0;
                border-radius: 12px;
                background: linear-gradient(90deg, #20B2AA 0%, #20B2AA 100%);
                opacity: 0;
                transform: scale(0.6);
                transition: opacity 0.25s ease, transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
                z-index: -1;
            }

            &:hover::after {
                opacity: 1;
                transform: scale(1);
            }

            &:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(102, 205, 170, 0.2);
                color: whitesmoke !important;
                -webkit-text-fill-color: whitesmoke !important;
            }

            &:active {
                transform: translateY(0);
                box-shadow: none;
            }

            &.active {
                color: #20B2AA !important;
                -webkit-text-fill-color: #20B2AA !important;
                position: relative;
                z-index: 2;
            }

            &.active::after {
                opacity: 0.15;
                transform: scale(1);
            }
        `,card:i`
            padding: 30px !important;
            background-color: ${e.colorBgContainer} !important;
            border-radius: 12px !important;
            border: 1px solid ${e.colorBorder} !important;
            text-align: center !important;
            box-sizing: border-box !important;
            display: flex !important;
            flex-direction: column !important;
            justify-content: flex-start !important;
        `,loadingSpinner:i`
            color: ${e.colorText} !important;
        `,pageTransition:i`
            position: relative;
            width: 100%;
            height: 100%;
            overflow: hidden;
        `,contentWrapper:i`
            width: 100%;
            height: 100%;
            transition: all 0.25s cubic-bezier(0.25, 0.46, 0.45, 0.94);
            will-change: transform, opacity, filter;
            backface-visibility: hidden;
            perspective: 1000px;
        `})),de=J(({token:e,css:i})=>({docsContainer:i`
    display: flex;
    height: calc(100vh - 46px);
  `,sidebar:i`
    width: 300px;
    background-color: ${e.colorBgContainer};
    border-right: 1px solid ${e.colorBorder};
    border-top-right-radius: 15px;
    border-bottom-right-radius: 15px;
    padding: 20px;
    overflow-y: auto;
    user-select: none;
    
    h3 {
      margin: 0 0 16px 0;
      color: ${e.colorText};
      font-size: 16px;
      font-weight: 500;
      font-family: ${e.docsNavFontFamily};
      padding-bottom: 8px;
      border-bottom: 1px solid ${e.colorBorder};
    }
  `,navItem:i`
    cursor: pointer;
    border-radius: 4px;
    margin-bottom: 2px;
    transition: all 0.2s;
    
    &:hover {
      background-color: ${e.colorBgTextHover};
    }
  `,directoryItem:i`
    padding: 8px 12px;
    font-size: ${e.docsNavFontSize};
    line-height: 1.3rem;
    font-weight: ${e.docsNavFontWeight};
    font-family: ${e.docsNavFontFamily};
    color: ${e.docsNavFontColor||e.colorText};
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
  `,fileItem:i`
    padding: 6px 12px;
    font-size: calc(${e.docsNavFontSize} - 1px);
    font-weight: ${e.docsNavFontWeight};
    font-family: ${e.docsNavFontFamily};
    color: ${e.docsNavFontColor||e.colorText};
    position: relative;
    
    &:hover {
      background-color: ${e.colorBgTextHover};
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
  `,directoryContainer:i`
    position: relative;
    
    &::before {
      content: '';
      position: absolute;
      left: 4px;
      top: 32px;
      bottom: 0;
      width: 1px;
      background-color: ${e.colorBorder};
      z-index: 1;
    }
    
    &:not(.expanded)::before {
      display: none;
    }
  `,rootFileItem:i`
    padding: 8px 12px;
    font-size: ${e.docsNavFontSize};
    line-height: 1.3rem;
    font-weight: ${e.docsNavFontWeight};
    font-family: ${e.docsNavFontFamily};
    color: ${e.docsNavFontColor||e.colorText};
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
  `,navItemActive:i`
    font-weight: 700 !important;
  `,content:i`
    flex: 1;
    background-color: ${e.colorBgBase};
    padding: 20px;
    overflow-y: auto;
  `,contentHeader:i`
    margin-bottom: 20px;
    padding-bottom: 10px;
    border-bottom: 1px solid ${e.colorBorder};
    
    h2 {
      margin: 0;
      color: ${e.colorText};
      font-size: 24px;
      font-weight: 600;
    }
  `,markdownWrapper:i`
    background-color: ${e.colorBgContainer};
    padding: 24px;
    border-radius: 8px;
    border: 1px solid ${e.colorBorder};
    line-height: 1.6;
    min-height: 400px;
  `,emptyState:i`
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    color: ${e.colorTextSecondary};
    font-size: 16px;
  `,markdownContent:i`
    font-family: ${e.docsContentFontFamily};
    font-size: ${e.docsContentFontSize};
    line-height: 1.6;
    color: ${e.docsContentFontColor||e.colorText};
    
    h1 {
      font-size: 1.8em;
      margin: 1em 0 0.5em 0;
      font-weight: 520;
      border-bottom: 2px solid ${e.colorBorder};
      padding-bottom: 0.3em;
    }
    
    h2 {
      font-size: 1.5em;
      margin: 1.2em 0 0.5em 0;
      font-weight: 500;
      border-bottom: 1px solid ${e.colorBorder};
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
      background-color: ${e.colorFill};
      padding: 2px 6px;
      border-radius: 4px;
      font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace;
      font-size: 0.85em;
      color: ${e.colorError};
    }
    
    pre {
      background-color: ${e.colorFill};
      padding: 16px;
      border-radius: 20px;
      overflow-x: auto;
      margin: 1.5em 0;
      border: 1px solid ${e.colorBorder};
      
      code {
        background: none;
        padding: 0;
        color: ${e.docsCodeColor};
        font-size: 13px;
      }
      
      .token.function,
      .token.class-name { color: ${e.docsFunctionColor}; }
      .token.parameter { color: ${e.docsParameterColor}; }
    }
    
    a {
      color: ${e.colorPrimary};
      text-decoration: none;
      
      &:hover {
        text-decoration: underline;
      }
    }
    
    hr {
      border: none;
      border-top: 1px solid ${e.colorBorder};
      margin: 2em 0;
    }
    
    blockquote {
      border-left: 4px solid ${e.colorPrimary};
      margin: 1.5em 0;
      padding: 0 1em;
      color: ${e.colorTextSecondary};
      background-color: ${e.colorFillSecondary};
      border-radius: 0 4px 4px 0;
    }
    
    table {
      border-collapse: collapse;
      width: 100%;
      margin: 1.5em 0;
    }
    
    th, td {
      border: 1px solid ${e.colorBorder};
      padding: 8px 12px;
      text-align: left;
    }
    
    th {
      background-color: ${e.colorFillSecondary};
      font-weight: 600;
    }
    
    td {
    }
    
    .code-block-wrapper {
      position: relative;
      margin: 1.5em 0;
      border: 1px solid ${e.colorBorder};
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
      color: ${e.colorTextSecondary};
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
  `})),{useToken:pe}=ie,K={breaks:!0,gfm:!0,headerIds:!0,mangle:!1},C={LOADING:"<p>Error loading content</p>",FAILED:"<p>Failed to load content</p>"};function ue({docsCache:e}){const{styles:i}=de(),{token:V}=pe(),B=()=>{const o=window.location.hash,r=o.indexOf("?");if(r===-1)return null;const t=o.substring(r+1);return new URLSearchParams(t).get("page")},[ge,I]=p.useState(B());p.useEffect(()=>{const o=()=>I(B());return window.addEventListener("hashchange",o),()=>window.removeEventListener("hashchange",o)},[]);const M=o=>o.replace(/<pre><code[^>]*>([\s\S]*?)<\/code><\/pre>/g,(r,t)=>{const n=t.replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&").replace(/&quot;/g,'"').replace(/&#039;/g,"'").replace(/&#39;/g,"'");if(!n.includes("#MOSHELL_CODE_START"))return r;const a=n.split(`
`);let c=!1;return`<pre><code>${a.map(s=>{if(s.trim()==="#MOSHELL_CODE_START")return c=!0,`<span style="color: #6c757d; font-style: italic;">${s}</span>`;if(s.trim()==="#MOSHELL_CODE_STOP")return c=!1,`<span style="color: #6c757d; font-style: italic;">${s}</span>`;if(!c)return s;const d=s.trim();return d.startsWith("$")?`<span style="color: #039eb6;">${s}</span>`:d.startsWith("#")?`<span style="color: #6c757d; font-style: italic;">${s}</span>`:d.startsWith("print")?s.replace(/^(\s*)(print)\b/,'$1<span style="color: #c7b49f;">$2</span>').replace(/\$(\w+)/g,'<span style="color: #039eb6;">$&</span>'):d.startsWith("func ")?s.replace(/^(\s*)(func)(\s+)/,'$1<span style="color: #b83682;">$2</span>$3').replace(/\$(\w+)/g,'<span style="color: #039eb6;">$&</span>'):d.startsWith("for")||d==="done"?s.replace(/^(\s*)(for|done)\b/,'$1<span style="color: #b40af8;">$2</span>').replace(/\$(\w+)/g,'<span style="color: #039eb6;">$&</span>'):/^\s*(if|else|fi)\b/.test(s)?s.replace(/^(\s*)(if|else|fi)\b/,'$1<span style="color: #ff7f00;">$2</span>').replace(/\$(\w+)/g,'<span style="color: #039eb6;">$&</span>'):s.replace(/\b(endfunc)\b/g,'<span style="color: #b83682;">$1</span>').replace(/\$(\w+)/g,'<span style="color: #039eb6;">$&</span>')}).join(`
`)}</code></pre>`}),D=o=>{let r=o;for(let n=0;n<2;n++){const a=r.replace(/&amp;/g,"&").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,'"').replace(/&#039;/g,"'").replace(/&#39;/g,"'");if(a===r)break;r=a}return r.replace(/<pre><code([^>]*)>([\s\S]*?)<\/code><\/pre>/g,(n,a,c)=>{const g=c.split(`
`)[0].trim(),s=g.startsWith("curl")||g.startsWith("kiro-cli"),d=/^[ \t]*\/\S+/m.test(c);if(!s&&!d)return n;const f=V.docsArgColor||"#ffb347";let x=c;return s&&(x=x.replace(/^([ \t]*)(curl|kiro-cli)(.*)/m,(y,$,k,N)=>{const ne=N.replace(/(-fsSLk\S*)/g,'<span style="color:#80F4FF">$1</span>').replace(/(--\S+)/g,`<span style="color:${f}">$1</span>`).replace(/\b(bash)\s*$/g,'<span style="color:#808AFF">$1</span>');return`${$}<span style="color:#808AFF">${k}</span>${ne}`})),x=x.replace(/^([ \t]*)(\/\S+)(.*)/mg,(y,$,k,N)=>`${$}<span style="color:${f}">${k}</span>${N}`),`<pre><code${a}>${x}</code></pre>`})},_=o=>{const r=()=>"code-"+Math.random().toString(36).substr(2,9),t=a=>`
      <div class="code-block-wrapper">
        <button class="copy-button" onclick="copyCode('${a}')" title="Copy code">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
            <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
            <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v1"></path>
          </svg>
        </button>
        <pre><code`;let n=o;return n=n.replace(/<pre><code([^>]*)>/g,(a,c)=>{if(c.includes("language-moshell"))return a;const g=r();return t(g)+`${c} id="${g}">`}),n=n.replace(/<\/code><\/pre>(?!<\/div>)/g,"</code></pre></div>"),n},R=["#5B8FF9","#5AD8A6","#F6BD16","#E86452","#6DC8EC","#945FB9"],j=p.useRef([]),O=o=>o.replace(/<pre><code[^>]*class="[^"]*language-echarts[^"]*"[^>]*>([\s\S]*?)<\/code><\/pre>/g,(r,t)=>`<div class="echarts-container" data-echarts='${t.replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&").replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/'/g,"&#39;")}' style="width:70%;height:350px;margin:16px 0;"></div>`),Z=()=>{j.current.forEach(({chart:n,ro:a})=>{a.disconnect(),n.dispose()}),j.current=[];const o=w.current;if(!o)return;const r=o.querySelectorAll(".echarts-container"),t=(se(le)||"dark")==="dark";r.forEach(n=>{try{const a=JSON.parse(n.getAttribute("data-echarts").replace(/&#39;/g,"'")),c=ae(n,t?"dark":void 0),g=(a.series||[]).map((d,f)=>({name:d.name,type:"bar",data:d.values,itemStyle:{color:R[f%R.length]},barMaxWidth:40,label:{show:!0,position:"top",fontSize:12}}));c.setOption({title:{text:a.title,left:"center",textStyle:{fontSize:14}},tooltip:{trigger:"axis"},legend:g.length>1?{bottom:0}:void 0,grid:{left:"3%",right:"4%",bottom:g.length>1?"15%":"3%",containLabel:!0},xAxis:{type:"category",data:a.categories,axisLabel:{interval:0,fontSize:11}},yAxis:{type:"value",max:a.yMax||void 0},series:g});const s=new ResizeObserver(()=>c.resize());s.observe(n),j.current.push({chart:c,ro:s})}catch(a){console.error("ECharts render error:",a)}})},Q=o=>{var n;const r=document.getElementById(o);if(!r)return;const t=(n=r.closest(".code-block-wrapper"))==null?void 0:n.querySelector(".copy-button");navigator.clipboard.writeText(r.textContent).then(()=>{if(!t)return;const a=t.innerHTML;t.innerHTML='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#3fb950" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>',setTimeout(()=>{t.innerHTML=a},1500)}).catch(()=>{})};p.useEffect(()=>(window.copyCode=Q,()=>delete window.copyCode),[]);const[m,X]=p.useState([]),[A,W]=p.useState(!1),[H,E]=p.useState(new Set),w=p.useRef(null),L=(()=>{if(!(e!=null&&e.size))return{selectedFile:null,htmlContent:"",contentCache:new Map};const o=Array.from(e.keys()).find(n=>n.includes("Introduction"));if(!o)return{selectedFile:null,htmlContent:"",contentCache:new Map};const r=e.get(o);S.setOptions(K);let t=S(r);return t=O(t),t=M(t),t=D(t),t=_(t),{selectedFile:o,htmlContent:t,contentCache:new Map([[o,t]])}})(),[b,T]=p.useState(L.selectedFile),[v,h]=p.useState(L.htmlContent),[u,ee]=p.useState(L.contentCache);p.useEffect(()=>{var o;v&&((o=window.Prism)==null||o.highlightAll(),Z())},[v]);const q=o=>{E(r=>{const t=new Set(r);return t.has(o)?t.delete(o):t.add(o),t})},te=o=>{const r=[],t={};return o.forEach(n=>{if(!n.directory)r.push(n);else if(!n.parent_directory)t[n.directory]=t[n.directory]||{files:[],subDirs:{}},t[n.directory].files.push(n);else{t[n.parent_directory]=t[n.parent_directory]||{files:[],subDirs:{}};const a=t[n.parent_directory].subDirs;a[n.directory]=a[n.directory]||[],a[n.directory].push(n)}}),{organized:t,rootFiles:r}},oe=async()=>{if(!(A||m.length>0)){W(!0);try{const o=await ce();o.code===200&&X(o.data)}catch(o){console.error("Failed to load markdown files:",o),W(!1)}}},F=(o,r)=>{S.setOptions(K);let t=S(r);t=O(t),t=M(t),t=D(t),t=_(t),ee(n=>new Map(n).set(o,t)),h(t),T(o)},G=o=>{const r=m.find(t=>t.path===o);r!=null&&r.directory&&(r.parent_directory?E(t=>{const n=new Set(t);return n.add(r.parent_directory),n.add(`${r.parent_directory}/${r.directory}`),n}):E(t=>new Set(t).add(r.directory)))},re=o=>{const r=o.split("/").pop().replace(/\.(md|markdown)$/,""),t=`#/app/docs?page=${encodeURIComponent(r)}`;window.history.replaceState(null,"",t),I(r)},z=async o=>{var r;if(G(o),re(o),(r=w.current)==null||r.scrollTo({top:0}),u.has(o)){h(u.get(o)),T(o);return}if(e!=null&&e.has(o)){const t=e.get(o);F(o,t);return}try{const t=await Y({file:o});if(t.code===200){let n=t.data.replace(/^---[\s\S]*?---\n?/,"").replace(/\\n/g,`
`);F(o,n)}else h(C.LOADING)}catch(t){console.error("Failed to load file content:",t),h(C.FAILED)}};p.useEffect(()=>{!A&&m.length===0&&oe()},[A,m.length]);const P=o=>{const r=decodeURIComponent(o);return m.find(t=>{const n=t.name||t.path.split("/").pop().replace(/\.(md|markdown)$/,"");if(n===r)return!0;const a=n.replace(/^\d+_/,""),c=r.replace(/^\d+_/,"");return a===c})},U=async o=>{if(G(o),u.has(o)){h(u.get(o)),T(o);return}if(e!=null&&e.has(o)){const r=e.get(o);F(o,r);return}try{const r=await Y({file:o});if(r.code===200){let t=r.data.replace(/^---[\s\S]*?---\n?/,"").replace(/\\n/g,`
`);F(o,t)}else h(C.LOADING)}catch(r){console.error("Failed to load file content:",r),h(C.FAILED)}};return p.useEffect(()=>{if(m.length===0||b)return;const o=B();if(o){const t=P(o);if(t){U(t.path);return}}const r=m.find(t=>t.name==="Get started");r&&U(r.path)},[m,b]),p.useEffect(()=>{const o=w.current;if(!o)return;const r=t=>{const n=t.target.closest("a[href]");if(!n)return;const a=n.getAttribute("href").match(/[#/]*app\/docs\?page=([^&"]+)/);if(!a)return;t.preventDefault();const c=P(decodeURIComponent(a[1]));c&&z(c.path)};return o.addEventListener("click",r),()=>o.removeEventListener("click",r)},[m,u]),l.jsxs("div",{className:i.docsContainer,children:[l.jsxs("div",{className:i.sidebar,children:[l.jsx("h3",{children:"Documentation"}),(()=>{const{organized:o,rootFiles:r}=te(m),t=a=>b===a,n=(a,c="")=>`${i.navItem} ${c} ${t(a)?`${i.navItemActive} active`:""}`;return l.jsxs("div",{children:[r.map((a,c)=>l.jsx("div",{onClick:()=>z(a.path),className:n(a.path,i.rootFileItem),children:a.name},`root-${c}`)),Object.entries(o).map(([a,c])=>{const g=H.has(a);return l.jsxs("div",{className:`${i.directoryContainer} ${g?"expanded":""}`,children:[l.jsxs("div",{className:`${i.navItem} ${i.directoryItem}`,onClick:()=>q(a),children:[l.jsx("span",{children:a}),l.jsx("span",{className:`expand-icon ${g?"expanded":""}`,children:l.jsx("svg",{width:"12",height:"12",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:"2",strokeLinecap:"round",strokeLinejoin:"round",children:l.jsx("polyline",{points:"9,18 15,12 9,6"})})})]}),g&&l.jsxs(l.Fragment,{children:[c.files.map((s,d)=>l.jsx("div",{onClick:()=>z(s.path),className:n(s.path,i.fileItem),style:{marginLeft:"20px"},children:s.name},`${a}-${d}`)),Object.entries(c.subDirs).map(([s,d])=>{const f=`${a}/${s}`,x=H.has(f);return l.jsxs("div",{className:`${i.directoryContainer} ${x?"expanded":""}`,style:{marginLeft:"20px"},children:[l.jsxs("div",{className:`${i.navItem} ${i.directoryItem}`,onClick:()=>q(f),children:[l.jsx("span",{children:s}),l.jsx("span",{className:`expand-icon ${x?"expanded":""}`,children:l.jsx("svg",{width:"12",height:"12",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:"2",strokeLinecap:"round",strokeLinejoin:"round",children:l.jsx("polyline",{points:"9,18 15,12 9,6"})})})]}),x&&d.map((y,$)=>l.jsx("div",{onClick:()=>z(y.path),className:n(y.path,i.fileItem),style:{marginLeft:"20px"},children:y.name},`${f}-${$}`))]},f)})]})]},a)})]})})()]}),l.jsx("div",{ref:w,className:i.content,children:b&&v?l.jsxs("div",{children:[l.jsx("div",{className:i.contentHeader,children:l.jsx("h2",{children:b.split("/").pop().replace(/\.(md|markdown)$/,"").replace(/^\d+_/,"")})}),l.jsx("div",{className:`${i.markdownWrapper} ${i.markdownContent}`,dangerouslySetInnerHTML:{__html:v}})]}):l.jsx("div",{className:i.emptyState,children:"Select a document to view"})})]})}export{ue as D,de as a,be as u};
