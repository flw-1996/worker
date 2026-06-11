import{a as Nn,Q as Lt,y as ot,u as Ze,h as Bn,r as a,t as Dt,j as e,z as ja,o as Kn,U as Ct,V as co,W as Io,X as at,Y as tt,Z as Ln,a0 as po,a1 as Ce,J as Be,a2 as Jn,e as R,a3 as Ro,a4 as ea,a5 as Sa,a6 as mo,a7 as zn,a8 as Do,N as Dn,R as Mn,a9 as Mo,aa as Eo,l as $t,ab as Po,ac as Qn,ad as Ho,ae as ba,af as sa,ag as Fo,ah as qo,ai as Oo,aj as Wo,ak as gn,al as ve,am as Ot,A as it,an as Vo,ao as ya,ap as Uo,aq as cn,ar as Go,as as Yo,at as Ut,H as En,au as la,av as Ca,aw as ta,ax as na,ay as ka,az as uo,aA as hn,aB as Xo,aC as ho,aD as xo,S as Ie,aE as La,aF as Ko,aG as aa,F as fn,aH as Jo,aI as An,aJ as go,aK as Qo,aL as Na,aM as fo,aN as Zo,aO as er,aP as tr,aQ as nr,aR as va,B as bo,aS as ar,aT as or,aU as rr,aV as ir,aW as sr,M as lr,O as Gn,aX as ca}from"./vendor-PZX2tW2U.js";import{T as $n,g as xn,L as Yn,s as Tn,h as da,u as Gt,e as yo,f as cr,j as $a,k as dr,m as pr,n as mr,o as ur,p as hr,q as Rt,t as xr}from"./index-Bw2v1sdw.js";import{a as qt,e as Ia,k as Ra,g as an,b as Da,s as Ma,c as vo,d as gr,h as fr,f as br,r as yr,i as pa,j as vr,l as wo,T as wr}from"./index-BW8KdcF6.js";import{c as Cn,p as jr,s as ma,d as wn,u as Ea,e as Pa,f as Sr,h as Cr,i as ua,j as kr,k as Ha,l as Nr,r as $r,m as Tr,n as _r,o as zr,q as Ar,t as Br,v as Lr,w as Ir,x as jo,y as Rr,z as Dr,A as Mr,B as Er,C as Pr,D as Hr,E as Fr}from"./bai-DMGpYjii.js";const Mt=()=>{let t=Nn.get("userInfo");t&&t!=="undefined"?t=JSON.parse(t):t=null;const n=Lt(y=>y.user.permissions),p=Lt(y=>y.user.permTypes),o=Lt(y=>y.user.userInfo.id||(t==null?void 0:t.id)),r=Lt(y=>y.user.userInfo.username||(t==null?void 0:t.user_name)),i=Lt(y=>y.user.userInfo.eid||(t==null?void 0:t.eid)),d=Lt(y=>y.public.isFullscreen),s=Lt(y=>y.menu.openMenus),x=Lt(y=>y.public.theme),g=Lt(y=>y.menu.menuList),w=Lt(y=>y.public.language),k=Lt(y=>y.user.userInfo.solu_group||(t==null?void 0:t.solu_group)),_=Lt(y=>y.user.userInfo.solu_group||(t==null?void 0:t.solu_group));return{isFullscreen:d,permissions:n,userId:o,username:r,eid:i,openMenus:s,theme:x,menuList:g,language:w,permTypes:p,roles:k,group:_}},qr=ot(({token:t,css:n})=>({component:n`
            height: 100%;
            width: 100%;
            box-sizing: border-box !important;
        `,overallLayout:n`
            @keyframes pageSlideIn {
                from { opacity: 0; transform: translateX(20px); }
                to { opacity: 1; transform: translateX(0); }
            }
            @keyframes pageSlideOnly {
                from { transform: translateX(20px); }
                to { transform: translateX(0); }
            }
            height: 100%;
            width:100vw;
            box-sizing: border-box !important;
        `,antLayout:n`
            height: 100%;
            width:100vw;
            box-sizing: border-box !important;
        `,header:n`
            background: ${t.colorBgLayout} !important;
            color: ${t.colorText} !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            padding: 0 16px 0 12px !important;
            border: none !important;
            height: 48px !important;
            font-family: ${t.fontFamily} !important;
            display: flex !important;
            justify-content: space-between !important;
            align-items: center !important;
            border-bottom: 1px solid ${t.colorBorder} !important;
            box-sizing: border-box !important;
            flex-shrink: 0 !important;
        `,headerLeft:n`
            height: 100%;
            display: flex;
            align-items: center;
            gap: 0px;
            cursor: pointer;
            user-select: none;
            box-sizing: border-box !important;

            div {
                height: 100%;
                display: flex;
                align-items: center;
                font-family: Showcard Gothic !important;
                padding-left: 4px;
                box-sizing: border-box !important;
                color: ${t.headerLogoGradient};
                font-size: 15px;
                letter-spacing: 0.03em;

                i {
                    font-size: 20px;
                }
            }
        `,headerRight:n`
            height: 100%;
            display: flex;
            justify-content: flex-end;
            align-items: center;
            gap: 4px;
            box-sizing: border-box !important;
        `,leftPanel:n`
            background-color: ${t.colorBgLayout} !important;
            width: 100% !important;
            height: 100%;
            box-sizing: border-box !important;
            position: relative !important;
            display:flex !important;
            flex-direction: row !important;
            border: 1px solid ${t.colorBorder} !important;
            border-top: none !important;

            .ant-layout-sider-children {
                width: 100% !important;
                height: 100% !important;
                box-sizing: border-box !important;

                div {
                    box-sizing: border-box !important;
                }
            }

            .ant-layout-sider-trigger {
                flex: 1 !important;
                box-sizing: border-box !important;
                background-color: ${t.leftNavBgColor} !important;
                color: ${t.colorText} !important;
                border: 1px solid ${t.colorBorder} !important;
                border-top: none !important;
                border-bottom: none !important;
                left: 0px !important;
            }
        `,settingPanel:n`
            width: 100% !important;
            padding: 10px !important;
            box-sizing: border-box !important;
            position: relative !important;
            height:100% !important;

             :hover {
                transition: all 0.3s ease;
            }
        `,content:n`
            flex: 1 !important;
            box-sizing: border-box !important;
            display: flex !important;
            background-color: ${t.colorBgLayout} !important;
            height: 100%;

            .rightContent {
                background-color: ${t.colorBgLayout} !important;
                flex: 1 !important;
                box-sizing: border-box !important ;
                position: relative !important;
                display: flex !important;
                flex-direction: row !important;
                justify-content: flex-start;
                width: 100% !important;
                height: 100% !important;
                min-width: 0 !important;
            }
        `,panelTransition:n`
            &-enter {
                transform: translateX(100%);
                opacity: 0;
                transition: none;
            }
            &-enter-active {
                transform: translateX(0);
                opacity: 1;
                transition:
                    transform 500ms ease-in 1000ms,
                    opacity 500ms ease-in 1000ms;
            }

            &-enter-done {
                transform: translateX(0);
                opacity: 1;
            }

            &-exit {
                transform: translateX(0);
                opacity: 1;
            }

            &-exit-active {
                transform: translateX(100%);
                opacity: 0;
                transition:
                    transform 500ms ease-out,
                    opacity 500ms ease-out;
            }

            &-exit-done {
                transform: translateX(100%);
                opacity: 0;
            }
        `,rightPanel:n`
            position: fixed !important;
            top: 0 !important;
            right: 0 !important;
            bottom: 0 !important;
            width: 300px !important;
            background-color: ${t.colorBgLayout} !important;
            box-shadow: -2px 0 8px rgba(0, 0, 0, 0.15) !important;
            z-index: 1000 !important;
            overflow-y: auto !important;
            box-sizing: border-box !important;
        `,rightPanelTransition:n`
            &-enter {
                transform: translateX(100%);
                opacity: 0;
            }
            &-enter-active {
                transform: translateX(0);
                opacity: 1;
                transition: transform 300ms ease-out;
            }
            &-enter-done {
                transform: translateX(0);
            }
            &-exit {
                transform: translateX(0);
            }
            &-exit-active {
                transform: translateX(100%);
                transition: transform 300ms ease-in;
            }
            &-exit-done {
                transform: translateX(100%);
            }
        `,headerIconBtn:n`
            width: 34px;
            height: 34px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            border: none;
            background: ${t.colorFillQuaternary};
            color: ${t.colorTextSecondary};
            transition: all 0.25s ease;
            position: relative;
            flex-shrink: 0;

            i {
                font-size: 16px;
                transition: transform 0.25s ease, color 0.25s ease;
            }

            &:hover {
                background: ${t.colorFillSecondary};
                color: ${t.colorText};
                transform: scale(1.08);
                box-shadow: 0 2px 8px rgba(0,0,0,0.12);

                i {
                    transform: scale(1.1);
                }
            }
        `,notifBadge:n`
            position: absolute;
            top: 4px;
            right: 4px;
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #ff4d4f;
            border: 1.5px solid ${t.colorBgLayout};
        `,userAvatar:n`
            width: 34px;
            height: 34px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            font-weight: 700;
            color: #fff;
            cursor: pointer;
            flex-shrink: 0;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            letter-spacing: 0.03em;

            &:hover {
                transform: scale(1.08);
                box-shadow: 0 4px 12px rgba(0,0,0,0.2);
            }
        `,headerRightContainer:n`
            display: flex;
            height: 100%;
            align-items: center;
            cursor: pointer;
            gap: 4px;
            box-sizing: border-box !important;
        `}));function Or(){return[()=>Nn.get($n)||"",o=>{Nn.set($n,o,{expires:new Date(Date.now()+288e5)})},()=>{Nn.remove($n)}]}const In=ot(({token:t,css:n})=>({notificationIconStyle:n`
            font-size: 24px !important;
            transform: scale(0.7) !important;
            animation: colorGradient 3s linear infinite !important;
            transition: transform 0.3s ease !important;
            cursor: pointer !important;
            
            &:hover {
                transform: scale(0.84) !important;
            }
            
            @keyframes colorGradient {
                0% {
                    color: #065eeb;
                }
                25% {
                    color: #6c9ff7;
                }
                50% {
                    color: #56dcfe;
                }
                75% {
                    color: #a9b6f8;
                }
                100% {
                    color: #065eeb;
                }
            }
        `,sysPanelContainer:n`
            padding: 16px;
            width: 280px;
            display: flex;
            flex-direction: column;
            gap: 12px;
            height: 100%;
            box-sizing: border-box;
            //background: ${t.colorBgLayout} !important;
            border-radius: 8px;

            > div:first-child {
                flex: 1;
                overflow-y: auto;
            }
        `,sysPanel:n`
            box-sizing: border-box;
            display: flex;
            flex-direction: column;
            position: relative;
            bottom: 0;
            overflow-y: auto;
            height: 100%;
            
            @keyframes gradient-shift {
                0% {
                    background-position: 0% center;
                }
                100% {
                    background-position: 200% center;
                }
            }
            `,sysPanelSetting:n`
                flex: 1; 
                display: flex;
                flex-direction: column;
                overflow: hidden;
                box-sizing: border-box;

                .sysPanelTop {
                    font-size: 18px;
                    color: ${t.colorText} !important;
                    display: flex;
                    align-items: center;
                    padding: 1px;
                    height: 25px;
                    box-sizing: border-box;

                    .sysPanelTitle {
                        color: ${t.colorText} !important;
                        width: 97%;
                    }

                    .syspanelClose {
                        color: ${t.colorText} !important;
                        font-family: "Ericsson Icons"!important;
                        font-style: normal;
                        cursor: pointer;
                        opacity: .9;
                        //float: left;
                    }
                }
            `,sysPanelContent:n`
                display: flex;
                flex-direction: column;
                width: 100%;
                flex: 1; 
                overflow-y: auto;
                box-sizing: border-box;

                .profile {
                    width: 100%;
                    height: 50px;
                    display: flex;
                    flex-direction: row;
                    justify-content: space-between;
                    padding: 0 85px;
                    align-items: center;
                    color: ${t.colorText} !important;

                    .icon {
                    font-size: 50px;
                    }

                    .username {
                    font-size: 16px;
                    }
                }

                .content {
                    width: 100%;
                    display: flex;
                    flex-direction: column;
                    justify-content: center;
                    color: ${t.colorText} !important;

                    .setting {
                    font-size: 20px;
                    font-weight: 600;
                    height: 50px;
                    width: 100%;
                    align-items: center;
                    display: flex;
                    justify-content: center;
                    margin-top: 20px;
                    background: linear-gradient(90deg, #667eea 0%, #764ba2 25%, #667eea 50%, #764ba2 75%, #667eea 100%);
                    background-size: 200% auto;
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                    animation: gradient-shift 3s linear infinite;
                    }
                    
                    @keyframes gradient-shift {
                        0% {
                            background-position: 0% center;
                        }
                        100% {
                            background-position: 200% center;
                        }
                    }

                    .sysItem {
                        font-size: 16px;
                        height: 50px;
                        width: 100%;
                        align-items: center;
                        display: flex;
                        padding: 0 20px;
                        box-sizing: border-box;
                        justify-content: space-between;
                        border-radius: 8px;
                        margin-bottom: 10px;

                    .setting-tools {
                        width: 100%;
                        display: flex;
                        flex-direction: row;
                        justify-content: space-between;
                        align-items: center;
                        box-sizing: border-box;
                        padding: 15px; /* 减小 padding */
                        //gap: 2%;

                        .left {
                        width: 40%;
                        }

                        .right {
                        border: none;
                        color: ${t.colorText} !important;
                        width: 50%;

                        label span:after {
                            color: transparent;
                        }

                        .select .btn {
                            background-color: ${t.colorBgLayout} !important;
                            border: 1px solid ${t.colorBorder} !important;
                            color: ${t.colorText} !important;
                        }
                        }
                    }
                    }
                }

                .bottom {
                    width: 100%;
                    height: 40px;
                    color: ${t.colorText} !important;
                    padding: 0 10px;
                    //padding-bottom: 10px;
                    box-sizing: border-box;
                    margin-top: auto;
                    background-color: inherit;
                    //display: flex-end;

                    .btn {
                        background-color: ${t.colorPrimaryBg} !important;
                        border: 1px solid ${t.colorBorder} !important;
                        color: ${t.colorText} !important;
                        justify-content: center;
                        align-items: center;
                        width: 100%;
                    }
                    .btn:hover {
                        background-color: ${t.colorPrimaryBgHover} !important;
                        color: ${t.colorText} !important;
                    }
                }
            `,elogo:n`
            font-size: 50px;
            padding-top: 50px;
            margin-left: 50px;
            width: 200px;
            color: ${t.colorText} !important;
            `,sysLanguage:n`
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            gap: 8px;
            font-family: ${t.fontFamily} !important;

            .language-label {
                font-size: 14px;
                font-weight: 400;
                color: ${t.colorText} !important;
            }

            .language-switch {
                display: flex;
                gap: 8px;
            }
        `,sysTheme:n`
            display: flex;
            flex-direction: column;
            align-items: flex-start;
            gap: 8px;
            font-family: ${t.fontFamily} !important;

            .theme-label {
                font-size: 14px;
                font-weight: 400;
                color: ${t.colorText} !important;
            }

            .theme-row {
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
            }
        `,themeBox:n`
            width: 24px;
            height: 24px;
            border-radius: 4px;
            cursor: pointer;
            border: 1px solid ${t.colorBorder};
            transition: all 0.3s ease;

            &:hover {
                transform: scale(1.05);
            }
        `,themeBoxActive:n`
            border: 2px solid ${t.colorPrimary} !important;
            box-shadow: 0 0 8px ${t.colorPrimary};
        `,languageBox:n`
            width: 32px;
            height: 24px;
            border-radius: 4px;
            cursor: pointer;
            border: 1px solid ${t.colorBorder};
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 12px;
            font-weight: 500;
            color: ${t.colorText};
            background: ${t.colorBgContainer};

            &:hover {
                transform: scale(1.05);
                border-color: ${t.colorPrimary};
            }
        `,languageBoxActive:n`
            border: 2px solid ${t.colorPrimary} !important;
            box-shadow: 0 0 8px ${t.colorPrimary};
            color: ${t.colorPrimary} !important;
        `,userInfo:n`
            display: flex;
            align-items: center;
            gap: 8px;
            padding-bottom: 8px;
            font-family: ${t.fontFamily} !important;

            .user-avatar {
                width: 32px;
                height: 32px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                color: #fff;
                font-size: 12px;
                font-weight: 300;
                flex-shrink: 0;

                i {
                    transition: transform 0.3s ease !important;
                    transform: scale(1.2) !important;
                }

                &:hover i {
                    transform: scale(1.3) !important;
                }
            }

            .user-name {
                font-size: 14px;
                font-weight: 400;
                color: ${t.colorText} !important;
            }

            .notification {
                font-size: 14px;
                font-weight: 400;
                color: ${t.colorText} !important;
            }
        `,notificationIcon:n`
            width: 26px !important;
            height: 26px !important;
            font-size: 26px !important;
            cursor: pointer !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            line-height: 1 !important;
        `,logoutBtn:n`
            @keyframes gradientShift {
                0% {
                    background-position: 0% center;
                }
                100% {
                    background-position: 200% center;
                }
            }
            font-family: ${t.fontFamily} !important;
            height: 32px !important;
            font-size: 14px !important;
            font-weight: 400 !important;
            border-radius: 6px !important;
            border: 1px solid transparent !important;
            background: ${t.primaryGradient} !important;
            background-size: 200% auto !important;
            animation: gradientShift 10s linear infinite !important;
            color: white !important;
            transition: all 0.3s ease !important;
            flex-shrink: 0;

            i {
                font-size: 16px !important;
            }

            &:hover {
                animation: gradientShift 1s linear infinite !important;
                box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
                transform: scale(1.02) !important;
            }
        `})),{useToken:Wr}=Dt;function Vr(){const{t,i18n:n}=Ze(),p=Bn(),{language:o}=Mt(),[r,i]=a.useState("en-US"),d=Wr(),{styles:s,cx:x}=In(d);a.useEffect(()=>{const k=xn(Yn);k?(o!==k&&(n.changeLanguage(k),p(da(k))),i(k)):(Tn(Yn,o),n.changeLanguage(o),p(da(o)),i(o))},[]);const g=[{value:"zh-TW",label:"中文繁體"},{value:"zh-CN",label:"中文简体"},{value:"en-US",label:"English"}],w=k=>{n.changeLanguage(k),p(da(k)),Tn(Yn,k),i(k)};return e.jsxs("div",{className:s.sysLanguage,children:[e.jsx("div",{className:"language-label",children:t("switchLang")}),e.jsx("div",{className:"language-switch",children:g.map(k=>e.jsx("div",{className:x(s.languageBox,{[s.languageBoxActive]:r===k.value}),onClick:()=>w(k.value),title:k.label,children:k.value==="zh-CN"?"简":k.value==="zh-TW"?"繁":"EN"},k.value))})]})}const{useToken:Ur}=Dt,Fa="DARK_VARIANT_KEY";function Gr(){const{t}=Ze(),n=Bn(),{updateTheme:p,usedTheme:o}=Gt(),r=Ur(),{styles:i,cx:d}=In(r),s=(x,g=0)=>{Tn(yo,x),n(cr(x)),document.documentElement.setAttribute("data-theme",x),x==="light"?(Tn(Fa,g.toString()),p([0,g])):x==="dark"&&(Tn(Fa,g.toString()),p([1,g]))};return e.jsxs("div",{className:i.sysTheme,children:[e.jsx("div",{className:"theme-label",children:t("switchTheme")}),e.jsxs("div",{className:"theme-row",children:[e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===0&&o[1]===0}),onClick:()=>s("light",0),style:{backgroundColor:"#f5f0e8"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===0&&o[1]===3}),onClick:()=>s("light",3),style:{backgroundColor:"#f0f2f5"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===0&&o[1]===2}),onClick:()=>s("light",2),style:{backgroundColor:"#ffffff",border:"1px solid #e0e0e0"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===0&&o[1]===1}),onClick:()=>s("light",1),style:{backgroundColor:"#FDF6E3"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===0&&o[1]===6}),onClick:()=>s("light",6),style:{backgroundColor:"#f4f4f6"}})]}),e.jsxs("div",{className:"theme-row",children:[e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===1&&o[1]===0}),onClick:()=>s("dark",0),style:{backgroundColor:"#1a1428"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===1&&o[1]===2}),onClick:()=>s("dark",2),style:{backgroundColor:"#1a1918"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===1&&o[1]===3}),onClick:()=>s("dark",3),style:{backgroundColor:"#1a2828"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===1&&o[1]===4}),onClick:()=>s("dark",4),style:{backgroundColor:"#313338"}}),e.jsx("div",{className:d(i.themeBox,{[i.themeBoxActive]:o[0]===1&&o[1]===1}),onClick:()=>s("dark",1),style:{backgroundColor:"#3a3a3c"}})]})]})}const{useToken:Yr}=Dt,So="solugen_inspiration_enabled",Xr=()=>localStorage.getItem(So)!=="false";function Kr(){const[t,n]=a.useState(Xr),p=o=>{n(o),localStorage.setItem(So,o)};return e.jsxs("div",{style:{display:"flex",flexDirection:"column",alignItems:"flex-start",gap:"8px"},children:[e.jsx("div",{style:{fontSize:"14px",fontWeight:400},children:"Inspiration"}),e.jsx(co,{size:"small",checked:t,onChange:p})]})}const qa=[{key:"stats",index:4,icon:"icon icon-graph-plot",title:"Statistics",allowedGroups:["Solu-Group0","Solu-Group101"]},{key:"account",index:5,icon:"icon icon-change-user",title:"Account",allowedGroups:["Solu-Group101"]}];function Co(t){const{onClose:n,onNavChange:p,group:o}=t,r=ja(),{clear:i}=Kn.useAliveController(),{eid:d,username:s}=Mt(),x=Bn(),[g,w]=a.useState(!1),k=Yr(),{styles:_,cx:y}=In(k),{token:j}=k,E=j.primaryGradient,M=s?s.trim().split(/\s+/).slice(0,2).map(C=>C[0]).join("").toUpperCase():"";function v(){x($a()),i(),r("/login")}return e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:"12px",padding:"16px",width:"280px"},children:[e.jsxs("div",{className:_.userInfo,children:[e.jsx("div",{className:"user-avatar",style:{background:E,backgroundSize:"200% auto"},children:M}),e.jsxs("div",{className:"user-name",children:[s,"(",d,")"]})]}),e.jsx(Ct,{style:{margin:"4px 0"}}),e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:"8px"},children:[e.jsx(Vr,{}),e.jsx(Gr,{}),e.jsx(Kr,{})]}),e.jsx(Ct,{style:{margin:"4px 0"}}),p&&qa.filter(C=>{var u;return(u=C.allowedGroups)==null?void 0:u.includes(o)}).length>0&&e.jsxs(e.Fragment,{children:[e.jsxs("div",{children:[e.jsx("div",{style:{fontSize:"14px",fontWeight:400,marginBottom:"4px"},children:"Shortcuts"}),e.jsx("div",{style:{display:"flex",justifyContent:"flex-start",gap:"4px"},children:qa.filter(C=>{var u;return(u=C.allowedGroups)==null?void 0:u.includes(o)}).map(C=>e.jsx("div",{title:C.title,onClick:()=>{p(C.index),n==null||n()},style:{width:"28px",height:"28px",borderRadius:"8px",display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",transition:"all 0.2s"},onMouseEnter:u=>{u.currentTarget.style.background=E,u.currentTarget.style.backgroundSize="200% auto",u.currentTarget.style.color="white"},onMouseLeave:u=>{u.currentTarget.style.background="transparent",u.currentTarget.style.color=""},children:e.jsx("i",{className:C.icon,style:{fontSize:"18px"}})},C.key))})]}),e.jsx(Ct,{style:{margin:"4px 0"}})]}),e.jsxs("div",{className:_.logoutBtn,onClick:v,onMouseEnter:()=>w(!0),onMouseLeave:()=>w(!1),style:{display:"flex",alignItems:"center",justifyContent:"center",gap:"6px",cursor:"pointer",width:"100%",boxSizing:"border-box",animationDuration:g?"1s":"10s"},children:[e.jsx("i",{className:"icon icon-log-out"}),"Log out"]})]})}const{useToken:Jr}=Dt;function Qr(t){const{onClose:n}=t,p=ja(),{clear:o}=Kn.useAliveController(),{eid:r,username:i}=Mt(),d=Bn(),[s,x]=a.useState(!1),g=Jr(),{styles:w,cx:k}=In(g),{token:_}=g,y=_.primaryGradient,j=i?i.trim().split(/\s+/).slice(0,2).map(M=>M[0]).join("").toUpperCase():"";function E(){d($a()),o(),p("/login")}return e.jsxs("div",{className:w.sysPanelContainer,children:[e.jsxs("div",{children:[e.jsxs("div",{className:w.userInfo,children:[e.jsx("div",{className:"user-avatar",style:{background:y,backgroundSize:"200% auto"},children:j}),e.jsxs("div",{className:"user-name",children:[i,"(",r,")"]})]}),e.jsx(Ct,{style:{margin:"4px 0"}})]}),e.jsxs("div",{className:w.logoutBtn,onClick:E,onMouseEnter:()=>x(!0),onMouseLeave:()=>x(!1),style:{display:"flex",alignItems:"center",justifyContent:"center",gap:"6px",cursor:"pointer",width:"100%",boxSizing:"border-box",animationDuration:s?"1s":"10s"},children:[e.jsx("i",{className:"icon icon-log-out"}),"Log out"]})]})}const Zr=new Ln,{useToken:ei}=Dt,Pn={info:"blue",warning:"orange",error:"red"};function ti({notifications:t=[]}){var d;const[n,p]=a.useState(null),o=ei(),{styles:r}=In(o),{token:i}=o;return e.jsxs("div",{className:r.sysPanelContainer,children:[e.jsxs("div",{children:[e.jsxs("div",{className:r.userInfo,children:[e.jsx("div",{className:"user-avatar",style:{background:i.primaryGradient,backgroundSize:"200% auto"},children:e.jsx("i",{className:"icon icon-notification"})}),e.jsx("div",{className:"user-name",children:"Notifications"})]}),e.jsx(Ct,{style:{margin:"4px 0"}}),t.length===0?e.jsx(Io,{description:"No notifications",style:{padding:"16px 0"},imageStyle:{height:40}}):e.jsx("div",{style:{display:"flex",flexDirection:"column",gap:"8px",maxHeight:360,overflowY:"auto"},children:t.map(s=>{var x;return e.jsxs("div",{onClick:()=>p(s),style:{padding:"10px 12px",borderRadius:6,background:i.colorFillSecondary,borderLeft:`3px solid ${Pn[s.type]==="blue"?i.colorPrimary:Pn[s.type]==="orange"?"#fa8c16":"#ff4d4f"}`,cursor:"pointer"},children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:4},children:[e.jsx(at,{color:Pn[s.type]||"blue",style:{margin:0,fontSize:11,width:"fit-content"},children:(x=s.type)==null?void 0:x.toUpperCase()}),e.jsx("span",{style:{fontWeight:600,fontSize:13,color:i.colorText},children:s.title})]}),e.jsx("div",{style:{fontSize:11,color:i.colorTextSecondary,marginTop:4,opacity:.7},children:s.create_time?new Date(s.create_time).toLocaleString():""})]},s.id)})})]}),e.jsx(tt,{open:!!n,onCancel:()=>p(null),footer:null,width:800,title:n&&e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:8},children:[e.jsx(at,{color:Pn[n.type]||"blue",style:{margin:0},children:(d=n.type)==null?void 0:d.toUpperCase()}),n.title]}),children:n&&e.jsxs(e.Fragment,{children:[e.jsx("div",{style:{fontSize:13,lineHeight:1.7,wordBreak:"break-word"},dangerouslySetInnerHTML:{__html:Zr.render(n.content||"")}}),e.jsx("div",{style:{fontSize:11,color:i.colorTextSecondary,marginTop:12,opacity:.7},children:n.create_time?new Date(n.create_time).toLocaleString():""})]})})]})}const ni=ot(({token:t,css:n})=>({leftNavPanel:n`
            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(6px); }
                to { opacity: 1; transform: translateY(0); }
            }
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            padding: 12px 8px;
            box-sizing: border-box;
            background-color: ${t.leftNavBgColor};
            
            .menuItem {
                width: 100%;
                display: flex;
                justify-content: center;
                align-items: center;
                margin-bottom: 2px;
                user-select: none;

                a {
                    width: 100%;
                    height: 38px;
                    display: flex;
                    align-items: center;
                    justify-content: flex-start;
                    gap: 12px;
                    padding: 0 12px;
                    border-radius: 8px;
                    background: transparent;
                    color: ${t.leftNavFontColor||t.colorText};
                    text-decoration: none;
                    font-family: ${t.fontFamily} !important;
                    font-size: 13.5px;
                    font-weight: 420;
                    cursor: pointer;
                    position: relative;
                    transition: transform 0.2s cubic-bezier(0.4, 0, 0.2, 1);
                    outline: none;
                    border: none;
                    
                    &:has(i:only-child) {
                        justify-content: center;
                        padding: 0;
                    }

                    i {
                        width: 20px;
                        height: 20px;
                        font-size: 18px;
                        flex-shrink: 0;
                        display: inline-flex;
                        align-items: center;
                        justify-content: center;
                        line-height: 1;
                        transition: transform 0.2s ease;
                    }
                    
                    span {
                        flex: 1;
                        overflow: hidden;
                        text-overflow: ellipsis;
                        white-space: nowrap;
                    }

                    &:hover {
                        background: ${t.primaryGradient};
                        background-size: 200% auto;
                        color: white;
                        opacity: 1;
                        
                        i {
                            transform: scale(1.1);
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

                    &.active {
                        font-weight: 700;
                        color: white;
                        background: ${t.primaryGradient};
                        background-size: 200% auto;
                        opacity: 1;
                        
                        &::before {
                            content: '';
                            position: absolute;
                            left: -8px;
                            width: 3px;
                            height: 24px;
                            background: ${t.primaryGradient};
                            border-radius: 0 2px 2px 0;
                            opacity: 1;
                        }
                    }
                    
                    @keyframes gradient-shift-vertical {
                        0% {
                            background-position: center 0%;
                        }
                        100% {
                            background-position: center 200%;
                        }
                    }
                }
            }



            .newChat {
                a {
                    font-weight: 500;
                    font-size: 12px;
                    font-family: 'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
                    letter-spacing: 0.3px;
                    opacity: 1 !important;
                    
                    &:has(span) {
                        color: ${t.leftNavFontColor||t.colorText};
                    }
                }
            }

            .collapse {
                &::before {
                    display: none !important;
                }
                justify-content: flex-end;
                margin-bottom: 6px;
            }
            
            .collapse a {
                position: relative;
                text-decoration: none;
                width: 24px !important;
                height: 24px !important;
                min-width: 24px;
                padding: 0 !important;
                border-radius: 50% !important;
                background: transparent !important;
                border: none !important;
                box-shadow: none !important;
                display: flex;
                align-items: center;
                justify-content: center;
                
                &:hover {
                    background: transparent !important;
                    color: inherit !important;
                    animation: none !important;
                    text-decoration: none;
                    opacity: 1;
                    box-shadow: none !important;
                }
                
                span {
                    font-size: 14px;
                    color: ${t.leftNavFontColor||t.colorText};
                    opacity: 0.4;
                    flex: none !important;
                }
            }
            
            @keyframes gradientShift {
                0% {
                    background-position: 0% 50%;
                }
                50% {
                    background-position: 100% 50%;
                }
                100% {
                    background-position: 0% 50%;
                }
            }
            
            .ant-divider {
                margin: 12px 0;
                border-color: ${t.colorBorder};
            }
        `})),ai=({username:t,collapsed:n,onNavChange:p,group:o})=>{const[r,i]=a.useState(!1),d=a.useMemo(()=>{const x=["#d87df6","#4ECDC4","#4571d1","#FFA07A","#98D8C8","#C7B3E5"];return x[Math.floor(Math.random()*x.length)]},[]),s=x=>{if(!x)return"";const g=x.trim().split(/\s+/);return g.length>=2?(g[0][0]+g[g.length-1][0]).toUpperCase():x.substring(0,2).toUpperCase()};return e.jsx(po,{content:e.jsx(Co,{onClose:()=>i(!1),onNavChange:x=>{p==null||p(x),i(!1)},group:o}),trigger:"click",open:r,onOpenChange:i,placement:"rightTop",children:e.jsxs("a",{tabIndex:0,role:"menuitem",style:{display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer"},children:[e.jsx("div",{style:{width:"24px",height:"24px",borderRadius:"50%",backgroundColor:d,display:"flex",alignItems:"center",justifyContent:"center",color:"#fff",fontSize:"12px",fontWeight:"bold",flexShrink:0},children:s(t)}),!n&&e.jsx("span",{children:t})]})})},dn={newChat:{key:"newChat",index:1,icon:"icon icon-ai-search",i18nKey:"genAi.newChat",hasText:!0,isPermissionRequired:!1,onClick:t=>t()},chatHistory:{key:"chatHistory",index:2,icon:"icon icon-ai-chat-history",i18nKey:"genAi.record",hasText:!1,isPermissionRequired:!1},collapse:{key:"collapse",icon:"icon icon-nav",hasText:!1,isPermissionRequired:!1},others:[{key:"currentChat",index:0,icon:"icon icon-ai-edit",i18nKey:"genAi.currentConversation",hasText:!0,isPermissionRequired:!1},{key:"listAgent",index:3,icon:"icon icon-ai-label",i18nKey:"genAi.agents",hasText:!0,isPermissionRequired:!1},{key:"listPrompt",index:6,icon:"icon icon-ai-search",i18nKey:"genAi.prompts",hasText:!0,isPermissionRequired:!1},{key:"xterm",index:7,icon:"icon icon-terminal",i18nKey:"genAi.xterm",hasText:!0,isPermissionRequired:!1},{key:"htmlStudio",index:9,icon:"icon icon-color-palette",i18nKey:"genAi.htmlStudio",hasText:!0,isPermissionRequired:!1},{key:"tools",index:8,icon:"icon icon-app-launcher",i18nKey:"genAi.tools",hasText:!0,isPermissionRequired:!1},{key:"plantuml",index:10,icon:"icon icon-ai-generate-diagram",i18nKey:"genAi.plantuml",hasText:!0,isPermissionRequired:!1}]},ko=(t,n,p)=>{var o;return t.isPermissionRequired?t.allowedEids?t.allowedEids.includes(p):((o=t.allowedGroups)==null?void 0:o.includes(n))||!1:!0},bn=({menu:t,group:n,eid:p,activeIndex:o,handleNavClick:r,handleJumpToChatClick:i,collapsed:d,t:s,onToggleCollapse:x})=>{if(!ko(t,n,p))return null;if(t.key==="collapse")return e.jsx("div",{className:`menuItem ${t.key}`,style:d?{justifyContent:"center"}:void 0,children:e.jsx("a",{onClick:()=>x==null?void 0:x(),tabIndex:0,role:"menuitem",children:e.jsx("span",{"aria-hidden":"true",style:{display:"inline-flex",alignItems:"center",justifyContent:"center",fontSize:"14px"},children:"❮"})})},t.key);const g=o===t.index,w=t.i18nKey?s(t.i18nKey):t.key,k=d||!t.hasText,_=e.jsxs("a",{className:g?"active":"",onClick:()=>t.onClick?t.onClick(i):r(t.index),tabIndex:0,role:"menuitem","aria-current":g?"page":void 0,children:[e.jsx("i",{className:t.icon,"aria-hidden":"true"}),!d&&t.hasText&&e.jsx("span",{children:s(t.i18nKey)})]});return e.jsx("div",{className:`menuItem ${t.key}`,children:k?e.jsx(Ce,{title:w,placement:"right",children:_}):_},t.key)},oi=({activeIndex:t,onNavChange:n,onHandleJump:p,collapsed:o,onOpenSysPanel:r,onToggleCollapse:i})=>{const{t:d}=Ze(),{useToken:s}=Dt,x=s(),{styles:g,cx:w}=ni(x),[k,_]=a.useState(!1),y=xn("userInfo"),j=y?JSON.parse(y):{},E=j==null?void 0:j.solu_group,M=j==null?void 0:j.eid,{username:v}=Mt(),C=m=>{n(m)},u=()=>{C(0),p("navigator","new")};return e.jsxs("div",{className:w(g.leftNavPanel),children:[bn({menu:dn.collapse,group:E,eid:M,activeIndex:t,handleNavClick:C,handleJumpToChatClick:u,collapsed:o,t:d,onToggleCollapse:i}),o?e.jsxs(e.Fragment,{children:[bn({menu:dn.newChat,group:E,eid:M,activeIndex:t,handleNavClick:C,handleJumpToChatClick:u,collapsed:o,t:d}),bn({menu:dn.chatHistory,group:E,eid:M,activeIndex:t,handleNavClick:C,handleJumpToChatClick:u,collapsed:!0,t:d})]}):e.jsxs("div",{style:{display:"flex",alignItems:"center"},children:[e.jsx("div",{style:{flex:1,minWidth:0,overflow:"hidden",opacity:.9},children:bn({menu:dn.newChat,group:E,eid:M,activeIndex:t,handleNavClick:C,handleJumpToChatClick:u,collapsed:o,t:d})}),e.jsx("div",{style:{width:"1px",height:"20px",background:x.token.colorBorder,margin:"0 4px",flexShrink:0}}),e.jsx("div",{style:{opacity:.9,flexShrink:0,width:"38px"},children:bn({menu:dn.chatHistory,group:E,eid:M,activeIndex:t,handleNavClick:C,handleJumpToChatClick:u,collapsed:!0,t:d})})]}),e.jsx(Ct,{style:{width:"100%",margin:"10px 0",fontSize:"inherit"},size:"medium"}),o?dn.others.map(m=>bn({menu:m,group:E,eid:M,activeIndex:t,handleNavClick:C,handleJumpToChatClick:u,collapsed:o,t:d})):e.jsx("div",{style:{display:"grid",gridTemplateColumns:"repeat(2, 1fr)",gap:"6px"},children:dn.others.filter(m=>ko(m,E,M)).map((m,T)=>{const f=t===m.index;return e.jsxs("div",{onClick:()=>m.onClick?m.onClick(u):C(m.index),style:{display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",gap:"5px",padding:"12px 4px",borderRadius:"10px",cursor:"pointer",position:"relative",overflow:"hidden",background:f?x.token.primaryGradient:`${x.token.colorFill}88`,backgroundSize:f?"200% auto":void 0,border:`1px solid ${f?"transparent":x.token.colorBorder}44`,color:f?"white":x.token.leftNavFontColor||x.token.colorText,transition:"all 0.3s cubic-bezier(0.4, 0, 0.2, 1)",animation:`fadeIn 0.3s ease ${T*.05}s both`},onMouseEnter:D=>{f||(D.currentTarget.style.background=x.token.primaryGradient,D.currentTarget.style.backgroundSize="200% auto",D.currentTarget.style.color="white",D.currentTarget.style.border="1px solid transparent",D.currentTarget.style.transform="translateY(-2px)",D.currentTarget.style.boxShadow="0 4px 12px rgba(0,0,0,0.15)")},onMouseLeave:D=>{f||(D.currentTarget.style.background=`${x.token.colorFill}88`,D.currentTarget.style.backgroundSize="",D.currentTarget.style.color=x.token.leftNavFontColor||x.token.colorText,D.currentTarget.style.border=`1px solid ${x.token.colorBorder}44`,D.currentTarget.style.transform="",D.currentTarget.style.boxShadow="")},children:[e.jsx("i",{className:m.icon,style:{fontSize:"18px",transition:"transform 0.2s"}}),e.jsx("span",{style:{fontSize:"11px",fontWeight:f?600:400,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",maxWidth:"100%",textAlign:"center"},children:d(m.i18nKey)})]},m.key)})}),e.jsx("div",{style:{marginTop:"auto",paddingBottom:"5px",display:"flex",justifyContent:"center"},children:e.jsx("div",{className:"menuItem",style:{width:"100%"},children:e.jsx(ai,{username:v,collapsed:o,onNavChange:n,group:E,eid:M})})})]})},ri=ot(({token:t,css:n})=>({agentSelectorWrapper:n`
      
    `,agentModal:n`
      .ant-modal-content {
        background: ${t.colorBgLayout};
        border-radius: 16px;
        overflow: hidden;
      }
      
      .ant-modal-header {
        background: ${t.colorBgLayout};
        border-bottom: 1px solid ${t.colorBorder};
        padding: 16px 24px;
        
        .ant-modal-title {
          font-weight: 600;
          font-size: 16px;
          font-family: ${t.fontFamily};
          color: ${t.colorText};
        }
      }
      
      .ant-modal-body {
        background: ${t.colorBgLayout};
        padding: 12px 24px 20px 24px;
      }
      
      .agent-card {
        position: relative;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        background: ${t.colorBgLayout};
        border: 1px solid rgba(128, 128, 128, 0.12);
        border-radius: 12px;
        overflow: hidden;
        cursor: pointer;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
        height: 100px;
        display: flex;
        flex-direction: column;
        box-sizing: border-box;
        margin-top: 5px;
        
        &:nth-child(4n+1) { background: ${t.agentCardBg1}; }
        &:nth-child(4n+2) { background: ${t.agentCardBg2}; }
        &:nth-child(4n+3) { background: ${t.agentCardBg3}; }
        &:nth-child(4n)   { background: ${t.agentCardBg4}; }
        
        .card-header {
          height: 6px;
          position: relative;
          background: ${t.colorBgContainer};
        }
        
        .card-body {
          padding: 10px 12px;
          flex: 1;
          display: flex;
          align-items: center;
          
          .card-meta {
            display: flex;
            align-items: center;
            gap: 12px;
            
            .card-avatar {
              background: linear-gradient(135deg, #3f60f4 0%, #6d7c9d 30%, #baa7ef 60%, #764ba2 100%);
              font-weight: 600;
              width: 38px;
              height: 38px;
              flex-shrink: 0;
              transition: transform 0.4s ease;
            }
            
            .card-content {
              flex: 1;
              min-width: 0;
              
              .card-title {
                color: ${t.agentCardTextColor||t.colorText};
                font-family: ${t.fontFamily};
                font-size: 14px;
                font-weight: 600;
                margin-bottom: 3px;
                line-height: 1.3;
              }
              
              .card-description {
                color: ${t.agentCardTextColor||t.colorTextSecondary};
                font-family: ${t.fontFamily};
                font-size: 11px;
                line-height: 1.4;
                word-break: break-word;
                display: -webkit-box;
                -webkit-line-clamp: 2;
                -webkit-box-orient: vertical;
                overflow: hidden;
              }
            }
          }
        }
        
        &::before {
          content: '';
          position: absolute;
          top: 0;
          left: 0;
          width: 100%;
          height: 2px;
          background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
          background-size: 200% auto;
          transform: scaleX(0);
          transform-origin: center center;
          transition: transform 0.4s ease;
          will-change: transform;
          z-index: 1;
        }
        
        @keyframes bounce {
          0%, 100% { transform: translateY(0); }
          50% { transform: translateY(-4px); }
        }
        
        &:hover {
          transform: translateY(-4px);
          box-shadow: 0 10px 24px rgba(102, 126, 234, 0.18);
          border-color: rgba(102, 126, 234, 0.3);
          
          &::before {
            transform: scaleX(1);
            animation: gradient-shift 2s linear infinite;
          }
          
          .card-avatar {
            animation: bounce 0.5s ease;
          }
        }
        
        &.selected {
          border-color: #764ba2;
          box-shadow: 0 0 0 2px rgba(118, 75, 162, 0.25);
          background: linear-gradient(135deg, rgba(102, 126, 234, 0.08) 0%, rgba(118, 75, 162, 0.08) 100%) !important;
          
          &::before {
            transform: scaleX(1);
            animation: gradient-shift 2s linear infinite;
          }
          
          .card-title {
            color: #764ba2 !important;
          }
        }
      }
      
      @keyframes gradient-shift {
        0% { background-position: 0% center; }
        100% { background-position: 200% center; }
      }
    `,customTabs:n`
      .ant-tabs-nav {
        margin-bottom: 16px;
      }
      
      .ant-tabs-nav::before {
        border-bottom: none !important;
      }
      
      .ant-tabs-tab {
        padding: 8px 20px;
        font-size: 15px;
        font-weight: 500;
        color: ${t.colorTextSecondary};
        transition: all 0.3s ease;
        border-radius: 8px 8px 0 0;
        
        &:hover {
          color: ${t.colorText};
          background: ${t.colorBgTextHover};
        }
      }
      
      .ant-tabs-tab-active {
        .ant-tabs-tab-btn {
          color: #764ba2 !important;
          font-weight: 600;
        }
      }
      
      .ant-tabs-ink-bar {
        display: block !important;
        height: 3px !important;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 50%, #f093fb 100%) !important;
        border-radius: 3px 3px 0 0;
      }
    `,tabContent:n`
      max-height: 400px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 4px;
      
      scrollbar-width: thin;
      scrollbar-color: ${t.colorFillSecondary} transparent;
      
      &::-webkit-scrollbar {
        width: 6px;
      }
      
      &::-webkit-scrollbar-track {
        background: transparent;
      }
      
      &::-webkit-scrollbar-thumb {
        background: ${t.colorFillSecondary};
        border-radius: 3px;
      }
    `,agentGrid:n`
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 4px;
    `,promptDescription:n`
      white-space: pre-wrap;
      word-break: break-word;
    `,tooltipTitle:n`
      font-weight: bold;
      margin-bottom: 8px;
      font-size: 16px;
    `,tooltipDescription:n`
      margin-bottom: 8px;
      font-size: 14px;
    `,tooltipPrompt:n`
      font-size: 12px;
      color: #d9d9d9;
      white-space: pre-wrap;
      word-break: break-word;
    `})),ii=a.forwardRef(({agents:t=[],prompts:n=[],selectedAgent:p,selectedPrompt:o,onAgentChange:r,onPromptChange:i,backendAgentName:d="Agent"},s)=>{const{t:x}=Ze(),{styles:g,cx:w}=ri(),[k,_]=a.useState(!1),[y,j]=a.useState(!1),E=a.useMemo(()=>qt.filter(u=>!u.xtermOnly&&t.some(m=>m.name===u.backend)),[t]),M=u=>{r(u.frontend),j(!1)};a.useImperativeHandle(s,()=>({openPromptModal:()=>_(!0),openAgentModal:()=>j(!0)}));const v=o?o.name:x("genAi.prompt","Prompt"),C=d||"Agent";return e.jsxs("div",{className:w(g.agentSelectorWrapper),children:[e.jsx(Be,{className:`mindInsight${o?" active-selector":""}`,title:v,icon:e.jsx("i",{className:"icon icon-document"}),onClick:()=>_(!0),children:v}),e.jsx(Be,{className:`mindInsight${o?"":" active-selector"}`,title:C,icon:e.jsx("i",{className:"icon icon-robot-head"}),onClick:()=>j(!0),children:C}),e.jsx(tt,{title:x("genAi.selectPrompt","Select Prompt"),open:k,onCancel:()=>_(!1),footer:null,width:600,className:w(g.agentModal),children:e.jsx("div",{className:w(g.tabContent,g.agentGrid),children:n.map(u=>{var m,T;return e.jsx(Ce,{title:e.jsxs("div",{children:[e.jsx("div",{className:w(g.tooltipTitle),children:u.name}),u.description&&e.jsx("div",{className:w(g.tooltipDescription),children:u.description}),e.jsx("div",{className:w(g.tooltipPrompt),children:u.content})]}),placement:"right",mouseEnterDelay:1,styles:{root:{maxWidth:"700px"}},children:e.jsxs("div",{className:`agent-card${(o==null?void 0:o.id)===u.id?" selected":""}`,onClick:()=>{i==null||i(u),_(!1)},children:[e.jsx("div",{className:"card-header"}),e.jsx("div",{className:"card-body",children:e.jsxs("div",{className:"card-meta",children:[e.jsx(Jn,{className:"card-avatar",style:{backgroundColor:"#52c41a"},children:u.name.substring(0,2).toUpperCase()}),e.jsxs("div",{className:"card-content",children:[e.jsx("div",{className:"card-title",children:u.name}),e.jsx("div",{className:w("card-description",g.promptDescription),children:((m=u.description)==null?void 0:m.substring(0,100))||((T=u.content)==null?void 0:T.substring(0,100))||"No description"})]})]})})]})},`prompt-${u.id}`)})})}),e.jsx(tt,{title:x("genAi.selectAgent","Select Agent"),open:y,onCancel:()=>j(!1),footer:null,width:600,className:w(g.agentModal),children:e.jsx("div",{className:w(g.tabContent,g.agentGrid),children:E.map(u=>{var T;const m=t.find(f=>f.name===u.backend);return e.jsx(Ce,{title:e.jsxs("div",{children:[e.jsx("div",{className:w(g.tooltipTitle),children:u.backend}),(m==null?void 0:m.description)&&e.jsx("div",{className:w(g.tooltipDescription),dangerouslySetInnerHTML:{__html:m.description}})]}),placement:"right",mouseEnterDelay:1,styles:{root:{maxWidth:"400px"}},children:e.jsxs("div",{className:"agent-card",onClick:()=>M(u),children:[e.jsx("div",{className:"card-header"}),e.jsx("div",{className:"card-body",children:e.jsxs("div",{className:"card-meta",children:[e.jsx(Jn,{className:"card-avatar",children:u.backend.split(" ")[0]}),e.jsxs("div",{className:"card-content",children:[e.jsx("div",{className:"card-title",children:u.backend}),e.jsx("div",{className:"card-description",dangerouslySetInnerHTML:{__html:((T=m==null?void 0:m.description)==null?void 0:T.substring(0,60))+"..."||"No description"}})]})]})})]})},u.frontend)})})})]})}),si=({agentInterface:t,selectedLlm:n,onLlmChange:p,borderless:o})=>{const r=t==="all"?[...Ia,...Ra]:t==="kirocli"?Ra:Ia,i=()=>{const d=r.find(s=>s.value===n);return(d==null?void 0:d.label)||n||"Select LLM"};return e.jsx(R.Dropdown,{label:i(),className:"llm-selector-dropdown",style:o?{border:"none",boxShadow:"none",background:"transparent",fontSize:"15px"}:{},children:r.map(d=>e.jsx(R.MenuItem,{value:d.value,active:n===d.value,onClick:()=>p(d.value),children:e.jsxs("div",{style:{display:"flex",justifyContent:"space-between",alignItems:"center",gap:24,width:"100%"},children:[e.jsx("span",{children:d.label}),e.jsxs("span",{style:{fontSize:11,color:"#8c8c8c",whiteSpace:"nowrap"},children:[(d.maxTokens/1e3).toFixed(0),"K"]})]})},d.value))})},li=({slides:t,durationPerSlide:n})=>{const p=Sa(),{fps:o}=mo(),r=Math.floor(o*n),i=Math.min(Math.floor(p/r),t.length-1),d=p%r,s=t[i],x=zn(d,[0,15],[0,1],{extrapolateRight:"clamp"}),g=zn(d,[0,15],[30,0],{extrapolateRight:"clamp"});return e.jsx(ea,{style:{backgroundColor:s.bg,justifyContent:"center",alignItems:"center",flexDirection:"column"},children:e.jsxs("div",{style:{opacity:x,transform:`translateY(${g}px)`,textAlign:"center",padding:"40px"},children:[e.jsx("h1",{style:{color:s.color,fontSize:"64px",fontWeight:"bold",margin:"0 0 20px",fontFamily:"sans-serif"},children:s.title}),e.jsx("p",{style:{color:s.color,fontSize:"32px",opacity:.8,margin:0,fontFamily:"sans-serif"},children:s.subtitle})]})})},ci=({data:t,title:n})=>{const p=Sa(),o=zn(p,[0,45],[0,1],{extrapolateRight:"clamp"}),r=Math.max(...t.map(i=>i.value));return e.jsxs(ea,{style:{backgroundColor:"#1a1a2e",padding:"60px",flexDirection:"column",fontFamily:"sans-serif"},children:[e.jsx("h2",{style:{color:"#eee",textAlign:"center",fontSize:"40px",marginBottom:"40px",marginTop:0},children:n}),e.jsx("div",{style:{display:"flex",alignItems:"flex-end",gap:"20px",height:"400px",justifyContent:"center"},children:t.map((i,d)=>{const s=i.value/r*400*o;return e.jsxs("div",{style:{display:"flex",flexDirection:"column",alignItems:"center",gap:"8px"},children:[e.jsx("span",{style:{color:"#fff",fontSize:"20px"},children:i.value}),e.jsx("div",{style:{width:"80px",height:s,backgroundColor:i.color||"#4ecdc4",borderRadius:"4px 4px 0 0"}}),e.jsx("span",{style:{color:"#aaa",fontSize:"18px"},children:i.label})]},d)})})]})},di=({kpi:t,delay:n})=>{const p=Sa(),{fps:o}=mo(),r=Do({frame:p-n,fps:o,config:{damping:12}}),i=Math.round(zn(r,[0,1],[0,t.value]));return e.jsxs("div",{style:{backgroundColor:t.bg||"#16213e",borderRadius:"16px",padding:"30px",transform:`scale(${zn(r,[0,1],[.8,1])})`,opacity:r,textAlign:"center",flex:1,fontFamily:"sans-serif"},children:[e.jsxs("div",{style:{color:t.color||"#4ecdc4",fontSize:"56px",fontWeight:"bold"},children:[i,t.unit||""]}),e.jsx("div",{style:{color:"#aaa",fontSize:"20px",marginTop:"8px"},children:t.label})]})},pi=({kpis:t,title:n})=>e.jsxs(ea,{style:{backgroundColor:"#0f0f23",padding:"60px",flexDirection:"column",gap:"30px",fontFamily:"sans-serif"},children:[e.jsx("h1",{style:{color:"#fff",textAlign:"center",fontSize:"44px",margin:"0 0 20px"},children:n}),e.jsx("div",{style:{display:"flex",gap:"24px",flex:1},children:t.map((p,o)=>e.jsx(di,{kpi:p,delay:o*8},o))})]}),mi=t=>{const{type:n,slides:p,data:o,kpis:r,title:i,durationPerSlide:d=3}=t;return n==="text_slide"?()=>e.jsx(li,{slides:p,durationPerSlide:d}):n==="bar_chart"?()=>e.jsx(ci,{data:o,title:i}):n==="kpi_dashboard"?()=>e.jsx(pi,{kpis:r,title:i}):()=>e.jsx(ea,{style:{backgroundColor:"#000",justifyContent:"center",alignItems:"center"},children:e.jsx("span",{style:{color:"#fff"},children:"Unknown type"})})};function ui({config:t}){const{fps:n=30,duration:p=10,type:o}=t,r=n*p,i=mi(t);return e.jsx("div",{style:{margin:"16px 0",borderRadius:"12px",overflow:"hidden",boxShadow:"0 4px 24px rgba(0,0,0,0.3)"},children:e.jsx(Ro,{component:i,durationInFrames:r,fps:n,compositionWidth:1280,compositionHeight:720,style:{width:"100%",aspectRatio:"16/9"},controls:!0,loop:!0})})}const hi=t=>{const[n,p]=a.useState({current:!1}),o=a.useCallback(()=>{p({current:!0})},[n]);return a.useEffect(()=>{n.current===!0&&p({current:!1})},[n]),a.useEffect(()=>{n.current&&t()}),o},Ve={success:(t,n)=>{new Dn({title:t,description:n,icon:"icon-success",stripeColor:"green",timeout:4e3}).init()},error:(t,n)=>{new Dn({title:t,description:n,icon:"icon-failed",stripeColor:"red",timeout:4e3}).init()},info:(t,n)=>{new Dn({title:t,description:n,icon:"icon-warning-circle",stripeColor:"blue",timeout:4e3}).init()},warning:(t,n)=>{new Dn({title:t,description:n,icon:"icon-warning-circle",stripeColor:"orange",timeout:4e3}).init()}},xi=ot(({token:t,css:n})=>({genAiPanel:n`
      padding: 1 !important;
      height: 100% !important;
      width: 100% !important;
      overflow: hidden !important;
      flex: 1;
      box-sizing: border-box !important;
      background-color: ${t.colorBgLayout} !important;
      color: ${t.colorText} !important;
      padding-top: 1px !important;

      .llm-selector-dropdown {
        > .btn {
          color: ${t.colorTextSecondary} !important;
        }
        .menu {
          background-color: ${t.colorBgBase} !important;
          min-width: 320px !important;
          max-height: 60vh !important;
          overflow-y: auto !important;
          border-radius: ${t.borderRadiusLG}px !important;
          padding: 5px 0 !important;
          .item {
            background-color: ${t.colorBgBase} !important;
            transition: background-color 0.2s ease !important;
            &:hover {
              background-color: ${t.colorFillQuaternary} !important;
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
            border-left: 1px solid ${t.colorBorder} !important;
            display: flex;
            flex-direction: column;
            max-height: 98vh !important;
            transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.3s ease;
            transform-origin: right center;

            .header {
              height: 30px !important;
              display: flex !important;
              background-color: inherit;
              color: ${t.colorText} !important;

              span {
                .btn {
                  color: ${t.colorText} !important;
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
        border-radius: ${t.borderRadiusLG}px !important;
        border: 1px solid ${t.colorBorder} !important;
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
    `,layout:n`
      width: 100%;
      height: 100%;
      flex: 1;
      display: flex;
      justify-content: center;
      font-family: ${t.fontFamily} !important;
      box-sizing: border-box !important;
      position: relative;

      .ant-prompts {
        color: ${t.colorText};
      }
    `,menu:n`
      background: ${t.colorBgLayout};
      width: 280px;
      min-height: 100%;
      display: flex;
      flex-direction: column;
      box-sizing: border-box !important;
    `,conversations:n`
      padding: 0 12px;
      flex: 1;
      overflow-y: auto;
      box-sizing: border-box !important;
    `,placeholder:n`
      padding-top: 2px; //welcome距离顶部
    `,chat:n`
      max-height: 100%;
      box-sizing: border-box !important;
      width: 63vw;
      display: flex;
      flex-direction: column;
      overflow: auto;
      padding: ${t.paddingSM}px;
      padding-top: 5px;
      border-radius: ${t.borderRadiusLG}px;
      gap: 16px;
      flex-shrink: 0;
      transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1);
      position: relative;

      .messagesId {
        flex: 1;
        overflow-y: auto;
        scrollbar-width: thin;
        scrollbar-color: ${t.colorBorderSecondary} ${t.colorBgLayout};
        padding: 2px 16px 16px 16px;
        padding-top: 32px;
        background-color: ${t.colorBgLayout};
        color: ${t.colorText} !important;
        border-radius: ${t.borderRadiusSM}px;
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
          background: ${t.colorBgLayout};
          border-radius: 6px;
        }
        
        &::-webkit-scrollbar-thumb {
          background: ${t.colorBorderSecondary};
          border-radius: 6px;
          border: 2px solid ${t.colorBgLayout};
          
          &:hover {
            background: ${t.colorBorder};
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
    `,messages:n`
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
          color: ${t.colorTextSecondary} !important;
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
          color: ${t.colorText} !important;
          font-family: ${t.fontFamily} !important;
          box-sizing: border-box;
        }
      }

      .ant-welcome-content-wrapper {
        h4 {
          background: ${t.accentGradient};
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
              background-color: ${t.colorBgLayout} !important;
              border-radius: ${t.borderRadiusSM} !important;
              border: none !important;
              max-width: 95%;
              width: 100%;
            }
          }
          .ant-bubble-content.ant-bubble-content-filled,
          .ant-bubble-content,
          .ant-bubble-content-filled {
            background-color: ${t.colorBgLayout} !important;
            background: ${t.colorBgLayout} !important;
            &.ant-bubble-content-filled {
              background-color: ${t.colorBgLayout} !important;
              background: ${t.colorBgLayout} !important;
            }
            background-color: ${t.colorBgLayout} !important;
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
            background-color: ${t.questionBgColor} !important;
            border-radius: 20px 20px 4px 20px !important;
            border: 1.5px solid ${t.colorBorder} !important;
            max-width: 80%;
            text-align: left;
            white-space: pre-wrap;
            word-wrap: break-word;
          }
        }
      }
    `,mdTable:n`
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
        border: 1px solid ${t.colorBorder} !important;
        max-width: 100%;
        margin-bottom: 20px;
        border-collapse: collapse;
        background-color: transparent;

        thead > tr > th {
          padding: 8px;
          line-height: 1.6;
        }

        thead > tr > th {
          border: 1px solid ${t.colorBorder} !important;
          background-color: ${t.colorFill} !important;
        }

        tbody > tr:nth-child(2n) > td,
        tbody > tr:nth-child(2n) > th {
          background-color: ${t.colorFillSecondary} !important;;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${t.colorFillSecondary} !important;;
        }

        thead > tr > td,
        tbody > tr > th,
        tbody > tr > td,
        tfoot > tr > th,
        tfoot > tr > td {
          padding: 8px;
          line-height: 1.4285714;
          vertical-align: top;
          border: 1px solid ${t.colorBorder} !important;
        }
      }
      p {
        font-family: ${t.fontFamily} !important;
        color: ${t.colorText} !important;
        font-size: 14px;
        //font-weight: 450;

        strong {
          font-size: 15px;
          font-weight: 600;
        }
        
      }

      li {
        font-family: ${t.fontFamily} !important;
        color: ${t.colorText} !important;
        font-weight: 450;
        font-size: 13px;

        code {
          color: ${t.colorText} !important;
          background-color: ${t.colorFillSecondary};
          padding: 1px 5px;
          border-radius: 3px;
          font-size: 12px;
        }
      }

      h1, h2, h3, h4, h5, h6 {
        font-family: ${t.fontFamily} !important;
        //background-color: ${t.colorFill} !important;
        color: ${t.colorText} !important;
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
          background: ${t.colorFillSecondary};
          border: 1px solid ${t.colorBorder};
          border-bottom: none;
          border-radius: 6px 6px 0 0;
          padding: 10px 14px;
          font-size: 14px;
          font-weight: 500;
          
          .code-lang {
            color: ${t.colorTextSecondary};
            font-family: ${t.fontFamilyCode};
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
              background: ${t.colorFillTertiary};
            }
            
            i {
              font-size: 14px;
              color: ${t.colorTextSecondary};
            }
          }
        }
        
        .code-copy-btn {
          position: absolute;
          top: 8px;
          right: 8px;
          background: ${t.colorBgLayout};
          border: none;
          border-radius: 4px;
          padding: 4px 8px;
          cursor: pointer;
          opacity: 0.7;
          transition: opacity 0.2s;
          z-index: 1;
          
          &:hover {
            opacity: 1;
            background: ${t.colorBgLayout};
          }
          
          i {
            font-size: 14px;
            color: ${t.colorText};
          }
        }
      }

      /* Moshell syntax highlight tokens */
      --moshell-comment: ${t.moshellComment};
      --moshell-keyword: ${t.moshellKeyword};
      --moshell-variable: ${t.moshellVariable};
      --moshell-placeholder: ${t.moshellPlaceholder};
      --moshell-function: ${t.moshellFunction};
      --moshell-control: ${t.moshellControl};
      --moshell-print: ${t.moshellPrint};
      --moshell-text: ${t.moshellText};

      pre {
        font-family: ${t.fontFamily} !important;
        background-color: ${t.colorBgLayout} !important;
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
        scrollbar-color: ${t.colorBorderSecondary} ${t.colorBgLayout};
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
          background: ${t.colorBgLayout};
        }
        
        &::-webkit-scrollbar-thumb {
          background: ${t.colorBorder};
          border-radius: 3px;
        }
        
        &::-webkit-scrollbar-thumb:hover {
          background: ${t.colorFill};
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
            color: ${t.colorTextTertiary} !important;
            font-style: italic;
          }
          .token.punctuation { color: ${t.colorTextSecondary} !important; }
          .token.tag { color: ${t.prismTag} !important; }
          .token.attr-name { color: ${t.prismAttrName} !important; }
          .token.attr-value, .token.string, .token.char, .token.inserted { color: ${t.prismString} !important; }
          .token.keyword, .token.atrule { color: ${t.prismKeyword} !important; }
          .token.function, .token.class-name { color: ${t.prismFunction} !important; }
          .token.number, .token.boolean, .token.constant, .token.symbol { color: ${t.prismNumber} !important; }
          .token.operator, .token.entity, .token.url { color: ${t.prismOperator} !important; }
          .token.regex, .token.important, .token.variable { color: ${t.prismVariable} !important; }
          .token.selector, .token.builtin { color: ${t.prismAttrName} !important; }
          .token.deleted { color: ${t.prismTag} !important; }
        }
      }
    `,userInputMessage:n` //用户输入消息内容样式
      font-size: 14px;
      font-weight: 400;
    `,userMessageMeta:n` //用户消息元数据（Ask agent · time）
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
    `,answerTime:n` //AI回复时间
      font-size: 13px;
    `,userMessageSparkle:n` //用户消息中的小星星样式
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
    `,thinkingLoader:n` //AI思考中加载容器
      display: inline-block;
      font-size: 15px;
      font-family: ${t.fontFamily} !important;
      margin-bottom: 12px;
      padding-bottom: 8px;
      user-select: none;
    `,sparkleIcon:n` //✨图标动画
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
    `,thinkingText:n` //思考文字样式
      display: inline;
      color: #878787;
      font-weight: 450;
      font-size: 13px;
    `,toolSpinIcon:n`
      display: inline-block;
      margin-right: 0.3em;
      animation: tool-spin 1.5s linear infinite;
      @keyframes tool-spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
      }
    `,newChatPrompts:n`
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
        background: ${t.primaryGradient};
        background-size: 200% auto !important;
        color: white !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        
        &:hover {
          background: ${t.primaryGradient} !important;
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
    `,sender:n` //发送消息框
      //background-color: ${t.colorBgLayout} !important;
      background-color: ${t.colorFillQuaternary} !important;
      color: ${t.colorText} !important;
      font-family: ${t.fontFamily} !important;
      box-sizing: border-box !important;
      border: 1px solid transparent !important;
      border-radius: ${t.borderRadiusLG} !important;
      flex-shrink: 0;
      outline: none !important;
      background-image:
        linear-gradient(to bottom, ${t.colorBgLayout}, ${t.colorBgLayout}),
        ${t.accentGradient} !important;
      background-size: padding-box, 200% auto !important;
      background-clip: padding-box, border-box !important;
      background-origin: padding-box, border-box !important;

      &:hover,
      &:focus,
      &:focus-visible,
      &:active,
      &:not(:hover):not(:focus) {
        background-image:
          linear-gradient(to bottom, ${t.colorBgLayout}, ${t.colorBgLayout}),
          linear-gradient(90deg, #047ef9 0%, #b683ea 20%, #4c2b50 40%, #b886f0 60%, #66c7ea 80%, #2847f8 100%, #09aafa 120%) !important;
        background-size: padding-box, 200% auto !important;
        animation: gradient-shift 10s linear infinite !important;
        border-radius: ${t.borderRadiusLG} !important;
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
          font-family: ${t.fontFamily} !important;
          border: none;
          width: 100% !important;
          margin: 0 0 8px 0;
          box-sizing: border-box !important;
          &:hover,
          &:focus,
          &:active {
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;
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
              border: 1px solid ${t.colorBorder} !important;
              background: ${t.colorBgContainer} !important;
              font-family: ${t.fontFamily} !important;
              font-size: 13px;
              font-weight: 400;
              padding: 6px 12px;
              border-radius: ${t.borderRadiusLG} !important;
              transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
              box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
              outline: none;
              opacity: 0.7;

              &:hover {
                border-color: #065eeb !important;
                background: linear-gradient(135deg, rgba(6, 94, 235, 0.05) 0%, rgba(169, 182, 248, 0.05) 100%) !important;
                box-shadow: 0 4px 12px rgba(6, 94, 235, 0.15);
                transform: translateY(-1px);
                color: ${t.colorText} !important;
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
              background: ${t.primaryGradient};
              background-size: 200% auto !important;
              color: white !important;
              font-family: ${t.fontFamily} !important;
              font-size: 13px;
              font-weight: 500;
              padding: 6px 12px;
              border-radius: ${t.borderRadiusLG}px !important;
              box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3);
              transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
              
              &:hover {
                background: ${t.primaryGradient} !important;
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
                background: ${t.colorBgContainer} !important;  
                border-radius: ${t.borderRadiusLG}px !important;
                .item {
                  color: ${t.colorText} !important;
                  border-radius: ${t.borderRadiusLG}px !important;
                }
              }

              .btn {
                display: inline-flex;
                width: 120px;
                align-items: center;
                justify-content: center;
                gap: 6px;
                border: 1px solid ${t.colorBorder} !important;
                background: ${t.colorBgContainer} !important;
                color: ${t.colorText} !important;
                font-family: ${t.fontFamily} !important;
                font-size: 13px;
                font-weight: 400;
                height: 32px;
                padding: 6px 12px;
                border-radius: ${t.borderRadiusLG}px !important;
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
                  color: ${t.colorText} !important;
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
                background: ${t.primaryGradient};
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
                  background: ${t.primaryGradient} !important;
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
    `,logo:n`
      font-size: 28px;
      box-sizing: border-box !important;
    `,addBtn:n`
      background: #1677ff0f;
      border: 1px solid #1677ff34;
      width: calc(100% - 24px);
      margin: 0 12px 24px 12px;
      box-sizing: border-box !important;
    `,mindmap:n`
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
          font-family: ${t.fontFamily} !important;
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
          font-family: ${t.fontFamily} !important;
        }
      }
    `,loading:n`
        color: ${t.colorTextQuaternary} !important;
        animation: pulse-scale 1.5s ease-in-out infinite;
        
        @keyframes pulse-scale {
          0%, 100% {
            transform: scale(0.3);
          }
          50% {
            transform: scale(0.8);
          }
        }
    `,uploadIcon:n`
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
    `,actionDivider:n`
      height: 24px;
      margin: 0 2px;
    `,uploadButton:n`
      border: 1px solid transparent !important;
      background: ${t.primaryGradient};
      background-size: 200% auto !important;
      animation: gradient-shift 10s linear infinite !important;
      color: white !important;
      
      &:hover {
        background: ${t.primaryGradient} !important;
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
    `,answerMeta:n`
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
    `,llmSelectorBar:n`
      background-color: ${t.colorBgLayout};
      .btn {
        opacity: 0.6;
      }
    `,activeSelectionBadge:n`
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
      font-family: ${t.fontFamily};
    `,selectorBar:n`
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      padding: 4px 12px 0 12px;
      flex-shrink: 0;

      .active-selector {
        border: 1px solid ${t.colorPrimary} !important;
        color: ${t.colorPrimary} !important;
        opacity: 1 !important;
      }
    `,quickEntryBar:n`
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 12px;
      padding: 16px 12px 4px 12px;
      flex-shrink: 0;
      animation: fadeIn 0.4s ease-in;
    `,quickEntryCard:n`
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 8px;
      width: 88px;
      height: 80px;
      border-radius: ${t.borderRadiusLG}px;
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
    `,quickEntryIcon:n`
      font-size: 24px;
      opacity: 0.9;
    `,quickEntryLabel:n`
      font-size: 12px;
      color: ${t.colorTextSecondary};
      text-align: center;
      line-height: 1.3;
      max-width: 76px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-family: ${t.fontFamily};
    `,agentNameHighlight:n`
      background: ${t.accentGradient};
      background-size: 200% auto;
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
      font-weight: 600;
    `,scrollToBottomBtn:n`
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
    `})),{TextArea:gi}=it,Tt=Ln({html:!0,breaks:!0});Tt.renderer.rules.fence=function(t,n,p,o,r){const i=t[n],s=(i.info?Tt.utils.unescapeAll(i.info).trim():"").split(/\s+/g)[0];let x=i.content;const g=x.split(`
`),w=g.some(v=>v.trim()==="#MOSHELL_CODE_START");if(s==="moshell"||w){let v=s==="moshell";const C=g.map(m=>{const T=m.trim();if(T==="#MOSHELL_CODE_START")return v=!0,'<span style="color: var(--moshell-comment); font-style: italic;">'+Tt.utils.escapeHtml(m)+"</span>";if(T==="#MOSHELL_CODE_STOP")return v=!1,'<span style="color: var(--moshell-comment); font-style: italic;">'+Tt.utils.escapeHtml(m)+"</span>";if(!v)return Tt.utils.escapeHtml(m);if(T.startsWith("#"))return'<span style="color: var(--moshell-comment); font-style: italic;">'+Tt.utils.escapeHtml(m)+"</span>";if(T.startsWith("for")||T==="done")return'<span style="color: var(--moshell-keyword);">'+Tt.utils.escapeHtml(m.replace(/&lt;/g,"<").replace(/&gt;/g,">")).replace(/\$(\w+)/g,'<span style="color: var(--moshell-variable);">$$$1</span>')+"</span>";if(T.startsWith("func ")&&T.split(/\s+/).length===2){const f=m.match(/(\s*)(func\s+)(\w+)/);if(f)return f[1]+'<span style="color: var(--moshell-function); font-weight: 400;">func</span> <span style="color: var(--moshell-keyword);">'+Tt.utils.escapeHtml(f[3])+"</span>"}return'<span style="color: var(--moshell-text);">'+Tt.utils.escapeHtml(m.replace(/&lt;/g,"<").replace(/&gt;/g,">")).replace(/&lt;([^&gt;]+)&gt;/g,'<span style="color: var(--moshell-placeholder);">&lt;$1&gt;</span>').replace(/\$(\w+)/g,'<span style="color: var(--moshell-variable);">$$$1</span>').replace(/\b(func|endfunc)\b/g,'<span style="color: var(--moshell-function); font-weight: 400;">$1</span>').replace(/^(\s*)(else\s+if|if|else|fi)\b/g,'$1<span style="color: var(--moshell-control); font-weight: 400;">$2</span>').replace(/\b(print)\b/g,'<span style="color: var(--moshell-print); font-weight: 400;">$1</span>')+"</span>"});return'<div class="code-block-wrapper"><div class="code-header"><span class="code-lang">'+(s||"moshell")+'</span><button class="code-copy-btn"><i class="icon icon-copy"></i></button></div><pre><code class="language-moshell">'+C.join(`
`)+`</code></pre></div>
`}const _=["javascript","js","python","py","java","cpp","c","csharp","cs","ruby","go","rust","swift","kotlin","typescript","ts","html","css","json","xml","yaml","yml","sql","powershell","perl","dockerfile","bash","shell","sh"],y=s.toLowerCase(),j=_.includes(y),E=s||"text",M={html:"markup",xml:"markup",svg:"markup",shell:"bash",sh:"bash"};if(j){const v=M[y]||y;let C;try{const u=window.Prism&&window.Prism.languages[v];u?C=window.Prism.highlight(x,u,v):C=Tt.utils.escapeHtml(x)}catch{C=Tt.utils.escapeHtml(x)}return'<div class="code-block-wrapper"><div class="code-header"><span class="code-lang">'+E+'</span><button class="code-copy-btn"><i class="icon icon-copy"></i></button></div><pre><code class="language-'+v+'">'+C+`</code></pre></div>
`}return'<div class="code-block-wrapper"><div class="code-header"><span class="code-lang">'+E+'</span><button class="code-copy-btn"><i class="icon icon-copy"></i></button></div><pre><code class="language-'+s+'">'+Tt.utils.escapeHtml(x)+`</code></pre></div>
`};const fi=a.forwardRef(({agents:t,prompts:n,collapsed:p,showSystemPanel:o,siderVisible:r,onNavigateToTools:i},d)=>{const{eid:s,username:x}=Mt(),{t:g}=Ze(),{styles:w,cx:k,theme:_}=xi(),[y,j]=a.useState({}),[E,M]=a.useState(""),v=a.useRef(null),[C,u]=a.useState(!1),[m,T]=a.useState([]);a.useEffect(()=>{T(t.map(S=>({label:S.name,value:"@"+S.key_word})))},[t]);const[f,D]=a.useState(!1),[I,h]=a.useState(-1),[$,z]=a.useState(""),[b,O]=a.useState(!1),[J,Z]=a.useState(!1),[ie,se]=a.useState(!1),[N,B]=a.useState([]),[P,Q]=a.useState(!1),[oe,Le]=a.useState(null),[ue,ce]=a.useState("English"),[G,ee]=a.useState("Auto"),[le,de]=a.useState([]),we=a.useRef(null),[me,be]=Mn.useState([]),[ae,je]=Mn.useState({}),[L,K]=Mn.useState(""),[Y,fe]=Mn.useState({}),[De,Re]=a.useState("None"),[ye,$e]=a.useState("None"),[Ae,Oe]=a.useState(null),[Ue,Xe]=a.useState(!1),Qe=a.useRef(!1),[nt,dt]=a.useState(!0),[He,Ke]=a.useState("Default"),[ft,_t]=a.useState(!1),[pt,st]=a.useState([]),[zt,bt]=a.useState([]),[Ge,lt]=a.useState(0),Ye=a.useRef(null),kt=a.useRef(""),ne=a.useRef([]),Me=a.useRef(null),[We,qe]=a.useState(!1),[Je,mt]=a.useState(0);a.useEffect(()=>{var U;const S=(U=we.current)==null?void 0:U.nativeElement;if(!S)return;const H=X=>{X.deltaY<0&&(Qe.current=!0)},F=()=>{const X=S.scrollHeight-S.scrollTop-S.clientHeight<10;X&&(Qe.current=!1),qe(!X)};return S.addEventListener("wheel",H),S.addEventListener("scroll",F),()=>{S.removeEventListener("wheel",H),S.removeEventListener("scroll",F)}},[we.current]),a.useEffect(()=>{if(!t||t.length===0){Re("None"),$e("None");return}if(n)try{const S=qt.find(X=>X.default),H=S==null?void 0:S.backend,F=t.find(X=>X.name===H);if(F&&S)Re(S.frontend);else{const X=t[0].name,te=qt.find(he=>he.backend===X);Re(te?te.frontend:"None")}const U=n.find(X=>X.name==="Common");if(U)Oe(U),$e("None"),Xe(!0),ee(an("ericAI"));else if(F&&S)$e(S.frontend),ee(an(S.interface));else{const X=t[0].name,te=qt.find(he=>he.backend===X);$e(te?te.frontend:"None"),ee(te?an(te.interface):"Auto")}}catch(S){console.error("Processing agents occurred error:",S),Re("None"),$e("None")}},[t,n]),a.useEffect(()=>{const S=qt.find(H=>H.frontend===ye);S&&ee(an(S.interface))},[ye]);const ct=a.useRef(ee);ct.current=ee;const ut=a.useMemo(()=>{if(ye==="None")return null;const S=qt.find(H=>H.frontend===ye);return S?S.backend:null},[ye]),wt=(S,H)=>{be(H?[S]:[])},yt=S=>{je(H=>({...H,[S]:!1})),be([]),K("")},jt=S=>{const H=Y[S];be(H?H==="up"?["Excellent"]:H==="down"?["Poor"]:[H]:[]),je(F=>({...Object.fromEntries(Object.keys(F).map(U=>[U,!1])),[S]:!0}))},St=(S,H)=>{tn(H,S);const F=me[0];F==="Excellent"?fe(U=>({...U,[S]:"up"})):F==="Poor"?fe(U=>({...U,[S]:"down"})):F&&fe(U=>({...U,[S]:F}))},[At]=Mo({request:async S=>{}}),{messages:vt,setMessages:Fe}=Eo({agent:At}),Nt=async S=>{S.maxTokens=vo(S.llm||G);let H=S.sessionId;if(S.sessionId||(H=(await Cn({eid:s})).data,Le(H)),u(!0),Ye.current=new AbortController,S.isPromptMode&&S.promptId){Qe.current=!1;let F=null,U="",X=0;const te=50;let he=null,Te=!0;try{await jr({prompt_id:S.promptId,eid:s,question:S.message,llm:S.llm,chat_history:S.chatHistory||[],session_id:H},(_e,re)=>{var Pe,xt,Bt;Te&&(F=Date.now(),Te=!1),U=re;const ze=Date.now();ze-X>=te?(X=ze,Fe(gt=>{const rt=[...gt];return rt[gt.length-1]={...rt[gt.length-1],loading:!1,content:re,typing:{step:5,interval:20},startTime:F},rt}),Qe.current||(Bt=we.current)==null||Bt.scrollTo({key:0,offset:(xt=(Pe=we.current)==null?void 0:Pe.nativeElement)==null?void 0:xt.scrollHeight})):(he&&clearTimeout(he),he=setTimeout(()=>{var gt,rt,Vt;Fe(Ht=>{const Ft=[...Ht];return Ft[Ht.length-1]={...Ft[Ht.length-1],loading:!1,content:U,typing:{step:5,interval:20},startTime:F},Ft}),Qe.current||(Vt=we.current)==null||Vt.scrollTo({key:0,offset:(rt=(gt=we.current)==null?void 0:gt.nativeElement)==null?void 0:rt.scrollHeight})},te))},Ye.current.signal),he&&clearTimeout(he),Fe(_e=>{const re=[..._e];return re[_e.length-1]={...re[_e.length-1],loading:!1,content:U,typing:!1,startTime:F},re});const Se=kt.current,Ne=new Date(F).toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"}),Ee=`<div class="answer-meta">✨ ${Ae.name} · ${Ne}</div>
${U}`;ma({eid:s,sessionId:H,agent:Ae.name,chatHistory:[...$t.cloneDeep(le).map(_e=>({question:_e.question_context,answer:_e.answer_context,id:_e.id||null,status:_e.status||1,step_responses:_e.step_responses})),{question:Se,answer:Ee,status:1,id:""}]}).then(()=>wn({sessionId:H})).then(_e=>{var re;if(_e&&_e.code===200){const ze=((re=_e.data)==null?void 0:re.origin_data)||[];de(ze);const Pe=ze[ze.length-1];Pe!=null&&Pe.id&&Fe(xt=>{const Bt=[...xt];return Bt.length>0&&(Bt[Bt.length-1]={...Bt[Bt.length-1],id:Pe.id}),Bt})}}).catch(_e=>console.error("Failed to save chat:",_e))}catch(Se){if(he&&clearTimeout(he),Se.name==="AbortError"){let Ne="",Ee=(Ae==null?void 0:Ae.name)||"Prompt",_e=Date.now();Fe(rt=>{const Vt=[...rt];if(Vt.length>0){const Ht=Vt[rt.length-1];Ne=Ht.content||"",Ee=(Ae==null?void 0:Ae.name)||"Prompt",_e=Ht.startTime||Date.now();let Ft=Ne;(Ne.match(/```/g)||[]).length%2!==0&&(Ft+="\n```");const nn=`

---

<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>`;Vt[rt.length-1]={...Ht,loading:!1,content:Ft+nn}}return Vt});const re=kt.current,ze=new Date(_e).toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"});let Pe=Ne;(Ne.match(/```/g)||[]).length%2!==0&&(Pe+="\n```");const gt=`<div class="answer-meta">✨ ${Ee} · ${ze}</div>
${Pe}

---

<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>`;ma({eid:s,sessionId:H,agent:Ee,chatHistory:[...$t.cloneDeep(le).map(rt=>({question:rt.question_context,answer:rt.answer_context,id:rt.id||null,status:rt.status||1,step_responses:rt.step_responses})),{question:re,answer:gt,status:1,id:""}]}).then(()=>wn({sessionId:H})).then(rt=>{var Vt;if(rt&&rt.code===200){const Ht=((Vt=rt.data)==null?void 0:Vt.origin_data)||[];de(Ht);const Ft=Ht[Ht.length-1];Ft!=null&&Ft.id&&Fe(Ba=>{const nn=[...Ba];return nn.length>0&&(nn[nn.length-1]={...nn[nn.length-1],id:Ft.id}),nn})}}).catch(rt=>{})}else Fe(Ne=>{const Ee=[...Ne];return Ee[Ne.length-1]={...Ee[Ne.length-1],loading:!1,content:"Error: Failed to get response"},Ee})}finally{he&&clearTimeout(he),u(!1),Q(!1),setTimeout(()=>{Fe(Se=>{const Ne=[...Se];return Ne.length>0&&N.length>0&&(Ne[Ne.length-1]={...Ne[Ne.length-1],relatedQuestions:N}),Ne})},100)}return}if(gr(ye,ut,nt))try{await fr({params:S,sessionId:H,streamApi:Sr,listApi:wn,setMessages:Fe,bubbleListRef:we,userScrolledUpRef:Qe,setOrigin_data:de,abortSignal:Ye.current.signal,updateChatAnswerApi:Pa,updateSessionTitleApi:Ea,onFinalContent:S._usesMemoryHistory?F=>{ne.current=[...ne.current,{question:S._currentQuestion,answer:F}]}:void 0})}catch(F){if(F.name==="AbortError"){let U="",X=ye,te=Date.now();Fe(re=>{const ze=[...re];if(ze.length>0){const Pe=ze[re.length-1];U=Pe.content||"",X=Pe.agent||ye,te=Pe.startTime||Date.now();let xt=U;(U.match(/```/g)||[]).length%2!==0&&(xt+="\n```");const gt=`

---

<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>`;ze[re.length-1]={...Pe,loading:!1,content:xt+gt}}return ze});const he=kt.current,Te=new Date(te).toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"});let Se=U;(U.match(/```/g)||[]).length%2!==0&&(Se+="\n```");const _e=`<div class="answer-meta">✨ ${X} · ${Te}</div>
${Se}

---

<span style="color: #1890ff; font-style: italic;">Response generation stopped by user.</span>`;ma({eid:s,sessionId:H,agent:ye,chatHistory:[...$t.cloneDeep(le).map(re=>({question:re.question_context,answer:re.answer_context,id:re.id||null,status:re.status||1,step_responses:re.step_responses})),{question:he,answer:_e,status:1,id:""}]}).then(()=>wn({sessionId:H})).then(re=>{var ze;if(re&&re.code===200){const Pe=((ze=re.data)==null?void 0:ze.origin_data)||[];de(Pe);const xt=Pe[Pe.length-1];xt!=null&&xt.id&&Fe(Bt=>{const gt=[...Bt];return gt.length>0&&(gt[gt.length-1]={...gt[gt.length-1],id:xt.id}),gt})}}).catch(re=>{})}else Fe(U=>{const X=[...U];return X[U.length-1]={...X[U.length-1],loading:!1,content:"Error: Failed to get response"},X})}finally{Fe(F=>{const U=[...F],X=U.length-1;return X>=0&&U[X].role==="ai"&&U[X].typing&&(U[X]={...U[X],typing:!1}),U}),u(!1),Q(!1),Ye.current=null,setTimeout(()=>{Fe(F=>{const U=[...F];return U.length>0&&N.length>0&&(U[U.length-1]={...U[U.length-1],relatedQuestions:N}),U})},100)}else await Cr($t.assignIn({},S,{sessionId:H})).then(async F=>{var X,te,he,Te;const U=Date.now();if(F.code==200){Fe((X=F.data)==null?void 0:X.view_data.map((Ee,_e)=>{var re;return{...Ee,loading:!1,typing:_e===((re=F.data)==null?void 0:re.view_data.length)-1?{step:5,interval:30}:!1,_index:_e,agent:Ee.role==="ai"?ye:void 0,startTime:Ee.role==="ai"?U:void 0}})),de((te=F.data)==null?void 0:te.origin_data);const Se=((he=F.data)==null?void 0:he.origin_data)||[],Ne=Se[Se.length-1];if(Ne&&Ne.id&&Ne.answer_context){const Ee=new Date(U).toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"}),re=`<div class="answer-meta">✨ ${ye} · ${Ee}</div>
`+Ne.answer_context;Pa({chatId:Ne.id,answer:re}).catch(Pe=>console.error("Failed to update chat answer:",Pe));const ze=((Te=Se[Se.length-1])==null?void 0:Te.question_context)||"";ze&&Ea({sessionId:H,title:ze}).catch(Pe=>console.error("Failed to update session title:",Pe))}}else Fe(Se=>{const Ne=[...Se];return Ne[Se.length-1]={...Ne[Se.length-1],loading:!1},Ne})}).catch(F=>{Fe(U=>{const X=[...U];return X[U.length-1]={...X[U.length-1],loading:!1},X})}).finally(()=>{var F,U,X;u(!1),Q(!1),(X=we.current)==null||X.scrollTo({key:0,offset:(U=(F=we.current)==null?void 0:F.nativeElement)==null?void 0:U.scrollHeight}),setTimeout(()=>{Fe(te=>{const he=[...te];return he.length>0&&N.length>0&&(he[he.length-1]={...he[he.length-1],relatedQuestions:N}),he})},100)})},en=async S=>{var H,F,U,X;try{Z(!0),Fe([]),de([]),await new Promise(he=>setTimeout(he,10));const te=await wn({sessionId:S});if(te.code===200){O(!1),Le(S),z("");const he=((H=te.data)==null?void 0:H.origin_data)||[],Te=he.length>0?he[he.length-1].agent:null,Se=Te?qt.find(Ee=>Ee.backend===Te):null;if(Se)$e(Se.frontend),Oe(null),Xe(!1),ee(an(Se.interface));else{const Ee=Te&&n?n.find(_e=>_e.name===Te):null;Oe(Ee||(n==null?void 0:n.find(_e=>_e.name==="Common"))||null),$e("None"),Xe(!0),ee(an("ericAI"))}Fe((F=te.data)==null?void 0:F.view_data.map((Ee,_e)=>({...Ee,typing:!1,_index:_e}))),de((U=te.data)==null?void 0:U.origin_data);const Ne={};(X=te.data)==null||X.view_data.forEach((Ee,_e)=>{var re,ze;if(Ee.role==="ai"&&Ee.key){const Pe=(ze=(re=te.data)==null?void 0:re.origin_data)==null?void 0:ze[Math.floor(_e/2)];Pe!=null&&Pe.rating&&(Pe.rating==="Excellent"?Ne[Ee.key]="up":Pe.rating==="Poor"?Ne[Ee.key]="down":Ne[Ee.key]=Pe.rating)}}),fe(Ne)}}catch(te){console.error("Failed to load chat history:",te)}finally{Z(!1)}},tn=(S,H)=>{ua({chatId:S,rating:me[0],comment:L}).then(F=>{F.code==200?(je(U=>({...U,[H]:!1})),be([]),K(""),Ve.success("Feedback","Submit successfully!")):Ve.error("Feedback","Fail to submit!")})},Et=a.useCallback(S=>{if(!S)return;const F=new Date().toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"}),U=Ue&&Ae?Ae.name:ye,X=`✨ Ask ${U} · ${F}
${S}`;if(M(X),kt.current=X,Fe(te=>[...te,{content:X,role:"local",key:$t.uniqueId(),_index:te.length},{role:"ai",key:$t.uniqueId(),loading:!0,_index:te.length+2,agent:U}]),Ue&&Ae)Nt({message:S,eid:s,llm:G,sessionId:oe,promptId:Ae.id,isPromptMode:!0,chatHistory:[...$t.cloneDeep(le).map(te=>({question:te.question_context,answer:te.answer_context,id:te.id||null,status:te.status||1,step_responses:te.step_responses})),{question:X,answer:"",status:1,id:""}]});else{const te=qt.find(Se=>Se.frontend===ye),he=(te==null?void 0:te.supportsHistory)===!1,Te=he?ne.current.map(Se=>({question:Se.question,answer:Se.answer,id:null,status:1,step_responses:[]})):$t.cloneDeep(le).map(Se=>({question:Se.question_context,answer:Se.answer_context,id:Se.id||null,status:Se.status||1,step_responses:Se.step_responses}));Nt({message:S,eid:s,llm:G,sessionId:oe,agent:ye,mkrMode:ye==="@mkr"?He:void 0,chatHistory:[...Te,{question:X,answer:"",status:1,id:""}],_usesMemoryHistory:he,_currentQuestion:X})}z(""),mt(te=>te+1),setTimeout(()=>{var te,he,Te;(Te=we.current)==null||Te.scrollTo({key:0,offset:(he=(te=we.current)==null?void 0:te.nativeElement)==null?void 0:he.scrollHeight})},100)},[s,ye,G,oe,le,Ue,Ae,He]);hi(()=>{const S={eid:s,language:ue,llm:G,sessionId:oe,chatHistory:[...$t.cloneDeep(le).map(H=>({question:H.question_context,answer:H.answer_context,id:H.id||null,status:H.status,step_responses:H.step_responses})),{question:E,answer:"",status:1,id:""}]};Nt(S),z(""),M("")});const Yt=()=>{Ye.current&&Ye.current.abort(),u(!1),dr("post^/bai/search/chat")},Pt=()=>{O(!1),W(!1),xe(S=>S+1),ne.current=[],Cn({eid:s}).then(S=>{S.code===200&&en(S.data)})},Wt=a.useRef(null);a.useRef(0),a.useEffect(()=>((()=>{document.querySelectorAll(".code-copy-btn:not(.initialized)").forEach(H=>{H.classList.add("initialized"),H.onclick=()=>{const F=H.closest(".code-block-wrapper"),U=F==null?void 0:F.querySelector("code");U&&navigator.clipboard.writeText(U.textContent).then(()=>{H.innerHTML='<i class="icon icon-check" style="color: #52c41a;"></i>',setTimeout(()=>H.innerHTML='<i class="icon icon-copy"></i>',2e3)})}})})(),()=>{Wt.current&&clearTimeout(Wt.current)}),[vt,C]);const Xt=(S,H,F,U)=>{let X=S||"";const te=/^<div class="answer-meta">✨\s*(.+?)\s*·\s*([\d:]+)<\/div>\n/,he=X.match(te);let Te=F,Se=null;he?(Te=he[1],Se=he[2],X=X.replace(te,"")):U&&(Se=new Date(U).toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"}));const Ne=/#VIZCRAFT_START\s*([\s\S]*?)\s*#VIZCRAFT_STOP/,Ee=X.match(Ne);let _e=null;if(Ee){try{_e=JSON.parse(Ee[1].trim())}catch(re){console.warn("HtmlStudio: failed to parse config",re)}X=X.replace(Ne,"").trim()}return e.jsxs(cn,{style:{},children:[Te&&Se&&e.jsxs("div",{className:k(w.answerMeta),children:[e.jsx("span",{className:"sparkle",children:"✨"}),e.jsx("span",{className:"agent",children:Te}),e.jsx("span",{children:"·"}),e.jsx("span",{className:k(w.answerTime),children:Se})]}),e.jsx(Go,{size:"small",items:H.map(re=>({title:re.title,content:e.jsx("div",{dangerouslySetInnerHTML:{__html:Tt.render(re.content)},className:k(w.mdTable,"md-table")})}))}),e.jsx("div",{dangerouslySetInnerHTML:{__html:Tt.render(X)},className:k(w.mdTable,"md-table"),style:{width:"100%"}}),_e&&e.jsx(ui,{config:_e})]})},Kt=S=>{const{content:H,key:F,role:U,id:X,_index:te=$t.uniqueId(),loading:he=!1,step_responses:Te=[],agent:Se,startTime:Ne}=S,Ee=()=>{if(U==="local"){const re=H.split(`
`);if(re.length>=1&&re[0].includes("✨")){const ze=re[0],Pe=ze.charAt(0),xt=ze.slice(1).split("·");return e.jsxs("div",{className:k(w.userMessageMeta),children:[e.jsx("span",{className:k(w.userMessageSparkle),children:Pe}),e.jsx("span",{children:xt[0]}),xt.length>1&&e.jsxs(e.Fragment,{children:[e.jsx("span",{children:"·"}),e.jsx("span",{className:"time-text",children:xt[1]})]})]})}}return null};return{ai:{messageRender:re=>Xt(re,Te,Se,Ne),loadingRender:()=>e.jsxs("div",{className:k(w.thinkingLoader),children:[e.jsx("span",{className:k(w.sparkleIcon),children:"✨"}),e.jsx("span",{className:k(w.thinkingText),children:"Thinking..."})]}),placement:"start",typing:!1,styles:{content:{}},footer:e.jsx(e.Fragment,{children:e.jsxs(Ot,{children:[!1,e.jsx(Be,{color:"default",variant:"text",size:"small",icon:e.jsx("i",{className:`icon ${y[F]?"icon-check":"icon-copy"}`}),title:g("genAi.copy"),onClick:()=>{br(H),j(re=>({...re,[F]:!0})),setTimeout(()=>{j(re=>({...re,[F]:!1}))},1e3)}}),e.jsx(po,{title:g("genAi.userRating"),trigger:"click",open:ae[F],onOpenChange:()=>jt(F),content:e.jsxs("div",{style:{width:"480px",paddingBottom:"5px",marginTop:"20px"},children:[yr.map(re=>e.jsx(at.CheckableTag,{className:"custom-tag",checked:me.includes(re),onChange:ze=>wt(re,ze),children:e.jsx("div",{style:{padding:"4px 20px"},children:re})},re)),e.jsx(gi,{showCount:!0,maxLength:1e3,placeholder:g("genAi.comments"),value:L,onChange:re=>{K(re.target.value)},style:{height:120,resize:"none",marginTop:"20px",marginBottom:"25px"}}),e.jsxs("div",{style:{justifyContent:"flex-end",display:"flex",gap:"10px"},children:[e.jsx(Be,{type:"primary",disabled:!me.length>0,onClick:()=>St(F,X),children:g("submit")}),e.jsx(Be,{onClick:()=>yt(F),children:g("cancel")})]})]}),children:e.jsx(Be,{color:"default",variant:"text",size:"small",icon:e.jsx("i",{className:"icon icon-message-smiley"}),title:g("genAi.rating")})}),e.jsx(Be,{color:"default",variant:"text",size:"small",title:"Excellent",onClick:()=>{if(!X){Ve.warning("Feedback","Cannot rate: message not saved yet");return}ua({chatId:X,rating:"Excellent",comment:""}).then(re=>{re.code==200&&(fe(ze=>({...ze,[F]:"up"})),Ve.success("Feedback","Rated as Excellent!"))})},children:e.jsx("i",{className:`icon icon-ai-positive-feedback ${Y[F]==="up"?"thumb-rated":""}`})}),e.jsx(Be,{color:"default",variant:"text",size:"small",title:"Poor",onClick:()=>{if(!X){Ve.warning("Feedback","Cannot rate: message not saved yet");return}ua({chatId:X,rating:"Poor",comment:""}).then(re=>{re.code==200&&(fe(ze=>({...ze,[F]:"down"})),Ve.success("Feedback","Rated as Poor!"))})},children:e.jsx("i",{className:`icon icon-ai-negative-feedback ${Y[F]==="down"?"thumb-rated":""}`})}),e.jsx("span",{style:{marginLeft:"12px",fontSize:"13px",color:"#8c8c8c",fontStyle:"italic"},children:"Your feedback helps us improve!"})]})})},local:{placement:"end",variant:"shadow",header:Ee(),footer:e.jsx(Ot,{children:e.jsx(Be,{color:"default",variant:"text",size:"small",icon:e.jsx("i",{className:`icon ${y[F]?"icon-check":"icon-copy"}`}),title:g("genAi.copy"),onClick:()=>{const re=H.split(`
`),ze=re.length>1?re.slice(1).join(`
`):H;navigator.clipboard.writeText(ze).then(()=>{j(Pe=>({...Pe,[F]:!0})),setTimeout(()=>{j(Pe=>({...Pe,[F]:!1}))},1e3)}).catch(Pe=>{console.error("Failed to copy:",Pe)})}})}),messageRender:re=>{const ze=re.split(`
`);return ze.length===0?e.jsx("span",{className:k(w.userInputMessage),children:re}):ze.length>=1&&ze[0].includes("✨")?ze.length===1?null:e.jsx("span",{className:k(w.userInputMessage),children:ze.slice(1).join(`
`)}):e.jsx("span",{className:k(w.userInputMessage),children:re})}},file:{placement:"end",variant:"borderless",messageRender:re=>e.jsx(ya,{vertical:!0,gap:"middle",children:re.map(ze=>e.jsx(Uo.FileCard,{item:ze},ze.uid))})}}[U]},ht=vt.map(S=>S),Jt=async()=>{if(pt.length===0){ve.warning("Please select a file");return}if(Ma(ye)){if(zt.length===0){ve.warning("Please select the second file");return}const H=new FormData;H.append("file1",pt[0]),H.append("file2",zt[0]),lt(0);try{await new Promise((F,U)=>{const X=new XMLHttpRequest;X.upload.onprogress=te=>{te.lengthComputable&&lt(Math.round(te.loaded/te.total*100))},X.onload=()=>{if(X.status>=200&&X.status<300){const te=JSON.parse(X.responseText);ve.success(`Upload successful: ${te.files.map(he=>he.filename).join(", ")}`),_t(!1),st([]),bt([]),lt(0),Et(te.files.map(he=>he.filename).join(", ")),F()}else U(new Error(`Upload failed: ${X.status}`))},X.onerror=()=>U(new Error("Network error")),X.open("POST","/solu/upload_dcgm"),X.send(H)})}catch(F){lt(0),ve.error(F.message)}return}const S=new FormData;S.append("file",pt[0]);try{const H=await fetch("/solu/upload",{method:"POST",body:S});if(H.ok){const F=await H.json();ve.success(`Upload successful: ${F.filename}`),_t(!1),st([]),Et(F.filename)}else{const F=await H.text();console.error("Upload failed:",F),ve.error(`Upload failed: ${H.status}`)}}catch(H){console.error("Upload error:",H),ve.error(`Upload error: ${H.message}`)}},Qt={fileList:pt,beforeUpload:S=>(st([S]),!1),onRemove:()=>{st([])}},l=(S,H)=>{const{SendButton:F,LoadingButton:U}=H.components;return e.jsxs(e.Fragment,{children:[e.jsx("div",{className:"badge-actions",children:ye==="@mkr"&&e.jsx(Vo,{menu:{items:[{key:"Default",label:"Default"},{key:"testConfigInquiry",label:"Test Config Inquiry"}],selectedKeys:[He],onClick:({key:X,domEvent:te})=>{te.stopPropagation(),Ke(X)}},trigger:["click"],classNames:{popup:{root:"mkr-mode-dropdown"}},children:e.jsx(Be,{className:"mindInsight",icon:e.jsx("i",{className:"icon icon-settings"}),style:{border:"none",background:"transparent",boxShadow:"none"},children:He==="testConfigInquiry"?"Test Config Inquiry":He})})}),e.jsxs(Ot,{size:"small",children:[e.jsx("i",{className:k("icon icon-attach",w.uploadIcon,!pa(ye)&&"disabled"),onClick:()=>{pa(ye)?_t(!0):ve.warning("This agent does not support file upload")},title:pa(ye)?"Upload file":"Upload not supported"}),e.jsx(Ct,{type:"vertical",className:k(w.actionDivider)}),C?e.jsx(U,{type:"primary",onClick:Yt}):e.jsx(F,{type:"primary",icon:e.jsx("i",{className:"icon icon-map-navigation"}),disabled:!1})]})]})},c=Ue&&Ae?Ae.name:ut||ye,A=Ue?!!Ae:ye!=="None",q=a.useMemo(()=>e.jsx(Po,{variant:"borderless",className:k(w.placeholder,"welcomeId","placeholderId"),title:g("genAi.welcome",{username:x}),description:A?e.jsxs("span",{children:["I am ",e.jsx("span",{className:k(w.agentNameHighlight),children:c}),", how can I help you today?"]}):g("genAi.welcomeDescription")}),[A,c,x]),[V,W]=a.useState(!1),[ge,xe]=a.useState(0);a.useEffect(()=>{if(ht.length===0&&!J){const S=setTimeout(()=>W(!0),600);return()=>clearTimeout(S)}},[ht.length,J,ge]);const pe=ht.length===0&&!J&&V&&e.jsxs("div",{className:k(w.quickEntryBar),children:[e.jsxs("div",{className:k(w.quickEntryCard),onClick:()=>{var S;return(S=Me.current)==null?void 0:S.openAgentModal()},children:[e.jsx(Qn,{className:k(w.quickEntryIcon),style:{color:"#976cf4"}}),e.jsx("div",{className:k(w.quickEntryLabel),style:{color:"#976cf4"},children:"Agent"})]}),e.jsxs("div",{className:k(w.quickEntryCard),onClick:()=>{var S;return(S=Me.current)==null?void 0:S.openPromptModal()},children:[e.jsx(Ho,{className:k(w.quickEntryIcon),style:{color:"#23969a"}}),e.jsx("div",{className:k(w.quickEntryLabel),style:{color:"#23969a"},children:"Prompt"})]}),e.jsxs("div",{className:k(w.quickEntryCard),onClick:()=>i==null?void 0:i(),children:[e.jsx(ba,{className:k(w.quickEntryIcon),style:{color:"#E75FA0"}}),e.jsx("div",{className:k(w.quickEntryLabel),style:{color:"#E75FA0"},children:"Tool"})]})]}),ke=S=>{if(P)return;Q(!0);const F=new Date().toLocaleTimeString("en-US",{hour12:!1,hour:"2-digit",minute:"2-digit",second:"2-digit"}),U=Ue&&Ae?Ae.name:ye,X=`✨ Ask ${U} · ${F}
${S}`;if(kt.current=X,Fe(te=>[...te,{content:X,role:"local",key:$t.uniqueId(),_index:te.length},{role:"ai",key:$t.uniqueId(),loading:!0,_index:te.length+2,agent:U}]),Ue&&Ae)Nt({message:S,eid:s,llm:G,sessionId:oe,promptId:Ae.id,isPromptMode:!0,chatHistory:[...$t.cloneDeep(le).map(te=>({question:te.question_context,answer:te.answer_context,id:te.id||null,status:te.status||1,step_responses:te.step_responses})),{question:X,answer:"",status:1,id:""}]});else{const te=qt.find(Se=>Se.frontend===ye),he=(te==null?void 0:te.supportsHistory)===!1,Te=he?ne.current.map(Se=>({question:Se.question,answer:Se.answer,id:null,status:1,step_responses:[]})):$t.cloneDeep(le).map(Se=>({question:Se.question_context,answer:Se.answer_context,id:Se.id||null,status:Se.status||1,step_responses:Se.step_responses}));Nt({message:S,eid:s,llm:G,sessionId:oe,agent:ye,mkrMode:ye==="@mkr"?He:void 0,chatHistory:[...Te,{question:X,answer:"",status:1,id:""}],_usesMemoryHistory:he,_currentQuestion:X})}setTimeout(()=>{var te,he,Te;(Te=we.current)==null||Te.scrollTo({key:0,offset:(he=(te=we.current)==null?void 0:te.nativeElement)==null?void 0:he.scrollHeight})},100)};return a.useImperativeHandle(d,()=>({handleJumpFromRecords:S=>{Le(S),en(S)},addConversation:()=>{Pt()},chooseAgent:S=>{z("");const H=S.startsWith("@")?S:"@"+S;ne.current=[],Cn({eid:s}).then(F=>{F.code===200&&(Le(F.data),Fe([]),de([]))}),$e(H),Oe(null),Xe(!1)},choosePrompt:S=>{z(""),ne.current=[],Cn({eid:s}).then(H=>{H.code===200&&(Le(H.data),Fe([]),de([]))}),Oe(S),$e("None"),Xe(!0),ee(an("ericAI"))},getLlmProps:()=>({llm:G,onLlmChange:ee,agentInterface:Da(ye,Ue)})}),[G,ye,Ue]),e.jsxs(e.Fragment,{children:[e.jsx(tt,{title:"Upload File",open:ft,onOk:Jt,onCancel:()=>{_t(!1),st([]),bt([]),lt(0)},okText:"Upload",cancelText:"Cancel",okButtonProps:{className:k(w.uploadButton),disabled:Ge>0&&Ge<100},children:Ma(ye)?e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:12},children:[e.jsxs("div",{children:[e.jsx("div",{style:{marginBottom:6,fontWeight:500},children:"File 1 (DCGM package)"}),e.jsx(sa,{fileList:pt,beforeUpload:S=>(st([S]),!1),onRemove:()=>st([]),children:e.jsx(Be,{icon:e.jsx("i",{className:"icon icon-upload"}),children:"Select File 1"})})]}),e.jsxs("div",{children:[e.jsx("div",{style:{marginBottom:6,fontWeight:500},children:"File 2 (DCGM package)"}),e.jsx(sa,{fileList:zt,beforeUpload:S=>(bt([S]),!1),onRemove:()=>bt([]),children:e.jsx(Be,{icon:e.jsx("i",{className:"icon icon-upload"}),children:"Select File 2"})})]}),Ge>0&&e.jsx(Fo,{percent:Ge,status:Ge<100?"active":"success"})]}):e.jsx(sa,{...Qt,children:e.jsx(Be,{icon:e.jsx("i",{className:"icon icon-upload"}),children:"Select File"})})}),e.jsx(R.MultiPanelTile,{className:k(w.genAiPanel,"genAiPanelId"),title:"",subtitle:"",leftPanelWidth:0,leftPanelOpen:!1,rightPanel:e.jsx(R.Panel,{title:e.jsxs(e.Fragment,{children:[e.jsx("i",{className:"icon icon-ai-search"}),e.jsx("span",{style:{marginLeft:"10px",fontFamily:"'Inter', 'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif",fontWeight:"400"},children:g("genAi.mindInsights")})]}),onClose:()=>{O(!1)},children:e.jsx(gn,{spinning:ie,indicator:e.jsx(R.Loading,{className:k(w.loading,"loadingId")}),children:e.jsx("div",{className:k(w.mindmap,"mindmapId"),children:N.map(S=>e.jsxs("div",{children:[e.jsxs("div",{className:`mindmap-item mindmap-item-level1 ${P?"disabled":""}`,onClick:()=>ke(S.title),style:{opacity:P?.5:1,cursor:P?"not-allowed":"pointer"},children:[e.jsxs("div",{className:"mindmap-item-text",title:S.title,children:[" ",S.title," "]}),e.jsx("i",{className:"mindmap-item-icon icon icon-message-contact-us"})]}),S.content.map(H=>e.jsxs("div",{className:`mindmap-item mindmap-item-level2 ${P?"disabled":""}`,onClick:()=>ke(H.text),style:{opacity:P?.5:1,cursor:P?"not-allowed":"pointer"},children:[e.jsxs("div",{className:"mindmap-item-text",title:H.text,children:[H.text," "]}),e.jsx("i",{className:"mindmap-item-icon icon icon-message-contact-us"})]},H.text))]},S.title))})})}),rightPanelOpen:b,children:e.jsxs("div",{className:k(w.layout,"layoutId"),children:[e.jsx("div",{style:{display:"none"},children:e.jsx(ii,{ref:Me,agents:t,prompts:n||[],selectedAgent:ye,selectedPrompt:Ae,onAgentChange:S=>{$e(S),Oe(null),Xe(!1),ne.current=[]},onPromptChange:S=>{Oe(S),$e("None"),Xe(!0),ee(an("ericAI"))},backendAgentName:ut})}),e.jsx("div",{style:{position:"absolute",top:-5,left:"50%",transform:"translateX(-50%)",width:"63vw",zIndex:10,display:"flex",justifyContent:"flex-start",paddingLeft:8,pointerEvents:"none",opacity:ht.length>0||V?1:0,transition:ht.length===0&&V?"opacity 0.3s ease":"none"},className:k(w.llmSelectorBar),children:e.jsx("div",{style:{pointerEvents:"auto"},children:e.jsx(si,{agentInterface:Da(ye,Ue),selectedLlm:G,onLlmChange:ee,borderless:!0})})}),e.jsxs("div",{className:k(w.chat,"chatId",ht.length===0&&"chat-empty"),style:{margin:"0 auto"},children:[!J&&e.jsx(e.Fragment,{children:e.jsx(qo.List,{items:ht.length>0?ht:[{key:`placeholder-${c}`,content:q,variant:"borderless"}],roles:Kt,className:k(w.messages,"messagesId"),ref:we})}),ht.length>0&&e.jsxs("div",{className:k(w.newChatPrompts,"newChatPromptsId"),style:{position:"relative"},children:[We&&e.jsx("div",{style:{position:"absolute",bottom:"calc(100% + 10px)",left:"50%",transform:"translateX(-50%)",zIndex:1e3},children:e.jsx("div",{onClick:()=>{var S,H,F;Qe.current=!1,(F=we.current)==null||F.scrollTo({key:0,offset:(H=(S=we.current)==null?void 0:S.nativeElement)==null?void 0:H.scrollHeight})},onMouseEnter:S=>{S.currentTarget.classList.add("hovered");const H=S.currentTarget.querySelector(".icon");H&&(H.style.color="#10b981",H.style.fontSize="16px")},onMouseLeave:S=>{S.currentTarget.classList.remove("hovered");const H=S.currentTarget.querySelector(".icon");H&&(H.style.color="#878787",H.style.fontSize="15px")},style:{width:"28px",height:"28px",display:"flex",alignItems:"center",justifyContent:"center",borderRadius:"50%",cursor:"pointer",backgroundColor:"transparent",border:"none",boxShadow:"0 4px 12px rgba(0,0,0,0.15)",position:"relative"},className:k(w.scrollToBottomBtn),children:e.jsx("i",{className:"icon icon-arrow-down",style:{fontSize:"15px",color:"#878787",transition:"transform 0.2s, color 0.2s"}})})}),e.jsx(Be,{icon:e.jsx("i",{className:"icon icon-ai-search"}),onClick:Pt,disabled:C,children:g("genAi.newConversation")})]}),!J&&e.jsx(Oo,{items:m,onSelect:S=>{$e(S),z(H=>{const F=new RegExp(`(${vr.join("|")})(\\s|$)`,"g"),U=H.slice(0,I)+H.slice(I+1).replace(F,"").trim();return U?`${S} ${U}`:`${S} `})},children:({onTrigger:S,onKeyDown:H})=>e.jsx(Wo,{ref:v,value:$,onSubmit:Et,onCancel:Yt,placeholder:ye==="@mkr"&&He==="testConfigInquiry"?"Please inquiry with solution package number e.g., SPxxxx or MRxxxx":g("genAi.shiftEnterTip"),onChange:F=>{var U,X,te;(te=we.current)==null||te.scrollTo({key:0,offset:(X=(U=we.current)==null?void 0:U.nativeElement)==null?void 0:X.scrollHeight}),f?S():S(!1),z(F)},onKeyDown:F=>{var U;(F==null?void 0:F.key)==="@"?(h((U=F.target)==null?void 0:U.selectionStart),D(!0)):D(!1),H(F)},loading:C,className:k(w.sender,"senderId"),actions:l},Je)}),pe]})]})})]})}),bi=ot(({token:t,css:n})=>({chatRecordContainer:n`
        margin: 0 auto;
        width: 75vw;
        height: 100%;
        font-family: ${t.fontFamily} !important;
        box-sizing: border-box;
        color: ${t.colorText} !important;
        background-color: ${t.colorBgLayout} !important;
        border-radius: ${t.borderRadius}px;
        animation: slideInFromRight 0.35s ease-out forwards;
        
        @keyframes slideInFromRight {
            from {
                opacity: 0;
                transform: translateX(30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .chat-records{
            display: flex;
            flex-direction: column;
            height: 100%;
            width: 100%;
            box-sizing: border-box;
            .chat-records-header {
                height: 80px;
                position: relative;
                align-items: center;
                user-select: none;
                display: flex;
                font-size: 18px;
                font-weight: 600;
                line-height: 20px;
                font-family: ${t.fontFamily} !important;
                box-sizing: border-box;
                padding: 0;
                margin-bottom: 24px;
                border-bottom: 1px solid ${t.colorBorder};
                flex-shrink: 0;
                
                color: ${t.pageHeaderTitleColor};
            }
            .chat-records-info {
                display: flex;
                flex:1;
                flex-direction: row;
                justify-content: flex-end;
                align-items: center;
                box-sizing: border-box;
                height: 90%;

                .v-divider {
                    border-color: ${t.colorBorder} !important;
                }

                .records-panel{
                    //border: 1px solid red;
                    display: flex;
                    flex-direction: column;
                    justify-content: space-between;
                    height: 100%;
                    width: 50%;
                    box-sizing: border-box;
                    overflow: hidden;

                    .h-divider {
                        width: 90%;
                        //height: 4%;
                        margin-top: 1%;
                        margin-bottom: 1%;
                        align-items: center;
                        justify-content: center;
                        box-sizing: border-box;
                        border-color: ${t.colorBorder} !important;
                    }

                    .chat-records-subheader {
                        height: 16px;
                        position: relative;
                        display: flex;
                        align-items: center;
                        font-size: 16px;
                        font-weight: 500;
                        line-height: 12px;
                        box-sizing: border-box;
                        user-select: none;
                        flex-shrink: 0;
                        width: 100%;
                        
                        color: ${t.colorText};

                        .ant-checkbox-wrapper {
                            height: 16px;
                            width: 16px;
                            display: flex;
                            align-items: center;
                            margin: 0;
                            -webkit-text-fill-color: initial;
                            pointer-events: auto;
                            
                            .ant-checkbox {
                                height: 100%;
                                display: flex;
                                align-items: center;
                                
                                span {
                                    height: 100%;
                                    display: flex;
                                    align-items: center;
                                    -webkit-text-fill-color: initial;
                                }
                            }
                        }

                        .chat-time {
                            height: 100%;
                            width: fit-content;
                            display: flex;
                            justify-content: flex-end;
                            align-items: center;
                            box-sizing: border-box;
                            padding-right: 50px;
                            margin-left: auto;
                            font-size: 14px
                        }


                        span {
                            height: 10px;
                            font-size: 10px;
                            position: sticky;
                            display: flex;
                            align-self: flex-end;
                        }
                    }

                    .chat-records-today{
                        height: 47%;
                        width: 100%;
                        box-sizing: border-box;
                        overflow-y: auto;
                        overflow-x: hidden;
                        scrollbar-width: none;
                        -ms-overflow-style: none;
                        padding-top: 5px;
                        
                        &::-webkit-scrollbar {
                            width: 0;
                            height: 0;
                            display: none;
                        }
                    }

                    .chat-records-week{
                        height: 47%;
                        width: 100%;
                        box-sizing: border-box;
                        overflow-y: auto;
                        overflow-x: hidden;
                        scrollbar-width: none;
                        -ms-overflow-style: none;
                        padding-top: 5px;
                        
                        &::-webkit-scrollbar {
                            width: 0;
                            height: 0;
                            display: none;
                        }
                    }

                    .chat-records-weekago{
                        height: 96%;
                        width: 100%;
                        //border: 1px solid red;
                        box-sizing: border-box;
                        overflow-y: auto;
                        overflow-x: hidden;
                        scrollbar-width: none;
                        -ms-overflow-style: none;
                        padding-top: 5px;
                        
                        &::-webkit-scrollbar {
                            width: 0;
                            height: 0;
                            display: none;
                        }
                    }
                    .chat-records-month{

                    }

                    .conversations{
                        padding: 5px 0;

                        li {
                            border: 1px solid ${t.colorBorder};
                            background-color: ${t.colorBgLayout};
                            border-radius: 5px !important;
                            transition: opacity 0.2s ease, border-style 0.2s ease, min-height 0.2s ease;
                            opacity: 0;
                            transform: translateX(-20px);
                            animation: slideInList 0.4s cubic-bezier(0.4, 0, 0.2, 1) forwards;
                            min-height: 40px;
                        }
                        
                        @keyframes slideInList {
                            to {
                                opacity: 1;
                                transform: translateX(0);
                            }
                        }
                        
                        li:nth-child(1) { animation-delay: 0.05s; }
                        li:nth-child(2) { animation-delay: 0.08s; }
                        li:nth-child(3) { animation-delay: 0.11s; }
                        li:nth-child(4) { animation-delay: 0.14s; }
                        li:nth-child(5) { animation-delay: 0.17s; }
                        li:nth-child(6) { animation-delay: 0.2s; }
                        li:nth-child(7) { animation-delay: 0.23s; }
                        li:nth-child(8) { animation-delay: 0.26s; }
                        li:nth-child(9) { animation-delay: 0.29s; }
                        li:nth-child(10) { animation-delay: 0.32s; }
                        li:nth-child(n+11) { animation-delay: 0.35s; }

                        .chat-title {
                            color: ${t.colorTextSecondary};
                            font-size: 13px;
                            overflow: hidden;
                            text-overflow: ellipsis;
                            white-space: nowrap;
                            flex: 1;
                            min-width: 0;
                            word-break: break-word;
                        }
                        
                        .chat-time-stamp {
                            flex-shrink: 0;
                            white-space: nowrap;
                        }

                        li:hover .chat-title {
                            color: #5B85D0;
                            opacity: 0.9;
                            white-space: normal;
                            overflow-y: auto;
                            max-height: 110px;
                            line-height: 1.5;
                            scrollbar-width: none;
                            -ms-overflow-style: none;
                        }
                        
                        li:hover .chat-title::-webkit-scrollbar {
                            display: none;
                        }

                        li:hover {
                            opacity: 0.9;
                            border-color: ${t.colorBorderSecondary};
                            border-style: dashed;
                            cursor: pointer;
                            height: auto;
                            max-height: 200px;
                        }
                        
                        &.batch-mode {
                            li:hover {
                                height: auto;
                                max-height: none;
                            }
                            
                            li:hover .chat-title {
                                white-space: nowrap;
                                overflow: hidden;
                                text-overflow: ellipsis;
                                max-height: none;
                            }
                            
                            li[class*="-item-disabled"] {
                                cursor: pointer !important;
                                opacity: 1 !important;
                                
                                [class*="-label"] {
                                    color: inherit !important;
                                }
                            }
                        }
                        
                        .ant-checkbox-wrapper {
                            height: 100%;
                            display: flex;
                            align-items: center;
                        }
                    }
                }
            }
        }
    `,loading:n`
        color: ${t.colorTextQuaternary} !important;
    `,centerLoading:n`
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
        height: 100%;
    `,batchButtons:n`
        display: flex;
        gap: 8px;
        margin-left: auto;
        padding-right: 10px;
        height: 36px;
        
        @keyframes gradient-shift {
            0% { background-position: 0% center; }
            100% { background-position: 200% center; }
        }
        
        button {
            border: 1px solid transparent !important;
            background: ${t.primaryGradient};
            background-size: 100% auto !important;
            height: 36px !important;
            line-height: 34px !important;
            transition: transform 0.2s ease, box-shadow 0.2s ease !important;
            
            span {
                width: 100% !important;
                height: 100% !important;
                display: flex !important;
                align-items: center !important;
                justify-content: center !important;
                text-align: center;
                color: white !important;
                -webkit-text-fill-color: white !important;
                background: none !important;
                -webkit-background-clip: unset !important;
                background-clip: unset !important;
            }
            
            &:hover {
                background: ${t.primaryGradient} !important;
                background-size: 100% auto !important;
                border: 1px solid transparent !important;
                transform: translateY(-2px) !important;
                box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
            }
            
            &:active {
                transform: translateY(0) !important;
                box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
            }
            
            &.ant-btn-color-dangerous {
                background: transparent !important;
                border: 1px solid ${t.colorBorder} !important;
                
                span {
                    color: ${t.colorText} !important;
                    -webkit-text-fill-color: ${t.colorText} !important;
                }
                
                &:not(:disabled) {
                    border: 1px solid #ff4d4f !important;
                    
                    span {
                        color: #ff4d4f !important;
                        -webkit-text-fill-color: #ff4d4f !important;
                    }
                }
                
                &:hover:not(:disabled) {
                    background: transparent !important;
                    border: 1px solid #ff4d4f !important;
                    transform: translateY(-2px) !important;
                    box-shadow: 0 4px 12px rgba(255, 77, 79, 0.3) !important;
                    
                    span {
                        color: #ff4d4f !important;
                        -webkit-text-fill-color: #ff4d4f !important;
                    }
                }
                
                &:active:not(:disabled) {
                    transform: translateY(0) !important;
                    box-shadow: 0 2px 6px rgba(255, 77, 79, 0.2) !important;
                }
            }
        }
    `})),{useToken:yi}=Dt;function vi({onHandleJump:t}){const{t:n}=Ze(),{eid:p}=Mt(),{styles:o,cx:r}=bi(),{token:i}=yi(),d=N=>{if(!N)return"";const B=/✨\s*Ask\s+(.+?)\s*·\s*([\d:]+)\n(.+)/s,P=N.match(B);if(P){const Q=P[3].length>50?P[3].substring(0,50)+"...":P[3];return`✨ ${P[1]} · ${P[2]} - ${Q}`}return N};a.useEffect(()=>{T()},[p]);const[s,x]=a.useState(!1),[g,w]=a.useState(!1),[k,_]=a.useState([]),[y,j]=a.useState([]),[E,M]=a.useState([]),[v,C]=a.useState(!1),[u,m]=a.useState([]),T=a.useCallback(()=>{x(!0),w(!1),kr({eid:p}).then(N=>{N.code===200&&N.data&&(_(N.data[0].data),j(N.data[1].data),M(N.data[2].data),w(!0))}).finally(()=>{x(!1)})},[]),f=()=>{if(u.length===0)return;const N=u.filter(B=>B!=null);N.length!==0&&(x(!0),Promise.all(N.map(B=>Ha({sessionId:B}))).finally(()=>{x(!1),m([]),C(!1),T()}))},D=N=>{const B=k.map(P=>P.id);m(N?P=>[...new Set([...P,...B])]:P=>P.filter(Q=>!B.includes(Q)))},I=N=>{const B=y.map(P=>P.id);m(N?P=>[...new Set([...P,...B])]:P=>P.filter(Q=>!B.includes(Q)))},h=N=>{const B=E.map(P=>P.id);m(N?P=>[...new Set([...P,...B])]:P=>P.filter(Q=>!B.includes(Q)))},$=(N,B)=>{m(P=>B?[...P,N]:P.filter(Q=>Q!==N))},z=N=>N.map(B=>({key:B.id,disabled:v,label:e.jsxs(ya,{align:"center",justify:"space-between",style:{width:"100%"},children:[e.jsxs(ya,{align:"center",gap:8,style:{flex:1,minWidth:0},children:[v&&e.jsx(En,{checked:u.includes(B.id),onChange:P=>$(B.id,P.target.checked)}),e.jsx("span",{className:"chat-title",children:d(B.title)})]}),e.jsx("span",{className:"chat-time-stamp",style:{fontSize:"12px",color:i.colorTextSecondary,opacity:.8,marginRight:"8px"},children:B.update_time})]})})),b=N=>({items:[{label:n("delete"),key:"delete",icon:e.jsx(Ut,{}),danger:!0}],onClick:B=>{B.domEvent.stopPropagation(),B.key==="delete"&&(N!=null&&N.key)&&(x(!0),Ha({sessionId:N.key}).then(P=>{}).finally(()=>{x(!1),T()}))}}),O=N=>{t("record",N)},J=N=>{const B=N.getFullYear(),P=String(N.getMonth()+1).padStart(2,"0"),Q=String(N.getDate()).padStart(2,"0");return`${P}/${Q}/${B}`},Z=N=>{const B=N.getFullYear(),P=String(N.getMonth()+1).padStart(2,"0"),Q=String(N.getDate()).padStart(2,"0");return`${P}/${Q}/${B}`},ie=()=>{const N=new Date;new Date(N).setDate(N.getDate()-1);const P=new Date(N);return P.setDate(N.getDate()-7),`${Z(P)}--`},se=()=>{const N=new Date;new Date(N).setDate(N.getDate()-1);const P=new Date(N);return P.setDate(N.getDate()-7),`--${Z(P)}`};return e.jsx("div",{className:r(o.chatRecordContainer,"chatRecordContainerId"),children:e.jsxs("div",{className:"chat-records",children:[e.jsxs("div",{className:"chat-records-header",children:[n("genAi.record"),e.jsxs("div",{className:r(o.batchButtons),children:[e.jsx(Be,{size:"small",icon:v?e.jsx(Yo,{}):e.jsx(Ut,{}),onClick:()=>C(!v),children:n(v?"cancel":"batchDelete")}),v&&e.jsxs(Be,{size:"small",danger:!0,icon:e.jsx(Ut,{}),disabled:u.length===0,onClick:f,children:[n("deleteSelected")," (",u.length,")"]})]})]}),e.jsxs("div",{className:"chat-records-info",children:[e.jsxs("div",{className:"records-panel",children:[e.jsxs("div",{className:"chat-records-subheader",children:[n("genAi.todayRecord")," ",e.jsx("div",{className:"chat-time",children:J(new Date)}),v&&!s&&e.jsx(En,{checked:k.every(N=>u.includes(N.id))&&k.length>0,indeterminate:k.some(N=>u.includes(N.id))&&!k.every(N=>u.includes(N.id)),onChange:N=>D(N.target.checked),style:{marginLeft:8}})]}),e.jsx("div",{className:"chat-records-today",children:s?e.jsx("div",{className:r(o.centerLoading),children:e.jsx(R.Loading,{className:r(o.loading,"loadingId")})}):g&&e.jsx(la,{items:z(k),className:`conversations ${v?"batch-mode":""}`,menu:v?void 0:b,onActiveChange:v?void 0:O})}),e.jsx(Ct,{className:"h-divider",style:{width:"100%"}}),e.jsxs("div",{className:"chat-records-subheader",children:[n("genAi.weekRecord"),e.jsx("div",{className:"chat-time",children:ie()}),v&&!s&&e.jsx(En,{checked:y.every(N=>u.includes(N.id))&&y.length>0,indeterminate:y.some(N=>u.includes(N.id))&&!y.every(N=>u.includes(N.id)),onChange:N=>I(N.target.checked),style:{marginLeft:8}})]}),e.jsx("div",{className:"chat-records-week",children:!s&&g&&e.jsx(la,{items:z(y),className:`conversations ${v?"batch-mode":""}`,menu:v?void 0:b,onActiveChange:v?void 0:O})})]}),e.jsx(Ct,{className:"v-divider",type:"vertical",style:{height:"90%",bottom:"0px"}}),e.jsxs("div",{className:"records-panel",children:[e.jsxs("div",{className:"chat-records-subheader",children:[n("genAi.weekagoRecord"),e.jsx("div",{className:"chat-time",children:se()}),v&&!s&&e.jsx(En,{checked:E.every(N=>u.includes(N.id))&&E.length>0,indeterminate:E.some(N=>u.includes(N.id))&&!E.every(N=>u.includes(N.id)),onChange:N=>h(N.target.checked),style:{marginLeft:8}})]}),e.jsx("div",{className:"chat-records-weekago",children:!s&&g&&e.jsx(la,{items:z(E),className:`conversations ${v?"batch-mode":""}`,menu:v?void 0:b,onActiveChange:v?void 0:O})})]})]})]})})}const wi=ot(({token:t,css:n})=>({agentContainer:n`
        margin: 0 auto;
        width: 75vw;
        height: calc(100vh - 120px);
        overflow-y: auto;
        scrollbar-width: none;
        &::-webkit-scrollbar { display: none; }
        animation: slideInFromRight 0.35s ease-out forwards;
        
        @keyframes slideInFromRight {
            from {
                opacity: 0;
                transform: translateX(30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .agent-header {
            height: 80px;
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            justify-content: space-between;
            font-size: 18px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${t.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin-bottom: 24px;
            border-bottom: 1px solid ${t.colorBorder};
            color: ${t.pageHeaderTitleColor};
            
            &::before {
                display: none;
            }
        }

        .agent-flex {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            max-width: 980px;
            margin: 0 auto;

            .ant-card {
                position: relative;
                transition: all 0.3s ease;
                background: ${t.colorBgLayout};
                border: 1px solid rgba(128, 128, 128, 0.12);
                border-radius: 12px;
                overflow: hidden;
                min-height: 220px;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
                opacity: 0;
                
                @keyframes slideUp {
                    from { opacity: 0; transform: translateY(30px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                
                @keyframes slideLeft {
                    from { opacity: 0; transform: translateX(30px); }
                    to { opacity: 1; transform: translateX(0); }
                }
                
                @keyframes slideRight {
                    from { opacity: 0; transform: translateX(-30px); }
                    to { opacity: 1; transform: translateX(0); }
                }
                
                @keyframes scaleIn {
                    from { opacity: 0; transform: scale(0.85); }
                    to { opacity: 1; transform: scale(1); }
                }
                
                &:nth-child(4n+1) { 
                    animation: slideUp 0.4s ease-out 0.4s forwards;
                    background: ${t.agentCardBg1};
                }
                &:nth-child(4n+2) { 
                    animation: slideLeft 0.4s ease-out 0.45s forwards;
                    background: ${t.agentCardBg2};
                }
                &:nth-child(4n+3) { 
                    animation: scaleIn 0.4s ease-out 0.5s forwards;
                    background: ${t.agentCardBg3};
                }
                &:nth-child(4n) { 
                    animation: slideRight 0.4s ease-out 0.55s forwards;
                    background: ${t.agentCardBg4};
                }
                
                &::before {
                    content: '';
                    position: absolute;
                    top: 0;
                    left: 0;
                    width: 25%;
                    height: 25%;
                    background: linear-gradient(135deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
                    background-size: 200% 200%;
                    animation: gradient-shift 5s linear infinite;
                    z-index: 2;
                    clip-path: polygon(0 0, 100% 0, 100% 2px, 2px 2px, 2px 100%, 0 100%);
                }
                
                &::after {
                    content: '';
                    position: absolute;
                    bottom: 0;
                    right: 0;
                    width: 25%;
                    height: 25%;
                    background: linear-gradient(315deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
                    background-size: 200% 200%;
                    animation: gradient-shift 5s linear infinite reverse;
                    z-index: 2;
                    clip-path: polygon(100% 100%, 0 100%, 0 calc(100% - 2px), calc(100% - 2px) calc(100% - 2px), calc(100% - 2px) 0, 100% 0);
                }

                
                @keyframes gradient-shift {
                    0% {
                        background-position: 0% center;
                    }
                    100% {
                        background-position: 200% center;
                    }
                }
                
                @keyframes bounce {
                    0%, 100% { transform: translateY(0); }
                    50% { transform: translateY(-8px); }
                }
                
                &:hover {
                    transform: translateY(-6px);
                    box-shadow: 0 12px 32px rgba(102, 126, 234, 0.15);
                    border-color: rgba(102, 126, 234, 0.3);
                    
                    .ant-avatar {
                        animation: bounce 0.5s ease;
                    }
                }
                
                .card-header {
                    height: 10px;
                    position: relative;
                    background: ${t.colorBgContainer};
                    border-bottom: 0px;
                }



                .ant-card-body {
                    padding: 24px 24px 47px;
                    height: 160px;
                    
                    .ant-card-meta {
                        &-avatar {
                            padding-right: 16px;
                        }
                        
                        &-detail {
                            .ant-card-meta-title {
                                color: ${t.pageHeaderTitleColor};
                                font-family: ${t.fontFamily} !important;
                                font-size: 17px;
                                font-weight: 500;
                                margin-bottom: 4px;
                            }
                            
                            .ant-card-meta-description {
                                color: ${t.agentCardTextColor||t.colorTextSecondary};
                                font-family: ${t.fontFamily} !important;
                                font-size: 13px;
                                line-height: 1.7;
                            }
                        }
                    }
                }
                
                .floating-actions {
                    position: absolute;
                    bottom: 0px;
                    left: 12px;
                    display: flex;
                    gap: 8px;
                    z-index: 3;
                    
                    .floating-btn {
                        width: 36px;
                        height: 36px;
                        border-radius: 50%;
                        background: transparent;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        cursor: pointer;
                        transition: all 0.3s ease;
                        border: none;
                        
                        .anticon {
                            color: ${t.colorTextTertiary};
                            font-size: 16px;
                            transition: all 0.2s ease;
                        }
                        
                        &:hover {
                            transform: scale(1.1);
                            
                            .anticon {
                                color: #667eea;
                            }
                        }
                    }
                }
                
                .card-label {
                    position: absolute;
                    bottom: 4px;
                    right: 12px;
                    height: 36px;
                    background: transparent;
                    z-index: 3;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 10px;
                    color: ${t.colorTextTertiary};
                    font-weight: 400;
                    text-transform: uppercase;
                    user-select: none;
                    pointer-events: none;
                }
                
                .card-public-label {
                    position: absolute;
                    top: 16px;
                    right: 16px;
                    padding: 4px 10px;
                    background: transparent;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    border-radius: 12px;
                    z-index: 3;
                    font-size: 11px;
                    color: ${t.pageHeaderTitleColor};
                    font-weight: 500;
                    text-transform: uppercase;
                    user-select: none;
                    pointer-events: none;
                    letter-spacing: 0.5px;
                }
            }
        }
    `,avatar:n`
        background: linear-gradient(135deg, #3f60f4 0%,#6d7c9d 30%, #baa7ef 60%, #764ba2 100%);
        font-weight: 300;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
        font-size: 12px;
        color: white;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        user-select: none;
        pointer-events: none;
        font-family: 'Showcard Gothic', 'Arial Black', sans-serif;
        letter-spacing: 1px;
        text-transform: uppercase;
        
        &::before {
            content: '';
            position: absolute;
            width: 20px;
            height: 20px;
            background: rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            top: 10%;
            left: 10%;
            animation: orbit 4s linear infinite;
        }
        
        &::after {
            content: '';
            position: absolute;
            width: 15px;
            height: 15px;
            background: rgba(255, 255, 255, 0.2);
            border-radius: 50%;
            bottom: 15%;
            right: 15%;
            animation: orbit 3s linear infinite reverse;
        }
        
        @keyframes orbit {
            0% { transform: rotate(0deg) translateX(15px) rotate(0deg); }
            100% { transform: rotate(360deg) translateX(15px) rotate(-360deg); }
        }
    `})),ji=new Set(qt.filter(t=>t.xtermOnly).map(t=>t.backend)),Si=new Set(qt.map(t=>t.backend)),{Meta:rl}=na;function Ci({onHandleJump:t,agents:n}){const{t:p}=Ze(),{styles:o,cx:r}=wi(),i=Ca(),[d,s]=a.useState(!1),[x,g]=a.useState(null),[w,k]=a.useState(""),_=M=>{g(M),s(!0)},y=M=>{t("agent",M)},j=["ALPHA","BETA","GAMMA","DELTA","EPSILON","ZETA","ETA","THETA"],E=n.filter(M=>!ji.has(M.name)&&Si.has(M.name)).filter(M=>{if(!w)return!0;const v=w.toLowerCase(),C=M.name.replace(/Agent/gi,"").trim();return(M.fullName||M.name||"").toLowerCase().includes(v)||(M.description||"").toLowerCase().includes(v)||(M.introduction||"").toLowerCase().includes(v)||C.toLowerCase().includes(v)});return e.jsxs("div",{className:o.agentContainer,children:[e.jsxs("div",{className:"agent-header",children:[e.jsx("span",{style:{flexShrink:0},children:p("genAi.agents")}),e.jsx(it,{prefix:e.jsx(ta,{style:{color:"#888"}}),placeholder:p("genAi.searchAgents"),allowClear:!0,value:w,onChange:M=>k(M.target.value),style:{width:220}})]}),e.jsx("div",{className:"agent-flex",children:E.map((M,v)=>{var C;return e.jsxs(na,{hoverable:!0,cover:e.jsx("div",{className:"card-header"}),children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",minHeight:"120px"},children:[e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:"16px"},children:[e.jsx(Jn,{className:o.avatar,size:52,style:{flexShrink:0},children:M.avatar||M.name.replace(/Agent/gi,"").trim()}),e.jsx("div",{style:{flex:1,minWidth:0},children:e.jsx("div",{style:{fontSize:"15px",fontWeight:500,marginBottom:"4px",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:i.colorTextDefineAgentName},children:M.fullName||M.name})})]}),e.jsx("div",{style:{flex:1,maxHeight:"66px",overflow:"hidden",textOverflow:"ellipsis",fontSize:"12px",lineHeight:1.7,paddingLeft:"68px",marginTop:"6px",color:i.colorTextDefineAgentDesc},children:M.introduction||((C=M.description)==null?void 0:C.substring(0,90))+"..."}),e.jsx(Ct,{style:{position:"absolute",bottom:"47px",left:"5%",right:"5%",width:"90%",margin:0,opacity:.5,minWidth:"unset"}})]}),e.jsx("div",{className:"card-label",children:M.releaseTime||j[v%j.length]}),e.jsx("div",{className:"card-public-label",children:M.visibility||"Public"}),e.jsxs("div",{className:"floating-actions",children:[e.jsx("div",{className:"floating-btn",onClick:u=>{u.stopPropagation(),y(M.key_word)},children:e.jsx(ka,{})}),e.jsx("div",{className:"floating-btn",onClick:u=>{u.stopPropagation(),_(M)},children:e.jsx(uo,{})})]})]},M.id)})}),e.jsx(tt,{title:null,open:d,onCancel:()=>s(!1),footer:null,width:600,children:x&&e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:"16px"},children:[e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:"16px"},children:[e.jsx(Jn,{className:o.avatar,size:64,children:x.avatar||x.name.replace(/Agent/gi,"").trim()}),e.jsxs("div",{style:{flex:1,display:"flex",flexDirection:"column"},children:[e.jsx("h3",{style:{margin:0},children:x.fullName||x.name}),x.releaseTime&&e.jsx("div",{style:{fontSize:"13px",color:"#888",marginTop:"4px"},children:x.releaseTime})]})]}),e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:"12px"},children:[e.jsxs("div",{children:[e.jsx("div",{style:{fontSize:"16px",fontWeight:"bold",marginBottom:"4px"},children:"✍️ Author:"}),e.jsx("div",{children:x.author||"N/A"})]}),e.jsxs("div",{children:[e.jsx("div",{style:{fontSize:"16px",fontWeight:"bold",marginBottom:"4px"},children:"📝 Description:"}),e.jsx("div",{dangerouslySetInnerHTML:{__html:x.description}})]}),e.jsxs("div",{children:[e.jsx("div",{style:{fontSize:"16px",fontWeight:"bold",marginBottom:"4px"},children:"👨‍💻 Developer:"}),e.jsx("div",{children:x.developer||"N/A"})]}),e.jsxs("div",{children:[e.jsx("div",{style:{fontSize:"16px",fontWeight:"bold",marginBottom:"4px"},children:"🤝 Contributor:"}),e.jsx("div",{children:x.contributor||"N/A"})]}),e.jsxs("div",{children:[e.jsx("div",{style:{fontSize:"16px",fontWeight:"bold",marginBottom:"4px"},children:"📦 Status:"}),e.jsx("div",{children:x.visibility==="Public"?e.jsx("span",{children:"Public - Fully operational and ready for use"}):e.jsx("span",{children:"Develop - Under development, may have issues. Please use the rate button below answers if you encounter any problems."})})]})]})]})})]})}const ki=ot(({token:t,css:n})=>({agentContainer:n`
        margin: 0 auto;
        width: 75vw;
        height: calc(100vh - 120px);
        overflow-y: auto;
        scrollbar-width: none;
        &::-webkit-scrollbar { display: none; }
        animation: slideInFromRight 0.35s ease-out forwards;
        
        @keyframes slideInFromRight {
            from {
                opacity: 0;
                transform: translateX(30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .agent-header {
            height: 80px;
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            font-size: 18px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${t.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin-bottom: 24px;
            border-bottom: 1px solid ${t.colorBorder};
            color: ${t.pageHeaderTitleColor};
        }

        .agent-flex {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            max-width: 980px;
            margin: 0 auto;

            .ant-card {
                position: relative;
                transition: all 0.3s ease;
                background: ${t.colorBgLayout};
                border: 1px solid rgba(128, 128, 128, 0.12);
                border-radius: 12px;
                overflow: hidden;
                min-height: 220px;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
                opacity: 0;
                
                @keyframes slideUp {
                    from { opacity: 0; transform: translateY(30px); }
                    to { opacity: 1; transform: translateY(0); }
                }
                
                @keyframes slideLeft {
                    from { opacity: 0; transform: translateX(30px); }
                    to { opacity: 1; transform: translateX(0); }
                }
                
                @keyframes slideRight {
                    from { opacity: 0; transform: translateX(-30px); }
                    to { opacity: 1; transform: translateX(0); }
                }
                
                @keyframes scaleIn {
                    from { opacity: 0; transform: scale(0.85); }
                    to { opacity: 1; transform: scale(1); }
                }
                
                &:nth-child(4n+1) { 
                    animation: slideUp 0.4s ease-out 0.4s forwards;
                    background: ${t.agentCardBg1};
                }
                &:nth-child(4n+2) { 
                    animation: slideLeft 0.4s ease-out 0.45s forwards;
                    background: ${t.agentCardBg2};
                }
                &:nth-child(4n+3) { 
                    animation: scaleIn 0.4s ease-out 0.5s forwards;
                    background: ${t.agentCardBg3};
                }
                &:nth-child(4n) { 
                    animation: slideRight 0.4s ease-out 0.55s forwards;
                    background: ${t.agentCardBg4};
                }
                
                @keyframes gradient-shift {
                    0% {
                        background-position: 0% center;
                    }
                    100% {
                        background-position: 200% center;
                    }
                }
                
                &::before {
                    content: '';
                    position: absolute;
                    top: 0;
                    left: 0;
                    width: 25%;
                    height: 25%;
                    background: linear-gradient(135deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
                    background-size: 200% 200%;
                    animation: gradient-shift 5s linear infinite;
                    z-index: 2;
                    clip-path: polygon(0 0, 100% 0, 100% 2px, 2px 2px, 2px 100%, 0 100%);
                }
                
                &::after {
                    content: '';
                    position: absolute;
                    bottom: 0;
                    right: 0;
                    width: 25%;
                    height: 25%;
                    background: linear-gradient(315deg, #2f25fd 0%, #86569a 20%, #5330ed 40%, #627302 60%, #03bdf0 80%, #2f25fd 100%);
                    background-size: 200% 200%;
                    animation: gradient-shift 5s linear infinite reverse;
                    z-index: 2;
                    clip-path: polygon(100% 100%, 0 100%, 0 calc(100% - 2px), calc(100% - 2px) calc(100% - 2px), calc(100% - 2px) 0, 100% 0);
                }
                
                @keyframes bounce {
                    0%, 100% { transform: translateY(0); }
                    50% { transform: translateY(-8px); }
                }
                
                &:hover {
                    transform: translateY(-6px);
                    box-shadow: 0 12px 32px rgba(102, 126, 234, 0.15);
                    border-color: rgba(102, 126, 234, 0.3);
                }
                
                .card-header {
                    height: 10px;
                    background: ${t.colorBgContainer};
                }

                .ant-card-body {
                    padding: 24px 24px 47px;
                }
                
                .floating-actions {
                    position: absolute;
                    bottom: 0px;
                    left: 12px;
                    display: flex;
                    gap: 8px;
                    z-index: 3;
                    
                    .floating-btn {
                        width: 36px;
                        height: 36px;
                        border-radius: 50%;
                        background: transparent;
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        cursor: pointer;
                        transition: all 0.3s ease;
                        
                        .anticon {
                            color: ${t.colorTextTertiary};
                            font-size: 16px;
                            transition: all 0.2s ease;
                        }
                        
                        &:hover {
                            transform: scale(1.1);
                            
                            .anticon {
                                color: #667eea;
                            }
                        }
                    }
                }
                
                .card-public-label {
                    position: absolute;
                    top: 16px;
                    right: 16px;
                    padding: 4px 10px;
                    background: transparent;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    border-radius: 12px;
                    z-index: 3;
                    font-size: 11px;
                    color: ${t.pageHeaderTitleColor};
                    font-weight: 500;
                    text-transform: uppercase;
                    user-select: none;
                    pointer-events: none;
                    letter-spacing: 0.5px;
                    
                    &.pending {
                        background-color: #faad14;
                        color: #fff;
                        border-color: #faad14;
                    }
                    
                    &.rejected {
                        background-color: #ff4d4f;
                        color: #fff;
                        border-color: #ff4d4f;
                    }
                }
            }
        }
    `,headerActions:n`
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
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
      
      button {
        border: 1px solid transparent !important;
        background: ${t.primaryGradient};
        background-size: 100% auto !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        
        span {
          width: 100% !important;
          height: 100% !important;
          display: flex !important;
          align-items: center !important;
          justify-content: center !important;
          text-align: center;
          color: white !important;
          -webkit-text-fill-color: white !important;
          background: none !important;
          -webkit-background-clip: unset !important;
          background-clip: unset !important;
        }
        
        &:hover {
          background: ${t.primaryGradient} !important;
          background-size: 100% auto !important;
          border: 1px solid transparent !important;
          transform: translateY(-2px) !important;
          box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
        }
        
        &:active {
          transform: translateY(0) !important;
          box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
        }
        
        &.delete-btn {
          background: transparent !important;
          border: 1px solid ${t.colorBorder} !important;
          animation: none !important;
          
          &:hover {
            background: transparent !important;
            border: 1px solid #ff4d4f !important;
            animation: none !important;
            
            span {
              color: #ff4d4f !important;
              -webkit-text-fill-color: #ff4d4f !important;
            }
          }
          
          span {
            color: ${t.colorText} !important;
            -webkit-text-fill-color: ${t.colorText} !important;
          }
        }
        
        &.delete-active {
          background: transparent !important;
          border: 1px solid #ff4d4f !important;
          animation: none !important;
          
          &:hover {
            background: transparent !important;
            border: 1px solid #ff4d4f !important;
            animation: none !important;
          }
          
          span {
            color: #ff4d4f !important;
            -webkit-text-fill-color: #ff4d4f !important;
          }
        }
      }
    `,pendingBadge:n`
      position: absolute;
      top: 16px;
      right: 16px;
      background-color: #faad14;
      color: #fff;
      padding: 4px 10px;
      border-radius: 12px;
      font-size: 11px;
      font-weight: 500;
      z-index: 10;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    `,cardContent:n`
      display: flex;
      flex-direction: column;
      margin-top: 14px;
      width: 100%;
    `,cardTitle:n`
      font-size: 16px;
      font-weight: 500;
      color: ${t.colorTextDefineAgentName};
      white-space: nowrap;
      width: 100%;
      user-select: none;
    `,cardDescription:n`
      max-height: 66px;
      overflow: hidden;
      text-overflow: ellipsis;
      font-size: 13px;
      line-height: 1.2;
      color: ${t.colorTextDefineAgentDesc};
      white-space: pre-wrap;
      width: 100%;
      margin-top: 12px;
    `,cardDivider:n`
      position: absolute;
      bottom: 41px;
      left: 20px;
      right: 20px;
      margin: 5px 0;
      opacity: 0.5;
      width: auto;
    `,modalLabel:n`
      display: block;
      margin-bottom: 8px;
      font-weight: 500;
    `,modalItemsHeader:n`
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 8px;
    `,modalItemRow:n`
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    `,modalItemContent:n`
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 4px;
      width: 100%;
    `,modalItemLabel:n`
      font-size: 12px;
      color: #888;
    `,removeIcon:n`
      color: red;
      font-size: 20px;
      cursor: pointer;
      margin-top: 24px;
    `,detailModal:n`
      display: flex;
      flex-direction: column;
      gap: 16px;
    `,detailTitle:n`
      margin: 0;
    `,detailSectionTitle:n`
      font-size: 16px;
      font-weight: bold;
      margin-bottom: 4px;
    `,detailContent:n`
      white-space: pre-wrap;
      background-color: ${t.colorBgContainer};
      padding: 12px;
      border-radius: 4px;
    `,modalContainer:n`
      display: flex;
      flex-direction: column;
      gap: 16px;
    `,modalTitle:n`
      margin: 0;
    `,modalSections:n`
      display: flex;
      flex-direction: column;
      gap: 12px;
    `,modalSectionTitle:n`
      font-size: 16px;
      font-weight: bold;
      margin-bottom: 4px;
    `,modalPromptContent:n`
      white-space: pre-wrap;
      line-height: 2;
      padding-left: 1em;
    `,customInput:n`
      background: ${t.colorBgLayout} !important;
      border-color: #d9d9d9 !important;
      font-size: 12px !important;
      
      & textarea {
        font-size: 12px !important;
      }
    `,customSelect:n`
      & .ant-select-selector {
        background: ${t.colorBgLayout} !important;
        border-color: #d9d9d9 !important;
      }
    `,addPromptBtn:n`
      /* 样式已在 headerActions 中定义 */
    `,modalOkBtn:n`
      @keyframes gradient-shift {
        0% {
          background-position: 0% center;
        }
        100% {
          background-position: 200% center;
        }
      }
      
      &.ant-btn-primary {
        border: 1px solid transparent !important;
        background: ${t.primaryGradient} !important;
        background-size: 200% auto !important;
        animation: gradient-shift 10s linear infinite !important;
        transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        
        span {
          width: 100% !important;
          height: 100% !important;
          display: flex !important;
          align-items: center !important;
          justify-content: center !important;
          color: white !important;
          -webkit-text-fill-color: white !important;
          background: none !important;
          -webkit-background-clip: unset !important;
          background-clip: unset !important;
        }
        
        &:hover {
          background: ${t.primaryGradient} !important;
          background-size: 200% auto !important;
          animation: gradient-shift 1s linear infinite !important;
          border: 1px solid transparent !important;
          transform: translateY(-2px) !important;
          box-shadow: 0 4px 12px rgba(6, 94, 235, 0.3) !important;
        }
        
        &:active {
          transform: translateY(0) !important;
          box-shadow: 0 2px 6px rgba(6, 94, 235, 0.2) !important;
        }
      }
    `,deleteModeBtn:n`
      border: 1px solid #4762f9 !important;
      color: #4762f9 !important;
      
      .anticon {
        color: #4762f9 !important;
      }
      
      &:hover {
        border-color: #4762f9 !important;
        color: #4762f9 !important;
        background: transparent !important;
        
        .anticon {
          color: #4762f9 !important;
        }
      }
    `,headerDeleteBtn:n`
      display: inline-flex !important;
      align-items: center !important;
      justify-content: center !important;
      
      .ant-btn-icon {
        margin-inline-end: 8px !important;
      }
    `}));function Ni({prompts:t,onRefresh:n,onHandleJump:p}){var ae,je;const{t:o}=Ze(),{styles:r}=ki();Ca();const[i,d]=a.useState(!1),[s,x]=a.useState(null),[g,w]=a.useState(!1),[k,_]=a.useState(!1),[y,j]=a.useState(!1),[E,M]=a.useState(""),[v,C]=a.useState(null),[u,m]=a.useState({name:"",description:"",visibility:"private",promptItems:[""]}),[T,f]=a.useState({name:0,description:0,items:[0]}),[D,I]=a.useState({name:"",description:"",visibility:"private",promptItems:[""]}),[h,$]=a.useState({name:0,description:0,items:[0]}),z=xn("userInfo"),b=z?JSON.parse(z):{},O=b==null?void 0:b.eid,Z=(b==null?void 0:b.solu_group)==="Solu-Group101",ie=L=>["","1️⃣","2️⃣","3️⃣","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣"][L]||`${L}.`,se=L=>{if(!L)return L;const K=L.charAt(0);return/[a-z]/.test(K)?K.toUpperCase()+L.slice(1):L},N=async L=>{try{(await Tr({id:L,eid:O})).code===200?(ve.success(o("genAi.prompt.deleteSuccess")),j(!1),n==null||n()):ve.error(o("genAi.prompt.deleteFailed"))}catch{ve.error(o("genAi.prompt.deleteFailed"))}},B=L=>{p==null||p("prompt",L)},P=()=>{if(D.promptItems.length>=6){ve.error(o("genAi.prompt.maxItems",{max:6}));return}I(L=>({...L,promptItems:[...L.promptItems,""]})),$(L=>({...L,items:[...L.items,0]}))},Q=L=>{I(K=>({...K,promptItems:K.promptItems.filter((Y,fe)=>fe!==L)})),$(K=>({...K,items:K.items.filter((Y,fe)=>fe!==L)}))},oe=(L,K)=>{const Y=K.length;I(fe=>{const De=[...fe.promptItems];return De[L]=K,{...fe,promptItems:De}}),$(fe=>{const De=[...fe.items];return De[L]=Y,{...fe,items:De}})},Le=async()=>{if(!D.name.trim()){ve.error(o("genAi.prompt.enterName"));return}if(D.name.trim().length>25){ve.error(o("genAi.prompt.nameMax",{max:25}));return}if(D.description.trim()&&D.description.trim().length>100){ve.error(o("genAi.prompt.descMax",{max:100}));return}const L=D.promptItems.filter(Re=>Re.trim());if(L.length===0){ve.error(o("genAi.prompt.addItem"));return}for(let Re=0;Re<L.length;Re++)if(L[Re].trim().length>200){ve.error(o("genAi.prompt.itemMax",{index:Re+1,max:200}));return}const K=xn("userInfo"),Y=K?JSON.parse(K):{},fe=(Y==null?void 0:Y.eid)||"unknown",De=L.map((Re,ye)=>`${ie(ye+1)} ${Re}`);try{(await _r({name:D.name,description:D.description,eid:fe,public:D.visibility==="public",prompt:De.join(`
`)})).code===200?(ve.success(o("genAi.prompt.addSuccess")),w(!1),I({name:"",description:"",visibility:"private",promptItems:[""]}),n==null||n()):ve.error(o("genAi.prompt.addFailed"))}catch{ve.error(o("genAi.prompt.addFailed"))}},ue=()=>{w(!1),I({name:"",description:"",visibility:"private",promptItems:[""]}),$({name:0,description:0,items:[0]})},ce=L=>{var fe,De;const K=((fe=L.content)==null?void 0:fe.split(`
`).map(Re=>Re.replace(/^[0-9️⃣]+\.?\s*/,"")))||[""],Y=((De=L.backup_prompt)==null?void 0:De.split(`
`).map(Re=>Re.replace(/^[0-9️⃣]+\.?\s*/,"")))||null;C(L),m({name:L.name,description:L.description||"",visibility:L.public===1?"public":"private",promptItems:K,originalData:{name:L.name,description:L.description||"",visibility:L.public===1?"public":"private",promptItems:K},backupData:L.backup_name?{name:L.backup_name,description:L.backup_description||"",promptItems:Y}:null}),f({name:L.name.length,description:(L.description||"").length,items:K.map(Re=>Re.length)}),_(!0)},G=()=>{_(!1),C(null),m({name:"",description:"",visibility:"private",promptItems:[""]}),f({name:0,description:0,items:[0]})},ee=(L,K)=>{const Y=K.length;m(fe=>{const De=[...fe.promptItems];return De[L]=K,{...fe,promptItems:De}}),f(fe=>{const De=[...fe.items];return De[L]=Y,{...fe,items:De}})},le=()=>{if(u.promptItems.length>=6){ve.error(o("genAi.prompt.maxItems",{max:6}));return}m(L=>({...L,promptItems:[...L.promptItems,""]})),f(L=>({...L,items:[...L.items,0]}))},de=L=>{m(K=>({...K,promptItems:K.promptItems.filter((Y,fe)=>fe!==L)})),f(K=>({...K,items:K.items.filter((Y,fe)=>fe!==L)}))},we=async()=>{if(!u.name.trim()){ve.error(o("genAi.prompt.enterName"));return}if(u.name.trim().length>25){ve.error(o("genAi.prompt.nameMax",{max:25}));return}if(u.description.trim()&&u.description.trim().length>100){ve.error(o("genAi.prompt.descMax",{max:100}));return}const L=u.promptItems.filter(Ae=>Ae.trim());if(L.length===0){ve.error(o("genAi.prompt.addItem"));return}for(let Ae=0;Ae<L.length;Ae++)if(L[Ae].trim().length>300){ve.error(o("genAi.prompt.itemMax",{index:Ae+1,max:300}));return}const K=u.originalData,Y=v.is_active===-1,fe=v.public===1&&v.is_active===1;if(!(u.name!==K.name||u.description!==K.description||u.visibility!==K.visibility||JSON.stringify(u.promptItems)!==JSON.stringify(K.promptItems)||Y||fe)){ve.warning(o("genAi.prompt.noChanges"));return}const Re=L.map((Ae,Oe)=>`${ie(Oe+1)} ${Ae}`),ye=v.public===0&&u.visibility==="public",$e=v.public===1&&u.visibility==="private";try{(await zr({id:v.id,name:u.name,description:u.description,eid:O,public:u.visibility==="public",prompt:Re.join(`
`)})).code===200?(fe&&u.visibility==="public"?ve.success(o("genAi.prompt.submitApproval")):ye?ve.success(o("genAi.prompt.submitPublic")):$e?ve.success(o("genAi.prompt.changedPrivate")):ve.success(o("genAi.prompt.updateSuccess")),_(!1),C(null),m({name:"",description:"",visibility:"private",promptItems:[""]}),f({name:0,description:0,items:[0]}),await(n==null?void 0:n())):ve.error(o("genAi.prompt.updateFailed"))}catch{ve.error(o("genAi.prompt.updateFailed"))}},me=async L=>{try{(await Nr({id:L,eid:O})).code===200?(ve.success(o("genAi.prompt.approveSuccess")),n==null||n()):ve.error(o("genAi.prompt.approveFailed"))}catch{ve.error(o("genAi.prompt.approveFailed"))}},be=async L=>{try{(await $r({id:L,eid:O})).code===200?(ve.success(o("genAi.prompt.rejectSuccess")),n==null||n()):ve.error(o("genAi.prompt.rejectFailed"))}catch{ve.error(o("genAi.prompt.rejectFailed"))}};return e.jsxs("div",{className:r.agentContainer,children:[e.jsxs("div",{className:"agent-header",children:[o("genAi.prompts"),e.jsxs("div",{className:r.headerActions,children:[e.jsx(Be,{type:"primary",icon:e.jsx(hn,{}),onClick:()=>w(!0),className:r.addPromptBtn,children:o("genAi.prompt.addPrompt")}),e.jsx(Be,{type:"text",icon:e.jsx(Ut,{}),onClick:()=>j(!y),className:`delete-btn ${y?"delete-active":""}`,children:o(y?"genAi.prompt.cancelDelete":"genAi.delete")}),e.jsx(it,{prefix:e.jsx(ta,{style:{color:"#888"}}),placeholder:o("genAi.prompt.searchPlaceholder"),allowClear:!0,value:E,onChange:L=>M(L.target.value),style:{width:200,height:36}})]})]}),e.jsx("div",{className:"agent-flex",children:t.filter(L=>{if(!E)return!0;const K=E.toLowerCase();return(L.name||"").toLowerCase().includes(K)||(L.description||"").toLowerCase().includes(K)}).map((L,K)=>e.jsxs(na,{hoverable:!0,cover:e.jsx("div",{className:"card-header"}),children:[e.jsx("div",{className:`card-public-label ${L.is_active===-1&&L.eid===O?"rejected":L.public===1&&L.is_active===0&&(Z||L.eid===O)?"pending":""}`,children:L.is_active===-1&&L.eid===O?o("genAi.prompt.publicRejected"):L.public===1&&L.is_active===0&&(Z||L.eid===O)?o("genAi.prompt.pendingApproval"):L.public===1?o("genAi.prompt.publicLabel"):o("genAi.prompt.privateLabel")}),e.jsxs("div",{className:r.cardContent,children:[e.jsx("div",{className:r.cardTitle,children:se(L.name)}),e.jsx("div",{className:r.cardDescription,children:L.description||o("genAi.prompt.noDescription")})]}),e.jsxs("div",{style:{position:"absolute",bottom:"46px",left:"24px",right:"24px",fontSize:"12px",color:"#888"},children:[o("genAi.prompt.createdBy")," ",L.user_name||o("genAi.prompt.unknown")," - ",L.eid]}),e.jsx("div",{style:{position:"absolute",bottom:"34px",left:"0",right:"0",paddingLeft:"24px",paddingRight:"24px"},children:e.jsx(Ct,{style:{margin:"5px 0",opacity:.5}})}),e.jsxs("div",{className:"floating-actions",children:[e.jsx("div",{className:"floating-btn",onClick:Y=>{Y.stopPropagation(),B(L)},children:e.jsx(ka,{})}),Z&&L.public===1&&L.is_active===0&&e.jsxs(e.Fragment,{children:[e.jsx("div",{className:"floating-btn",style:{color:"#52c41a"},onClick:Y=>{Y.stopPropagation(),tt.confirm({title:o("genAi.prompt.approveTitle"),content:o("genAi.prompt.approveContent",{name:L.name}),onOk:()=>me(L.id)})},children:e.jsx(Xo,{})}),e.jsx("div",{className:"floating-btn",style:{color:"#ff4d4f"},onClick:Y=>{Y.stopPropagation(),tt.confirm({title:o("genAi.prompt.rejectTitle"),content:o("genAi.prompt.rejectContent",{name:L.name}),onOk:()=>be(L.id)})},children:e.jsx(ho,{})})]}),e.jsx("div",{className:"floating-btn",onClick:Y=>{Y.stopPropagation(),x(L),d(!0)},children:e.jsx(uo,{})}),(L.eid===O||Z&&L.public===1)&&e.jsx("div",{className:"floating-btn",onClick:Y=>{Y.stopPropagation(),ce(L)},children:e.jsx(xo,{})}),y&&(L.eid===O&&L.public!==1||Z)&&e.jsx("div",{className:"floating-btn",onClick:Y=>{Y.stopPropagation(),tt.confirm({title:o("genAi.prompt.deleteTitle"),content:o("genAi.prompt.deleteContent",{name:L.name}),onOk:()=>N(L.id)})},children:e.jsx(Ut,{style:{color:"#ff4d4f"}})})]})]},L.id))}),e.jsx(tt,{title:o("genAi.prompt.addModalTitle"),open:g,onOk:Le,onCancel:ue,width:800,okButtonProps:{className:r.modalOkBtn},children:e.jsxs(Ot,{direction:"vertical",style:{width:"100%"},size:"large",children:[e.jsxs("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:"16px"},children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",justifyContent:"space-between",gap:"5px"},children:[e.jsxs("div",{children:[e.jsxs("label",{className:r.modalLabel,children:[o("genAi.prompt.name")," ",o("genAi.prompt.charCount",{count:h.name,max:25})," ",h.name>25&&e.jsx("span",{style:{color:"red"},children:o("genAi.prompt.exceeded")})]}),e.jsx(it,{placeholder:o("genAi.prompt.enterPromptName"),value:D.name,onChange:L=>{const K=L.target.value.length;I(Y=>({...Y,name:L.target.value})),$(Y=>({...Y,name:K}))},status:h.name>25?"error":"",className:r.customInput})]}),e.jsxs("div",{children:[e.jsx("label",{className:r.modalLabel,children:o("genAi.prompt.visibility")}),e.jsxs(Ie,{value:D.visibility,onChange:L=>I(K=>({...K,visibility:L})),style:{width:"100%"},className:r.customSelect,children:[e.jsx(Ie.Option,{value:"public",children:o("genAi.prompt.public")}),e.jsx(Ie.Option,{value:"private",children:o("genAi.prompt.private")})]})]})]}),e.jsxs("div",{style:{display:"flex",flexDirection:"column"},children:[e.jsxs("label",{className:r.modalLabel,children:[o("genAi.prompt.description")," ",o("genAi.prompt.charCount",{count:h.description,max:100})," ",h.description>100&&e.jsx("span",{style:{color:"red"},children:o("genAi.prompt.exceeded")})]}),e.jsx(it.TextArea,{placeholder:o("genAi.prompt.enterDescription"),value:D.description,onChange:L=>{const K=L.target.value.length;I(Y=>({...Y,description:L.target.value})),$(Y=>({...Y,description:K}))},style:{flex:1},status:h.description>100?"error":"",className:r.customInput})]})]}),e.jsxs("div",{children:[e.jsxs("div",{className:r.modalItemsHeader,children:[e.jsxs("label",{style:{fontWeight:500},children:[o("genAi.prompt.promptItems")," ",o("genAi.prompt.maxCharsEach",{max:200})]}),e.jsx(Be,{type:"dashed",icon:e.jsx(hn,{}),onClick:P,size:"small",children:o("genAi.prompt.addItemBtn")})]}),e.jsx("div",{className:r.modalItemRow,children:D.promptItems.map((L,K)=>e.jsxs("div",{className:r.modalItemContent,children:[e.jsxs("div",{className:r.modalItemLabel,children:[o("genAi.prompt.item",{index:K+1})," ",o("genAi.prompt.charCount",{count:h.items[K],max:200})," ",h.items[K]>200&&e.jsx("span",{style:{color:"red"},children:o("genAi.prompt.exceeded")})]}),e.jsx(it.TextArea,{placeholder:o("genAi.prompt.enterItem",{index:K+1}),value:L,onChange:Y=>oe(K,Y.target.value),style:{width:"100%",height:"100px",resize:"none"},status:h.items[K]>200?"error":"",className:r.customInput}),D.promptItems.length>1&&e.jsx(La,{onClick:()=>Q(K),className:r.removeIcon,style:{marginTop:0,alignSelf:"flex-start"}})]},K))})]})]})}),e.jsx(tt,{title:null,open:i,onCancel:()=>d(!1),footer:null,width:600,children:s&&e.jsxs("div",{className:r.modalContainer,children:[e.jsxs("h3",{className:r.modalTitle,children:["✨ ",se(s.name)]}),e.jsxs("div",{className:r.modalSections,children:[e.jsxs("div",{children:[e.jsxs("div",{className:r.modalSectionTitle,children:["📝 ",o("genAi.prompt.description")]}),e.jsx("div",{children:s.description||"N/A"})]}),e.jsxs("div",{children:[e.jsxs("div",{className:r.modalSectionTitle,children:["💬 ",o("genAi.prompt.promptLabel")]}),e.jsx("div",{className:r.modalPromptContent,children:(ae=s.content)==null?void 0:ae.split(`
`).map((L,K)=>{const Y=L.match(/^(\d+)\. (.*)$/);if(Y){const fe=parseInt(Y[1]),De=Y[2];return`${ie(fe)} ${De}`}return L}).join(`
`)})]}),e.jsxs("div",{children:[e.jsxs("div",{className:r.modalSectionTitle,children:["✍️ ",o("genAi.prompt.createdBy")]}),e.jsxs("div",{children:[s.user_name||o("genAi.prompt.unknown")," - ",s.eid]})]}),e.jsxs("div",{children:[e.jsxs("div",{className:r.modalSectionTitle,children:["📦 ",o("genAi.prompt.statusLabel")]}),e.jsx("div",{children:s.public===1&&s.is_active===0&&(Z||s.eid===O)?e.jsx("span",{children:o("genAi.prompt.pendingStatus")}):s.public===1?e.jsx("span",{children:o("genAi.prompt.publicStatus")}):e.jsx("span",{children:o("genAi.prompt.privateStatus")})})]})]})]})}),e.jsx(tt,{title:o("genAi.prompt.editModalTitle"),open:k,onOk:we,onCancel:G,width:800,okButtonProps:{className:r.modalOkBtn},children:e.jsxs(Ot,{direction:"vertical",style:{width:"100%"},size:"large",children:[u.backupData&&Z&&e.jsxs("div",{style:{padding:"12px",backgroundColor:"#fff7e6",border:"1px solid #ffd591",borderRadius:"4px"},children:[e.jsxs("div",{style:{fontWeight:"bold",marginBottom:"8px",color:"#d46b08"},children:["📋 ",o("genAi.prompt.originalVersion")]}),e.jsxs("div",{style:{fontSize:"12px",color:"#595959"},children:[e.jsxs("div",{children:[e.jsx("strong",{children:o("genAi.prompt.name")})," ",u.backupData.name]}),e.jsxs("div",{children:[e.jsx("strong",{children:o("genAi.prompt.description")})," ",u.backupData.description||"N/A"]}),e.jsx("div",{children:e.jsx("strong",{children:o("genAi.prompt.promptItems")})}),e.jsx("div",{style:{marginLeft:"16px",whiteSpace:"pre-wrap"},children:(je=u.backupData.promptItems)==null?void 0:je.map((L,K)=>e.jsxs("div",{children:[K+1,". ",L]},K))})]})]}),e.jsxs("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:"16px"},children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",justifyContent:"space-between",gap:"5px"},children:[e.jsxs("div",{children:[e.jsxs("label",{className:r.modalLabel,children:[o("genAi.prompt.name")," ",o("genAi.prompt.charCount",{count:T.name,max:25})," ",T.name>25&&e.jsx("span",{style:{color:"red"},children:o("genAi.prompt.exceeded")})]}),e.jsx(it,{placeholder:o("genAi.prompt.enterPromptName"),value:u.name,onChange:L=>{const K=L.target.value.length;m(Y=>({...Y,name:L.target.value})),f(Y=>({...Y,name:K}))},status:T.name>25?"error":"",className:r.customInput})]}),((v==null?void 0:v.eid)===O&&((v==null?void 0:v.public)===0||(v==null?void 0:v.is_active)===-1)||Z&&(v==null?void 0:v.public)===1&&(v==null?void 0:v.is_active)===1)&&e.jsxs("div",{children:[e.jsx("label",{className:r.modalLabel,children:o("genAi.prompt.visibility")}),e.jsxs(Ie,{value:u.visibility,onChange:L=>m(K=>({...K,visibility:L})),style:{width:"100%"},className:r.customSelect,children:[e.jsx(Ie.Option,{value:"public",children:o("genAi.prompt.publicPending")}),e.jsx(Ie.Option,{value:"private",children:o("genAi.prompt.private")})]})]})]}),e.jsxs("div",{style:{display:"flex",flexDirection:"column"},children:[e.jsxs("label",{className:r.modalLabel,children:[o("genAi.prompt.description")," ",o("genAi.prompt.charCount",{count:T.description,max:100})," ",T.description>100&&e.jsx("span",{style:{color:"red"},children:o("genAi.prompt.exceeded")})]}),e.jsx(it.TextArea,{placeholder:o("genAi.prompt.enterDescription"),value:u.description,onChange:L=>{const K=L.target.value.length;m(Y=>({...Y,description:L.target.value})),f(Y=>({...Y,description:K}))},style:{flex:1},status:T.description>100?"error":"",className:r.customInput})]})]}),e.jsxs("div",{children:[e.jsxs("div",{className:r.modalItemsHeader,children:[e.jsxs("label",{style:{fontWeight:500},children:[o("genAi.prompt.promptItems")," ",o("genAi.prompt.maxCharsEach",{max:300})]}),e.jsx(Be,{type:"dashed",icon:e.jsx(hn,{}),onClick:le,size:"small",children:o("genAi.prompt.addItemBtn")})]}),e.jsx("div",{className:r.modalItemRow,children:u.promptItems.map((L,K)=>e.jsxs("div",{className:r.modalItemContent,children:[e.jsxs("div",{className:r.modalItemLabel,children:[o("genAi.prompt.item",{index:K+1})," ",o("genAi.prompt.charCount",{count:T.items[K],max:300})," ",T.items[K]>300&&e.jsx("span",{style:{color:"red"},children:o("genAi.prompt.exceeded")})]}),e.jsx(it.TextArea,{placeholder:o("genAi.prompt.enterItem",{index:K+1}),value:L,onChange:Y=>ee(K,Y.target.value),style:{width:"100%",height:"100px",resize:"none"},status:T.items[K]>300?"error":"",className:r.customInput}),u.promptItems.length>1&&e.jsx(La,{onClick:()=>de(K),className:r.removeIcon,style:{marginTop:0,alignSelf:"flex-start"}})]},K))})]})]})})]})}const No=ot(({token:t,css:n})=>({statisticContainerGradeRateCommentCount:n`
            width: 100% !important;
            height: calc(110px - 6px) !important;
            padding: 2px !important;
            margin: 1px !important;
            background-color: ${t.colorBgLayout} !important;
            border-radius: ${t.borderRadius}px;
            color: ${t.colorText} !important;
            border: 1px solid ${t.colorBorder} !important;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 0 10px 0 10px;
                align-items: center;
                height: 35%;
                font-size: 15px;
                box-sizing: border-box;
                color: ${t.colorText} !important;
                font-family: ${t.fontFamily} !important;
            }
            .user-session-content {
                display: flex;
                flex-direction: row;
                font-family: ${t.fontFamily} !important;

                .rate-comment {
                    width: 100% !important;
                    height: 30%;
                    display: flex;
                    flex-direction: column;
                    text-align: center;
                    align-items: center;
                    justify-content: center;
                    box-sizing: border-box;
                    color: ${t.colorText} !important;
                    font-size: 13px;
                    //font-weight: 400 !important;

                    .rate-comment-count {
                        margin-top: 10px;
                        margin-bottom: 10px;
                        font-size: 16px;
                        //font-weight: 380 !important;
                        font-display: auto;
                        box-sizing: border-box;
                        color: ${t.colorText} !important;
                    }
                }
            }
        `,statisticContainerGradeAverage:n`
            width: 100%;
            height: calc(110px - 6px) !important;
            padding: 2px;
            margin: 1px;
            border: 1px solid #dedcdc;
            background-color: white;
            position: relative;
            background-color: ${t.colorBgLayout} !important;
            border-radius: ${t.borderRadius}px;
            color: ${t.colorText} !important;
            border: 1px solid ${t.colorBorder} !important;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 0 10px 0 10px;
                align-items: center;
                height: 30%;
                font-size: 15px;
                box-sizing: border-box;
                //color: ${t.colorText} !important;
                font-family: ${t.fontFamily} !important;
            }

            .user-session-content {
                display: flex;
                flex-direction: row;
                font-family: ${t.fontFamily} !important;

                .rate-comment {
                    width: 100% !important;
                    height: 35%;
                    display: flex;
                    flex-direction: column;
                    text-align: center;
                    align-items: center;
                    justify-content: center;
                    box-sizing: border-box;
                    color: ${t.colorText} !important;
                    font-size: 13px;
                    //font-weight: 400 !important;

                    .rate-comment-count {
                        margin-top: 10px;
                        margin-bottom: 10px;
                        font-size: 16px;
                        //font-weight: 380 !important;
                        font-display: auto;
                        box-sizing: border-box;
                        color: ${t.colorText} !important;
                    }

                    /*
                    .grade-average-rate {
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        background-color: ${t.colorBgLayout} !important;
                        margin-bottom: 10px;

                        .average-rating-container .row span span:not(.rating-number):not(.rating-number *) {
                            font-size: 18px;
                        }

                        .row i {
                            display: none;
                        }

                        .row span span {
                            color: ${t.colorText} !important;
                        }
                    }
                    */
                }
            }


            .eds-gauge tspan {
                //fill: ${t.colorTextSecondary} !important;
                text-anchor: middle;
            }


        `,singleSortingTable:n`
            border: none !important;
            border-collapse: collapse !important;
            font-family: ${t.fontFamily} !important;

            &::after {
                    display: none !important;
                }

            thead {
                border-top: none !important;
                border-bottom: none !important;

                tr {
                    border-top: 1px solid ${t.colorBorder} !important;
                    border-bottom: 1px dashed ${t.colorBorder} !important;
                }

                th {
                    font-size: 13px !important;
                }
            }

            tbody {
                border-top: 1px dashed ${t.colorBorder} !important;
                border-bottom: 1px dashed ${t.colorBorder} !important;

                tr {
                    //font-weight: 400 !important;
                    font-size: 12px !important;
                }
                
            }

            td, th {
                border-top: 1px dashed ${t.colorBorder} !important;
                border-bottom: 1px dashed ${t.colorBorder} !important;
                font-weight: 400 !important;
                text-align: center !important;
            }
        `,statisticContainerGradeRateCommentCountWeek:n`
            width: 100% !important;
            height: 240px !important;
            padding: 2px !important;
            margin: 1px !important;
            background-color: ${t.colorBgLayout} !important;
            color: ${t.colorText} !important;
            border: 1px solid ${t.colorBorder} !important;
            border-radius: ${t.borderRadius}px;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 3px;
                align-items: center;
                height: 10%;
                font-size: 13px;
                box-sizing: border-box;
                color: ${t.colorText} !important;
                font-family: ${t.fontFamily} !important;
            }
            .user-session-content {
                display: flex;
                flex-direction: row;
                .user-session {
                    width: 100% !important;
                    height: 35%;
                    display: flex;
                    flex-direction: column;
                    text-align: center;
                    align-items: center;
                    justify-content: center;
                    color: ${t.colorText} !important;
                    box-sizing: border-box;
                    font-size: 13px;

                    .user-session-count {
                        margin-top: 10px;
                        margin-bottom: 10px;
                        font-size: 18px;
                        font-display: auto;
                        color: ${t.colorText} !important;
                        box-sizing: border-box;
                    }
                }
            }
        `,statisticContainerGradeAllagentGradeVbar:n`
        width: 100%;
        height: 350px;
        padding: 2px;
        margin: 1px;
        padding-left: 10px;
        background-color: ${t.colorBgLayout} !important;
        border-radius: ${t.borderRadius}px;
        color: ${t.colorText} !important;
        border: 1px solid ${t.colorBorder} !important;
        box-sizing: border-box;

        .statistic-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 0 10px 0 10px;
            align-items: center;
            height: 8%;
            font-size: 15px;
            box-sizing: border-box;
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;
        }

        #allagentGradeVbar{
            .chart {
                text {
                    //color: ${t.colorText} !important;
                    //fill: ${t.colorText} !important;
                    font-weight: 400 !important;
                }
                line {
                    //fill: ${t.colorText} !important;
                    //stroke: ${t.colorTextTertiary} !important;
                }
            }
        }

    `,statisticContainerGradeAgentRateCommentStats:n`
        width: 100%;
        height: 400px;
        padding: 2px;
        margin: 1px;
        position: relative;
        background-color: ${t.colorBgLayout} !important;
        border-radius: ${t.borderRadius}px;
        color: ${t.colorText} !important;
        border: 1px solid ${t.colorBorder} !important;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        flex-grow: 0;
        box-sizing: border-box;

        .statistic-donut-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 15px;
            box-sizing: border-box;
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;
            }

        .radio-group {
            label {
                color: ${t.colorText} !important;
                justify-content: center;
                align-items: center;
                &::before {
                    }
            }
        }

        .statistic-donut {
            #agentProportion {
                .chart-legend {
                    display: inline-flex;
                    text-align: center;
                    width: 100%;
                    justify-content: center;

                    .series-group {
                        //display: inline-block;

                        span {
                            //color: ${t.colorText} !important;
                            //background-color: ${t.colorBgLayout} !important;
                        }
                    }
                }

                .chart {
                    width: 100% !important;
                    height: 250px !important;
                    padding: 0 !important;

                    text {
                        //color: ${t.colorText} !important;
                        //fill: ${t.colorText} !important;
                    }
                    line {
                        //fill: ${t.colorText} !important;
                        //stroke: ${t.colorTextTertiary} !important;
                    }
                    .canvas {
                        transform: translate(50%, 120px);
                    }
                }
            }
        }

        .radio-group {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            position: static !important;
            margin-bottom: 30px;
            box-sizing: border-box;
        }
    `,statisticContainerGradeAllagentRateHbar:n`
        width: 100%;
        height: 400px;
        padding: 2px;
        margin: 1px;
        position: relative;
        background-color: ${t.colorBgLayout} !important;
        border-radius: ${t.borderRadius}px;
        color: ${t.colorText} !important;
        border: 1px solid ${t.colorBorder} !important;
        box-sizing: border-box;

        .statistic-feedback-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 15px;
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;

            .feedback-switch {
                position: absolute;
                right: 16px;
                display: flex;
                font-size: 16px;
                width: 100px;
                height: 30px;
                align-items: center;
                justify-content: center;

                .switch {
                    margin: 0;
                }
            }
        }

        #allagentRateHbar {
            background-color: ${t.colorBgLayout} !important;
            //border-radius: ${t.borderRadius}px;
            color: ${t.colorTextSecondary} !important;
            //font-family: "Ericsson Hilda", Helvetica, Arial, sans-serif !important;
            //border: 1px solid ${t.colorBorder} !important;
            box-sizing: border-box;
            justify-content: center;

            .chart-legend {
                display: inline-flex;
                text-align: center;
                width: 100%;
                justify-content: center;

                .series-group {
                    display: inline-block;
                    justify-content: center;
                    align-items: center;

                    span {
                        text-align: center !important;
                        //color: ${t.colorText} !important;
                        //background-color: ${t.colorBgLayout} !important;

                        i,
                        span {
                        text-align: center !important;
                        }
                    }
                }
            }

            .chart {
                width: 100% !important;
                height: 300px !important;
                padding: 0cap !important;

                text {
                    //color: ${t.colorText} !important;
                    //fill: ${t.colorText} !important;
                }
                .tick {
                    line {
                    //fill: ${t.colorText} !important;
                    //stroke: ${t.colorTextTertiary} !important;
                    }
                }

                .canvas {
                    transform: translate(1%, 0);
                    .bar-group .label {
                        color: ${t.colorTextSecondary} !important;
                        font-family: ${t.fontFamily} !important;
                    }
                }
            }
        }

        #statistic-container-basic-rate-radar {
            justify-content: center;
            background-color: ${t.colorBgLayout} !important;
            //border-radius: ${t.borderRadius}px;
            color: ${t.colorTextSecondary} !important;
            //font-family: "Ericsson Hilda", Helvetica, Arial, sans-serif !important;
            //border: 1px solid ${t.colorBorder} !important;
            box-sizing: border-box;

            .chart-legend {
                display: inline-flex;
                text-align: center;
                width: 100%;
                justify-content: center;

                .series-group {
                    display: inline-block;
                    justify-content: center;
                    align-items: center;

                    span {
                        text-align: center !important;
                        //color: ${t.colorText} !important;
                        //background-color: ${t.colorBgLayout} !important;

                        i,
                        span {
                        text-align: center !important;
                        }
                    }
                }
            }

            .chart {
                width: 100% !important;
                height: 300px !important;
                padding: 0cap !important;

                text {
                    //color: ${t.colorText} !important;
                    //fill: ${t.colorText} !important;
                }
                .tick {
                    line {
                    //fill: ${t.colorText} !important;
                    //stroke: ${t.colorTextTertiary} !important;
                    }
                }

                .radar-chart {
                    .container {
                        transform:translate(250px, 120px) !important;
                    }
                }
            }

        }
        `,statisticContainerGradeAllagentRateLine:n`
            width: 100%;
            height: 380px;
            padding: 2px;
            margin-right: 2px;
            padding-left: 10px;
            background-color: ${t.colorBgLayout} !important;
            border-radius: ${t.borderRadius}px;
            color: ${t.colorText} !important;
            //font-family: "Ericsson Hilda", Helvetica, Arial, sans-serif !important;
            border: 1px solid ${t.colorBorder} !important;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 10px;
                align-items: center;
                height: 30px;
                font-size: 15px;
                box-sizing: border-box;
                color: ${t.colorText} !important;
                font-family: ${t.fontFamily} !important;
            }


            #allagentRateLine {
                .chart-legend {
                    display: inline-block;
                    text-align: center;
                    width: 100%;
                    justify-content: center;

                    .series-group {
                        display: inline-flex;
                        justify-content: center;
                        align-items: center;


                        span {
                            text-align: center !important;
                            color: ${t.colorText} !important;
                            background-color: ${t.colorBgLayout} !important;

                            i,
                            span {
                            text-align: center !important;
                            }
                        }
                    }
                }

                .chart {
                    width: 100% !important;
                    height: 100% !important;
                    max-width: 100% !important;
                    max-height: 100% !important;

                    text {
                    color: ${t.colorText} !important;
                    fill: ${t.colorText} !important;
                    }
                    .tick {
                        line {
                        //fill: ${t.colorText} !important;
                        stroke: ${t.colorTextTertiary} !important;
                        }
                    }
                    circle {
                        fill: ${t.colorBgLayout} !important;
                    }

                    .canvas {
                    transform: translate(22, 47);
                    }
                }
            }
        `,fadeInContainer:n`
            @keyframes fadeIn {
                from {
                    opacity: 0;
                }
                to {
                    opacity: 1;
                }
            }
            animation: fadeIn 0.6s ease-in;
            animation-fill-mode: both;
        `})),Xn=new aa({groupBy:null,length:10,offset:5});function $i({agentProportion:t,selectedRateRadio:n,setSelectedRateRadio:p,theme:o}){const{t:r}=Ze(),{styles:i,cx:d}=No();return e.jsxs("div",{className:d(i.statisticContainerGradeAgentRateCommentStats,o),children:[e.jsx("div",{className:"statistic-donut-name",children:r("genAi.agentProportion")}),e.jsx("div",{className:"statistic-donut",children:e.jsx(R.Donut,{id:"agentProportion",data:t,showValue:!0,unit:"Item",colorScale:Xn,legend:{isHidden:!1},showAbsoluteValue:!0})}),e.jsxs("div",{className:"radio-group",children:[e.jsx(R.RadioButton,{id:"rb3",name:"group2",checked:n==="rb3",onChange:s=>{p(s.target.id)},children:r("genAi.rate")}),e.jsx(R.RadioButton,{id:"rb4",name:"group2",checked:n==="rb4",onChange:s=>{p(s.target.id)},children:r("genAi.comment")})]})]})}function Ti({feedbackData:t,agentComment:n,agentRate:p,agentRateTrend:o,aveRateData:r,aveRateHunData:i,rateCount:d,commentCount:s,agentAverageGrade:x,selectedDropdownValue:g,feedbackDataRadar:w,agentRateWeek:k}){const{t:_}=Ze(),{styles:y,cx:j}=No(),[E,M]=a.useState("rb3"),[v,C]=a.useState(p),[u,m]=a.useState(!1),{usedTheme:T}=Gt(),f=a.useRef(null);a.useEffect(()=>{C(E==="rb3"?p:n)},[E]);const D=a.useMemo(()=>T[0]===0?"light":"dark",[T]);return a.useEffect(()=>{const I=document.querySelector("#single-sorting-grade");if(I&&!f.current){const h=new Ko(I,{data:k,columns:[{key:"agent",title:"Agent",sort:"asc",width:"20%",cellStyle:"text-align: center"},{key:"poor",title:"Poor",sort:"none",width:"20%",cellStyle:"text-align: center"},{key:"fair",title:"Fair",sort:"none",width:"20%",cellStyle:"text-align: center"},{key:"good",title:"Good",sort:"none",width:"20%",cellStyle:"text-align: center"},{key:"excellent",title:"Excellent",sort:"none",width:"20%",cellStyle:"text-align: center"},{key:"perfect",title:"Perfect",sort:"none",width:"20%",cellStyle:"text-align: center"}],sortable:!0});h.init(),f.current=h}},[]),e.jsxs("div",{className:"row",children:[e.jsxs("div",{className:"row g-1",children:[e.jsxs("div",{className:"column sm-6",style:{boxSizing:"border-box",display:"flex",gap:"1px",flexWrap:"wrap",flex:1,width:"100%"},children:[e.jsx("div",{className:j("column sm-6",y.fadeInContainer),style:{boxSizing:"border-box",flex:"0 0 calc(50% - 0.5px)"},children:e.jsxs("div",{className:y.statisticContainerGradeRateCommentCount,children:[e.jsx("div",{className:"statistic-name ",children:_("genAi.feedbackCount")}),e.jsxs("div",{className:"user-session-content",children:[e.jsxs("div",{className:"rate-comment",children:[_("genAi.rate"),e.jsx("div",{className:"rate-comment-count ",children:d})]}),e.jsxs("div",{className:"rate-comment",children:[_("genAi.comment"),e.jsx("div",{className:"rate-comment-count",children:s})]})]})]})}),e.jsx("div",{className:j("column sm-6",y.fadeInContainer),style:{boxSizing:"border-box",flex:"0 0 calc(50% - 0.5px)"},children:e.jsxs("div",{className:y.statisticContainerGradeAverage,children:[e.jsx("div",{className:"statistic-name",children:_("genAi.averageGrade")}),e.jsxs("div",{className:"user-session-content",children:[e.jsxs("div",{className:"rate-comment",children:[e.jsx("div",{className:"grade-name",children:_("genAi.grade")}),e.jsx("div",{className:"rate-comment-count",children:r})]}),e.jsxs("div",{className:"rate-comment",children:[e.jsx("div",{className:"grade-name",children:_("genAi.grade")}),e.jsx("div",{className:"rate-comment-count",children:i})]})]})]})}),e.jsx("div",{className:j("sm-12",y.fadeInContainer),style:{boxSizing:"border-box",flex:"0 0 100%",height:"100%",display:"flex",flexDirection:"column"},children:e.jsxs("div",{className:j(y.statisticContainerGradeRateCommentCountWeek),style:{height:"100%",display:"flex",flexDirection:"column",overflow:"hidden"},children:[e.jsx("div",{className:"statistic-name ",children:_("genAi.agentRateWeek")}),e.jsx("table",{id:"single-sorting-grade",className:j("table compact",y.singleSortingTable),style:{marginLeft:"5px",width:"calc(100% - 5px)"}})]})})]}),e.jsx("div",{className:j("column sm-6",y.fadeInContainer),style:{paddingRight:"1px"},children:e.jsxs("div",{className:j(y.statisticContainerGradeAllagentGradeVbar,D),children:[e.jsx("div",{className:"statistic-name",children:_("genAi.agentAverageGrade")}),e.jsx(R.BarChart,{id:"allagentGradeVbar",data:x,vertical:!0,height:240,margin:{left:45},legend:{isHidden:!0},y:{unit:"Grade"}})]})})]}),e.jsxs("div",{className:"row g-1",children:[e.jsx("div",{className:j("column sm-6",y.fadeInContainer),children:e.jsx($i,{agentProportion:v,selectedRateRadio:E,setSelectedRateRadio:M,theme:D})}),e.jsx("div",{className:j("column sm-6",y.fadeInContainer),style:{paddingRight:"1px"},children:e.jsxs("div",{className:j(y.statisticContainerGradeAllagentRateHbar,D),children:[e.jsxs("div",{className:"statistic-feedback-name",children:[e.jsx("span",{children:_("genAi.rateLevelDetail")}),e.jsx("div",{className:"feedback-switch",children:e.jsx(R.Switch,{enabledLabel:"Rador",disabledLabel:"HBar",id:"rateLevelSwith",onChange:I=>{const h=I.target.checked;m(h)}})})]}),u?e.jsx(R.RadarChart,{id:"statistic-container-basic-rate-radar",data:w,height:340,colorScale:Xn,y:{unit:"Rank"},tooltip:{format:{value:"1.0f"}}}):e.jsx(R.BarChart,{id:"allagentRateHbar",data:t,horizontal:!0,stacked:!0,colorScale:Xn,x:{unit:"Shares(%)"}})]})})]}),e.jsx("div",{className:"row g-1",children:e.jsx("div",{className:j("column sm-12",y.fadeInContainer),children:e.jsxs("div",{className:j(y.statisticContainerGradeAllagentRateLine,D),children:[e.jsx("div",{className:"statistic-name ",children:_("genAi.feedbackTrend")}),e.jsx(R.LineChart,{id:"allagentRateLine",data:o,height:200,colorScale:Xn,y:{unit:"Count"},margin:{left:35},x:{tickFormat:g.selectedDropdownValue===0?"%b %d":g.selectedDropdownValue===4?"%y %b":"W%V %y",isTime:!0},tooltip:{format:g.selectedDropdownValue===0?{title:"%d %B",value:"d"}:g.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"Week%V %Y %B %d",value:"d"}},legend:{isTruncated:!1},interpolation:{name:"curve-monotone-x",showMarkers:!0}})]})})})]})}const Ta=ot(({token:t,css:n})=>({dashboard:n`
            display: flex;
            flex-direction: column;
            gap: 12px;
            padding: 4px;
            max-height: calc(100vh - 260px);
            overflow-y: scroll;

            scrollbar-width: thin;
            scrollbar-color: transparent transparent;

            &.scrollVisible {
                scrollbar-color: ${t.colorBorderSecondary} transparent;
            }

            &::-webkit-scrollbar {
                width: 6px;
            }
            &::-webkit-scrollbar-thumb {
                background: transparent;
                border-radius: 3px;
            }
            &.scrollVisible::-webkit-scrollbar-thumb {
                background: ${t.colorBorderSecondary};
            }
            &::-webkit-scrollbar-track {
                background: transparent;
            }
        `,topRow:n`
            display: grid;
            grid-template-columns: 340px 1fr;
            gap: 10px;
            align-items: stretch;
        `,cardRow:n`
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            grid-template-rows: repeat(2, 1fr);
            gap: 10px;
        `,statCard:n`
            position: relative;
            border-radius: 12px;
            border: 1px solid ${t.colorBorderSecondary};
            background: ${t.colorBgContainer};
            padding: 12px 16px 14px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            overflow: hidden;
            min-width: 0;
            cursor: pointer;
            transition: border-color 0.25s, box-shadow 0.25s, transform 0.2s;

            &::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                width: 3px;
                height: 100%;
                background: var(--card-accent, ${t.colorPrimary});
                opacity: 0;
                border-radius: 3px 0 0 3px;
                transition: opacity 0.25s;
            }

            &::after {
                content: '';
                position: absolute;
                bottom: 0;
                left: 16px;
                right: 16px;
                height: 2px;
                border-radius: 2px;
                background: var(--card-accent, ${t.colorPrimary});
                opacity: 0.5;
                transition: opacity 0.25s;
            }

            &:hover {
                border-color: var(--card-accent, ${t.colorPrimary});
                box-shadow: 0 4px 12px rgba(0,0,0,0.08);
                transform: translateY(-2px);
                &::before { opacity: 1; }
                &::after { opacity: 1; }
                .stat-value { color: var(--card-accent, ${t.colorPrimary}); }
            }

            &:focus {
                outline: 1px solid var(--card-accent, ${t.colorPrimary});
                outline-offset: 1px;
            }

            .stat-value {
                font-size: 22px;
                font-weight: 700;
                line-height: 1;
                color: #e6a817;
                font-family: ${t.fontFamily};
                transition: color 0.25s;
            }

            .stat-label {
                font-size: 12px;
                color: ${t.pageHeaderTitleColor};
                font-family: ${t.fontFamily};
                letter-spacing: 0.3px;
                text-transform: uppercase;
                white-space: nowrap;
            }
        `,mainGrid:n`
            display: grid;
            grid-template-columns: 3fr 2fr;
            gap: 10px;
            min-height: 340px;
            align-items: start;
        `,bottomRow:n`
            display: grid;
            grid-template-columns: 1fr 2fr;
            gap: 10px;
        `,middleRow:n`
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 10px;
        `,donutPanel:n`
            min-width: 320px;
            overflow: visible;
            #agentMetricSwitch {
                & ~ span {
                    color: #999 !important;
                }
            }
            .switch span {
                color: #999 !important;
            }
            .panel-body {
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
                position: relative;
                &.scrollable {
                    overflow-y: auto;
                    align-items: stretch;
                    scrollbar-width: thin;
                    scrollbar-color: ${t.colorBorderSecondary} transparent;
                    &::-webkit-scrollbar { width: 6px; }
                    &::-webkit-scrollbar-thumb { background: ${t.colorBorderSecondary}; border-radius: 3px; }
                    &::-webkit-scrollbar-track { background: transparent; }
                }
            }
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${t.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #agentQuestionDonut {
                .legend { display: none !important; }
                table { display: none !important; }
                [class*="legend"] { display: none !important; }
            }
        `,panel:n`
            border-radius: 12px;
            border: 1px solid ${t.colorBorderSecondary};
            background: ${t.colorBgContainer};
            padding: 16px;
            display: flex;
            flex-direction: column;
            overflow: visible;

            .panel-header {
                display: flex;
                align-items: center;
                justify-content: space-between;
                margin-bottom: 12px;

                .panel-title {
                    font-size: 14px;
                    font-weight: 600;
                    color: ${t.colorText};
                    font-family: ${t.fontFamily};
                }

                .panel-actions {
                    display: flex;
                    gap: 12px;
                    align-items: center;
                    overflow: visible;

                    .radioButton label {
                        font-size: 12px;
                        color: ${t.colorTextSecondary} !important;
                    }

                    .switch label {
                        color: #4ECDC4 !important;
                    }
                }
            }

            .panel-body {
                flex: 1;
                min-height: 0;
            }
        `,visitorTrendPanel:n`
            min-width: 0;
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${t.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #visitorCountLine, #kiroQuestionActivityLine, #combinedVisitorLine {
                .chart {
                    text {
                        fill: ${t.colorTextSecondary} !important;
                        font-size: 10px !important;
                        font-weight: 450 !important;
                    }
                }
            }
        `,trendPanel:n`
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${t.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #combinedTrendSwitch, #agentMetricSwitch, #webTrendSwitch, #kiroTrendSwitch {
                & ~ span {
                    color: #999 !important;
                }
            }
            .switch span {
                color: #999 !important;
            }
            #visitorSessionLine, #visitorQuestionLine, #visitorUserLine, #combinedSessionLine, #combinedQuestionLine, #combinedVisitorLine, #combinedVisitorAreaLine, #combinedUserLine, #kiroSessionLine, #kiroQuestionLine, #kiroUserLine, #kiroVisitorLine, #combinedAgentQuestionTrendLine, #kiroAgentQuestionTrendLine, #agentQuestionTrendLine {
                .chart {
                    width: 100% !important;
                    height: 100% !important;
                    text {
                        fill: ${t.colorTextSecondary} !important;
                        font-weight: 450 !important;
                        font-size: 10px !important;
                    }
                }
                .legend {
                    .badge, .item {
                        font-size: 10px !important;
                        transform: scale(0.95);
                    }
                }
                .chart-legend .pill {
                    font-size: 10px !important;
                    transform: scale(0.95);
                    transform-origin: left center;
                    margin-right: -4px !important;
                }
                .chart-legend {
                    gap: 2px !important;
                    .pill {
                        font-size: 10px !important;
                        transform: scale(0.95);
                        transform-origin: left center;
                        margin: 0 -2px !important;
                    }
                }
            }
        `,rightPanel:n`
            .panel-body {
                flex: 1;
                display: flex;
                flex-direction: column;
                justify-content: flex-end;
                padding-bottom: 10px;
            }
            .panel-title {
                font-size: 12px !important;
                font-weight: 450 !important;
                color: ${t.pageHeaderTitleColor} !important;
                text-transform: uppercase;
                letter-spacing: 0.3px;
            }
            #agentQuestionBar, #kiroAgentQuestionBar, #combinedAgentQuestionBar, #combinedAgentuserBar, #combinedAgentquestionBar, #combinedAgentUserBar, #combinedAgentQuestionBar, #combinedAgentSessionBar, #combinedAgentVisitorBar, #kiroAgentUserBar, #kiroAgentSessionBar, #kiroAgentVisitorBar, #webAgentUserBar, #webAgentSessionBar, #webAgentVisitorBar, #combinedPeakHoursBar, #kiroPeakHoursBar, #webPeakHoursBar {
                .chart {
                    text {
                        fill: ${t.colorTextSecondary} !important;
                        font-weight: 450 !important;
                        font-size: 10px !important;
                    }
                }
                .bar-chart .bar-group .label.text.hidden {
                    opacity: 1 !important;
                }
            }
        `,dataTable:n`
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
            font-family: ${t.fontFamily};
            user-select: none;

            thead th {
                font-size: 11px;
                font-weight: 600;
                color: #e6a817;
                text-transform: uppercase;
                letter-spacing: 0.3px;
                padding: 8px 6px;
                text-align: center;
                border-bottom: 1px solid ${t.colorBorderSecondary};
                background: ${t.colorFillSecondary};
                position: sticky;
                top: 0;
                z-index: 1;
            }

            tbody tr {
                transition: background 0.15s;
                &:hover {
                    background: ${t.colorFillSecondary};
                }
            }

            tbody td {
                font-size: 12px;
                padding: 7px 6px;
                text-align: center;
                color: ${t.colorTextSecondary};
                border-bottom: 1px solid ${t.colorBorderSecondary};

                &:first-child {
                    color: ${t.colorText};
                    font-weight: 400;
                }
            }
        `,fadeIn:n`
            @keyframes fadeIn {
                from { opacity: 0; }
                to   { opacity: 1; }
            }
            animation: fadeIn 0.4s ease-out both;
        `,rankItem:n`
            margin-bottom: 1px;
            padding: 1px 6px;
            border-radius: 6px;
            transition: background 0.2s;
            &:hover {
                background: rgba(69, 113, 209, 0.08);
            }
        `,scrollHint:n`
            position: absolute;
            right: 4px;
            font-size: 12px;
            opacity: 0.4;
            cursor: pointer;
            user-select: none;
            span:hover { opacity: 1; }
            animation: bounce 1.5s infinite;
            @keyframes bounce {
                0%, 100% { transform: translateY(0); }
                50% { transform: translateY(3px); }
            }
        `,scrollHintUp:n`
            top: 30px;
        `,scrollHintDown:n`
            bottom: 8px;
        `,sectionTitle:n`
            display: flex;
            align-items: center;
            margin: 16px 0 8px;
            font-size: 11.5px;
            font-weight: 600;
            color: ${t.colorPrimary};
            letter-spacing: 1.5px;
            text-transform: uppercase;
            gap: 8px;
            opacity: 0.9;
            user-select: none;

            &::before {
                content: '';
                width: 14px;
                height: 1.5px;
                border-radius: 1px;
                background: ${t.colorBorderSecondary}80;
            }

            &::after {
                content: '';
                flex: 1;
                height: 1px;
                background: linear-gradient(90deg, ${t.colorBorderSecondary}60 20%, transparent 80%);
                border-radius: 1px;
            }
        `})),_i={"mcg-agent":"moshell-agent","mkr-agent":"moshell-agent","moshell-coder":"moshell-agent",MCG:"moshell-agent",MKR:"moshell-agent",Moshell:"moshell-agent","Moshell Coder":"moshell-agent","MCG Agent":"moshell-agent","MKR Agent":"moshell-agent","Moshell Agent":"moshell-agent",mcg:"moshell-agent",mkr:"moshell-agent",moshell:"moshell-agent","trg agent":"trg-agent","trg-agent":"trg-agent","TRG Agent":"trg-agent",TRG:"trg-agent",trg:"trg-agent","3GPP Agent":"3gpp-agent","3GPP":"3gpp-agent","3gpp":"3gpp-agent"};function vn(t){return _i[t]||t}function mn(t){var i,d,s;if(!((i=t==null?void 0:t.common)!=null&&i.length))return t;const n={},p=t.common,o=((s=(d=t.series)==null?void 0:d[0])==null?void 0:s.values)||[];p.forEach((x,g)=>{const w=vn(x);n[w]=(n[w]||0)+(o[g]||0)});const r=Object.entries(n).sort((x,g)=>g[1]-x[1]);return{common:r.map(([x])=>x),series:[{...t.series[0],values:r.map(([,x])=>x)}]}}function un(t){if(!(t!=null&&t.length))return t;const n=["today","yesterday","twoDaysAgo","threeDaysAgo","fourDaysAgo","fiveDaysAgo","sixDaysAgo","week"],p={};return t.forEach(o=>{const r=vn(o.agent);p[r]?n.forEach(i=>{p[r][i]=(p[r][i]||0)+(o[i]||0)}):p[r]={...o,agent:r}}),Object.values(p).sort((o,r)=>(r.today||0)-(o.today||0)||(r.yesterday||0)-(o.yesterday||0)||(r.twoDaysAgo||0)-(o.twoDaysAgo||0)||(r.threeDaysAgo||0)-(o.threeDaysAgo||0)||(r.fourDaysAgo||0)-(o.fourDaysAgo||0)||(r.fiveDaysAgo||0)-(o.fiveDaysAgo||0)||(r.sixDaysAgo||0)-(o.sixDaysAgo||0)||o.agent.localeCompare(r.agent))}function $o(t){var p;if(!((p=t==null?void 0:t.series)!=null&&p.length))return t;const n={};return t.series.forEach(o=>{const r=vn(o.name);n[r]?n[r]=n[r].map((i,d)=>i+(o.values[d]||0)):n[r]=[...o.values||[]]}),{common:t.common,series:Object.entries(n).map(([o,r])=>({name:o,group:"a",values:r}))}}const Oa=[{key:"agent",title:"Agent"},{key:"today",title:"Today"},{key:"yesterday",title:"-1d"},{key:"twoDaysAgo",title:"-2d"},{key:"threeDaysAgo",title:"-3d"},{key:"fourDaysAgo",title:"-4d"},{key:"fiveDaysAgo",title:"-5d"},{key:"sixDaysAgo",title:"-6d"},{key:"week",title:"Week"}],Wa=["#4571d1","#4ECDC4","#667eea","#f5576c"],Hn=["#4571d1","#4ECDC4","#667eea","#f5576c","#ff9a76","#a29bfe","#00b894","#e17055","#6c5ce7","#fdcb6e","#0984e3","#d63031","#00cec9","#e84393","#2d3436"],on=t=>{var n;return((n=t==null?void 0:t.series)==null?void 0:n.length)>0};function zi({selectedDropdownValue:t,activeTab:n,visitCount:p,webUserCount:o,webUserCountTrend:r,questionCount:i,sessionCount:d,sessionQuestionCount:s,questionForAgent:x,userForAgent:g,sessionForAgent:w,sessionCountTrend:k,questionCountTrend:_,visitCountTrend:y,agentQuestionWeek:j,agentSessionWeek:E,agentUserWeek:M,agentQuestionTrend:v,peakHours:C}){var st,zt,bt,Ge,lt,Ye,kt;const{t:u}=Ze(),{styles:m,cx:T,theme:f}=Ta(),{usedTheme:D}=Gt(),I=a.useMemo(()=>D[0]===1?"dark":"light",[D]),h=a.useMemo(()=>({5:"1D",6:"7D",0:"1M",1:"3M",2:"6M",3:"12M",4:"∞"})[t.selectedDropdownValue]||"",[t]),$=a.useMemo(()=>({5:1,0:30,1:90,2:180,3:360,4:1080})[t.selectedDropdownValue]||30,[t]),z=a.useMemo(()=>new aa({groupBy:null,length:10,offset:5}),[]),[b,O]=a.useState("question"),[J,Z]=a.useState("question"),[ie,se]=a.useState("question"),N=a.useMemo(()=>mn(x),[x]),B=a.useMemo(()=>mn(g),[g]),P=a.useMemo(()=>mn(w),[w]),Q=a.useMemo(()=>un(j),[j]),oe=a.useMemo(()=>un(E),[E]),Le=a.useMemo(()=>un(M),[M]),ue=a.useMemo(()=>$o(v),[v]),ce=((st=N==null?void 0:N.common)==null?void 0:st.length)||0,[G,ee]=a.useState(!0),[le,de]=a.useState(!1),[we,me]=a.useState(!1),[be,ae]=a.useState(!0),[je,L]=a.useState(!1),[K,Y]=a.useState(!1),fe=a.useRef(null),De=a.useRef(null),Re=a.useCallback((ne,Me,We)=>{const{scrollTop:qe,scrollHeight:Je,clientHeight:mt}=ne.target;Me(qe<=5),We(qe+mt>=Je-5)},[]),ye=a.useCallback((ne,Me)=>{ne.current&&ne.current.scrollBy({top:Me*80,behavior:"smooth"})},[]),$e=a.useCallback(ne=>{fe.current=ne,ne&&me(ne.scrollHeight>ne.clientHeight)},[B]),Ae=a.useCallback(ne=>{De.current=ne,ne&&Y(ne.scrollHeight>ne.clientHeight)},[N]),[Oe,Ue]=a.useState(!0),[Xe,Qe]=a.useState(!1),[nt,dt]=a.useState(!1),He=a.useRef(null),Ke=a.useCallback(ne=>{He.current=ne,ne&&dt(ne.scrollHeight>ne.clientHeight)},[Q,oe,Le,ie]),ft=[{label:u("genAi.user"),value:o},{label:u("genAi.visitor"),value:p},{label:u("genAi.session"),value:d},{label:"Questions",value:i}],[_t,pt]=a.useState(!1);return e.jsxs("div",{className:T(m.dashboard,m.fadeIn,_t&&"scrollVisible"),onMouseMove:ne=>pt(ne.currentTarget.getBoundingClientRect().right-ne.clientX<=50),onMouseLeave:()=>pt(!1),children:[e.jsx("div",{className:m.sectionTitle,children:"Agent Statistics"}),e.jsxs("div",{className:m.topRow,style:{gridTemplateColumns:"200px 1fr 200px 200px",gridTemplateRows:"320px"},children:[e.jsxs("div",{className:m.cardRow,style:{gridTemplateColumns:"1fr",gridTemplateRows:"repeat(3, 1fr)",gap:8},children:[e.jsxs("div",{className:m.statCard,style:{"--card-accent":"#2ecc71",padding:"12px 16px 14px",display:"flex",flexDirection:"row",alignItems:"flex-start",justifyContent:"space-between",gap:12,overflow:"hidden"},children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:6},children:[e.jsx("div",{className:"stat-label",children:"Agents"}),e.jsx("div",{className:"stat-value",children:ce})]}),e.jsxs("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:4,flex:1,overflow:"hidden"},children:[((N==null?void 0:N.common)||[]).slice(0,5).map((ne,Me)=>e.jsx("span",{style:{fontSize:9,padding:"2px 6px",borderRadius:3,background:"transparent",border:"1px dashed rgba(204,204,204,0.7)",color:"#999",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",textAlign:"center",...Me===0?{gridColumn:"1 / -1",justifySelf:"end"}:{}},children:ne},Me)),((N==null?void 0:N.common)||[]).length>5&&e.jsxs("span",{style:{fontSize:9,opacity:.5,gridColumn:"1 / -1",justifySelf:"end"},children:["+",((N==null?void 0:N.common)||[]).length-5]})]}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:f.pageHeaderTitleColor},children:h})]}),e.jsx("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:10},children:ft.slice(0,2).map((ne,Me)=>e.jsxs("div",{className:m.statCard,style:{"--card-accent":Wa[Me]},children:[e.jsx("div",{className:"stat-label",children:ne.label}),e.jsx("div",{className:"stat-value",children:ne.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:f.pageHeaderTitleColor},children:h})]},Me))}),e.jsx("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:10},children:ft.slice(2,4).map((ne,Me)=>e.jsxs("div",{className:m.statCard,style:{"--card-accent":Wa[Me+2]},children:[e.jsx("div",{className:"stat-label",children:ne.label}),e.jsx("div",{className:"stat-value",children:ne.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:f.pageHeaderTitleColor},children:h})]},Me))})]}),e.jsxs("div",{className:T(m.panel,m.visitorTrendPanel,I),style:{overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,padding:"12px 14px",position:"relative"},children:[e.jsxs("div",{className:"panel-header",style:{marginBottom:8},children:[e.jsx(Ce,{title:"Last 7 days from today",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:"Agent 7 Days (Web)"})}),e.jsx("div",{className:"panel-actions",style:{gap:4},children:["question","session","user"].map(ne=>e.jsx("span",{onClick:()=>se(ne),style:{cursor:"pointer",padding:"3px 10px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:ie===ne?600:400,border:ie===ne?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:ie===ne?"#e6a817":f.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:ne.charAt(0).toUpperCase()+ne.slice(1)+"s"},ne))})]}),e.jsx("div",{className:"panel-body",ref:Ke,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:ne=>Re(ne,Ue,Qe),children:e.jsxs("table",{className:m.dataTable,children:[e.jsx("thead",{children:e.jsx("tr",{children:Oa.map(ne=>e.jsx("th",{children:ne.title},ne.key))})}),e.jsx("tbody",{children:(ie==="session"?oe||[]:ie==="user"?Le||[]:Q||[]).map((ne,Me)=>e.jsx("tr",{children:Oa.map(We=>e.jsx("td",{children:ne[We.key]},We.key))},Me))})]})}),nt&&!Oe&&e.jsx("span",{className:T(m.scrollHint,m.scrollHintUp),onClick:()=>ye(He,-1),children:"↑"}),nt&&!Xe&&e.jsx("span",{className:T(m.scrollHint,m.scrollHintDown),onClick:()=>ye(He,1),children:"↓"})]}),e.jsxs("div",{className:T(m.panel,m.visitorTrendPanel,I),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${$} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`User Rank (${h})`})})}),e.jsx("div",{className:"panel-body scrollable",ref:$e,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:ne=>Re(ne,ee,de),children:((B==null?void 0:B.common)||[]).map((ne,Me)=>{var ct,ut,wt,yt,jt,St,At;const We=((wt=(ut=(ct=B==null?void 0:B.series)==null?void 0:ct[0])==null?void 0:ut.values)==null?void 0:wt[Me])||0,qe=(((jt=(yt=B==null?void 0:B.series)==null?void 0:yt[0])==null?void 0:jt.values)||[]).reduce((vt,Fe)=>vt+Fe,0),Je=Math.max(...((At=(St=B==null?void 0:B.series)==null?void 0:St[0])==null?void 0:At.values)||[1]),mt=qe>0?(We/qe*100).toFixed(1):"0.0";return e.jsxs("div",{className:m.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:ne}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${We/Je*100}%`,height:"100%",borderRadius:3,background:Hn[Me%Hn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[We,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",mt,"%)"]})]})]})]},Me)})}),we&&!G&&e.jsx("span",{className:T(m.scrollHint,m.scrollHintUp),onClick:()=>ye(fe,-1),children:"↑"}),we&&!le&&e.jsx("span",{className:T(m.scrollHint,m.scrollHintDown),onClick:()=>ye(fe,1),children:"↓"})]}),e.jsxs("div",{className:T(m.panel,m.visitorTrendPanel,I),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${$} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Q Rank (${h})`})})}),e.jsx("div",{className:"panel-body scrollable",ref:Ae,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:ne=>Re(ne,ae,L),children:((N==null?void 0:N.common)||[]).map((ne,Me)=>{var ct,ut,wt,yt,jt,St,At;const We=((wt=(ut=(ct=N==null?void 0:N.series)==null?void 0:ct[0])==null?void 0:ut.values)==null?void 0:wt[Me])||0,qe=(((jt=(yt=N==null?void 0:N.series)==null?void 0:yt[0])==null?void 0:jt.values)||[]).reduce((vt,Fe)=>vt+Fe,0),Je=Math.max(...((At=(St=N==null?void 0:N.series)==null?void 0:St[0])==null?void 0:At.values)||[1]),mt=qe>0?(We/qe*100).toFixed(1):"0.0";return e.jsxs("div",{className:m.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:ne}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${We/Je*100}%`,height:"100%",borderRadius:3,background:Hn[Me%Hn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[We,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",mt,"%)"]})]})]})]},Me)})}),K&&!be&&e.jsx("span",{className:T(m.scrollHint,m.scrollHintUp),onClick:()=>ye(De,-1),children:"↑"}),K&&!je&&e.jsx("span",{className:T(m.scrollHint,m.scrollHintDown),onClick:()=>ye(De,1),children:"↓"})]})]}),e.jsxs("div",{className:m.middleRow,children:[e.jsxs("div",{className:T(m.panel,m.trendPanel,I),children:[e.jsxs("div",{className:"panel-header",children:[e.jsx(Ce,{title:[0,5].includes(t.selectedDropdownValue)?`Last ${$} days from today`:t.selectedDropdownValue===4?"Up to last completed month":"Up to last completed week (Mon ~ +6 days)",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:u("genAi.visitTrend")+` (${h})`})}),e.jsx("div",{className:"panel-actions",style:{marginRight:20,gap:4},children:["question","session","visitor","user"].map(ne=>e.jsx("span",{onClick:()=>O(ne),style:{cursor:"pointer",padding:"3px 10px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:b===ne?600:400,background:"transparent",border:b===ne?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:b===ne?"#e6a817":f.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:ne.charAt(0).toUpperCase()+ne.slice(1)+"s"},ne))})]}),e.jsxs("div",{className:"panel-body",style:{minHeight:260,position:"relative"},children:[e.jsx("div",{style:b==="session"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:on(k)&&e.jsx(R.StackedAreaChart,{id:"visitorSessionLine",data:k,height:260,colorScale:z,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:b==="question"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:on(_)&&e.jsx(R.StackedAreaChart,{id:"visitorQuestionLine",data:_,height:260,colorScale:z,showTotal:!1,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:b==="visitor"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:on(y)&&e.jsx(R.StackedAreaChart,{id:"visitorVisitorLine",data:y,height:260,colorScale:z,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:b==="user"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:on(r)&&e.jsx(R.StackedAreaChart,{id:"visitorUserLine",data:r,height:260,colorScale:z,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})})]})]}),e.jsxs("div",{className:T(m.panel,m.rightPanel,I),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:`Last ${$} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsxs("span",{className:"panel-title",children:["Peak Hours (Web · ",h,")"]})})}),e.jsx("div",{className:"panel-body",children:e.jsx(R.BarChart,{id:"webPeakHoursBar",data:(C==null?void 0:C[b])||{common:[...Array(24)].map((ne,Me)=>String(Me).padStart(2,"0")),series:[{name:"Count",values:Array(24).fill(0)}]},vertical:!0,height:260,colorScale:z,y:{unit:"Count",min:0,max:Math.max(1,...((Ge=(bt=(zt=C==null?void 0:C[b])==null?void 0:zt.series)==null?void 0:bt[0])==null?void 0:Ge.values)||[0])},margin:{left:35},legend:{isHidden:!0}})})]})]}),e.jsxs("div",{className:m.bottomRow,children:[e.jsxs("div",{className:T(m.panel,m.donutPanel,I),children:[e.jsxs("div",{className:"panel-header",style:{flexDirection:"row",alignItems:"center",gap:8},children:[e.jsx(Ce,{title:`Last ${$} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Usage Pie (${h})`})}),e.jsx("div",{className:"panel-actions",style:{marginLeft:0,gap:2},children:["question","visitor","session"].map(ne=>e.jsx("span",{onClick:()=>Z(ne),style:{cursor:"pointer",padding:"2px 5px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:J===ne?600:400,background:"transparent",border:J===ne?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:J===ne?"#e6a817":f.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:ne.charAt(0).toUpperCase()+ne.slice(1)+"s"},ne))})]}),e.jsx("div",{className:"panel-body",children:J==="visitor"?e.jsx(R.Donut,{id:"webAgentVisitorDonut",data:{series:((P==null?void 0:P.common)||[]).map((ne,Me)=>{var We,qe,Je;return{name:ne,values:[((Je=(qe=(We=P==null?void 0:P.series)==null?void 0:We[0])==null?void 0:qe.values)==null?void 0:Je[Me])??0]}})},showValue:!0,unit:"V",legend:{isHidden:!0},colorScale:z},"visitor"):J==="session"?e.jsx(R.Donut,{id:"webAgentSessionDonut",data:{series:((P==null?void 0:P.common)||[]).map((ne,Me)=>{var We,qe,Je;return{name:ne,values:[((Je=(qe=(We=P==null?void 0:P.series)==null?void 0:We[0])==null?void 0:qe.values)==null?void 0:Je[Me])??0]}})},showValue:!0,unit:"S",legend:{isHidden:!0},colorScale:z},"session"):e.jsx(R.Donut,{id:"agentQuestionDonut",data:{series:((N==null?void 0:N.common)||[]).map((ne,Me)=>{var We,qe,Je;return{name:ne,values:[((Je=(qe=(We=N==null?void 0:N.series)==null?void 0:We[0])==null?void 0:qe.values)==null?void 0:Je[Me])??0]}})},showValue:!0,unit:"Q",legend:{isHidden:!0},colorScale:z},"question")})]}),e.jsxs("div",{className:T(m.panel,m.rightPanel,I),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:`Last ${$} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`${J==="visitor"?"Visitor":J==="session"?"Session":"Question"} Breakdown (${h})`})})}),e.jsx("div",{className:"panel-body",children:J==="visitor"?on(P)&&e.jsx(R.BarChart,{id:"webAgentVisitorBar",data:P,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((lt=P==null?void 0:P.common)==null?void 0:lt.length)||1)*36),colorScale:z,x:{unit:"Count"},margin:{left:10}}):J==="session"?on(P)&&e.jsx(R.BarChart,{id:"webAgentSessionBar",data:P,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((Ye=P==null?void 0:P.common)==null?void 0:Ye.length)||1)*36),colorScale:z,x:{unit:"Count"},margin:{left:10}}):on(N)&&e.jsx(R.BarChart,{id:"agentQuestionBar",data:N,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((kt=N==null?void 0:N.common)==null?void 0:kt.length)||1)*36),colorScale:z,x:{unit:"Count"},margin:{left:10}})})]})]}),e.jsxs("div",{className:T(m.panel,m.trendPanel,I),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:[0,5].includes(t.selectedDropdownValue)?`Last ${$} days from today`:t.selectedDropdownValue===4?"Up to last completed month":"Up to last completed week (Mon ~ +6 days)",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:u("genAi.agentQuestionTrend")+` (${h})`})})}),e.jsx("div",{className:"panel-body",children:on(ue)&&e.jsx(R.LineChart,{id:"agentQuestionTrendLine",data:ue,height:200,colorScale:z,y:{unit:"Count"},margin:{left:35},x:{isTime:!0,tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isTruncated:!1},interpolation:{name:"curve-monotone-x",showMarkers:!0}})})]})]})}const Ai=ot(({token:t,css:n})=>({statisticContainerFeedbackList:n`
        width: 100% !important;
        height: auto !important;
        padding: 2px !important;
        margin: 1px !important;
        background-color: ${t.colorBgLayout} !important;
        color: ${t.colorText} !important;
        font-family: ${t.fontFamily} !important;
        box-sizing: border-box;
        opacity: 0;
        transform: perspective(800px) rotateX(-10deg);
        animation: flipIn 0.5s ease-out 0.1s forwards;
        
        @keyframes flipIn {
            to {
                opacity: 1;
                transform: perspective(800px) rotateX(0);
            }
        }

        td {
          border-top: 1px solid ${t.colorBorder} !important;
          border-bottom: 1px solid ${t.colorBorder} !important;
        }

        .statistic-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 16px;
            box-sizing: border-box;
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;
        }

        .rate-comment {
            width: 100% !important;
            padding: 5px;
            margin-top: 10px;
            display: inline-block;
            text-align: center;
            box-sizing: border-box;
            color: ${t.colorText} !important;

            .rate-comment-count {
                margin-top: 10px;
                margin-bottom: 10px;
                font-size: 34px;
                font-display: auto;
                box-sizing: border-box;
                color: ${t.colorTextSecondary} !important;
                //font-weight : 10 !important;
            }
        }
    `,mdTable:n`
      table {
        width: auto;
        border: 1px solid ${t.colorBorder} !important;
        max-width: 100%;
        margin-bottom: 20px;
        border-collapse: collapse;
        background-color: transparent;

        thead > tr > th {
          padding: 8px;
          line-height: 1.6;
        }

        thead > tr > th {
          border: 1px solid ${t.colorBorder} !important;
          background-color: ${t.colorFill} !important;
        }

        tbody > tr:nth-child(2n) > td,
        tbody > tr:nth-child(2n) > th {
          background-color: ${t.colorFillQuaternary} !important;;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${t.colorFillTertiary} !important;;
        }

        thead > tr > td,
        tbody > tr > th,
        tbody > tr > td,
        tfoot > tr > th,
        tfoot > tr > td {
          padding: 8px;
          line-height: 1.4285714;
          vertical-align: top;
          border: 1px solid ${t.colorBorder} !important;
        }
      }
      p {
        font-family: ${t.fontFamily} !important;
        color: ${t.colorText} !important;

        strong {
          font-size: 15px;
        }
        
      }

      li {
        font-family: ${t.fontFamily} !important;
        color: ${t.colorText} !important;
        font-weight: 350;
      }

      h1, h2, h3, h4, h5, h6 {
        font-family: ${t.fontFamily} !important;
        //background-color: ${t.colorFill} !important;
        color: ${t.colorText} !important;
        font-weight: 600;
        margin-top: 16px;
        margin-bottom: 8px;
      }
      
      h1 {
        font-size: 16px !important;
      }
      
      h2 {
        font-size: 15px !important;
      }
      
      h3 {
        font-size: 14px !important;
      }
      
      h4 {
        font-size: 13px !important;
      }
      
      h5 {
        font-size: 12px !important;
      }
      
      h6 {
        font-size: 12px !important;
      }

      .code-block-wrapper {
        position: relative;
        margin: 12px 0;
        
        .code-copy-btn {
          position: absolute;
          top: 8px;
          right: 8px;
          background: ${t.colorBgLayout};
          border: none;
          border-radius: 4px;
          padding: 4px 8px;
          cursor: pointer;
          opacity: 0.7;
          transition: opacity 0.2s;
          z-index: 1;
          
          &:hover {
            opacity: 1;
            background: ${t.colorBgLayout};
          }
          
          i {
            font-size: 14px;
            color: ${t.colorText};
          }
        }
      }

      pre {
        font-family: ${t.fontFamily} !important;
        //background-color: #fafafa !important;
        background-color: ${t.colorBgLayout} !important;
        color: #48a609 !important;
        padding: 16px;
        border-radius: 6px;
        overflow-x: auto;
        line-height: 1.6;
        margin: 0;
        border: 1px dashed rgba(128, 128, 128, 0.15) !important;
        font-size: 12px;
        font-weight: 400;
        scrollbar-width: thin;
        scrollbar-color: ${t.colorFillSecondary} ${t.colorBgLayout};
        
        &::-webkit-scrollbar {
          height: 6px;
        }
        
        &::-webkit-scrollbar-track {
          background: ${t.colorBgLayout};
        }
        
        &::-webkit-scrollbar-thumb {
          background: ${t.colorFillSecondary};
          border-radius: 3px;
        }
        
        &::-webkit-scrollbar-thumb:hover {
          background: ${t.colorFill};
        }
        
        code {
          background-color: transparent !important;
          color: inherit !important;
          padding: 0 !important;
        }
      }
    `})),ha=Ln({html:!0,breaks:!0});function Bi({feedbackDetail:t}){const{t:n}=Ze(),{styles:p,cx:o}=Ai(),{usedTheme:r}=Gt(),i=a.useMemo(()=>r[0]===0?"light":"dark",[r]),d=[{title:"Signum",attribute:"eid"},{title:"Session",attribute:"session_id"},{title:"Rate",attribute:"rating"},{title:"Agent",attribute:"agent"},{title:"Time",attribute:"update_time"}],[s,x]=a.useState(t),[g,w]=a.useState(!1),[k,_]=a.useState(s),[y,j]=a.useState(1),E=8,M=s.reduce((v,C)=>C.selected?v+1:v,0);return e.jsx("div",{className:"row",children:e.jsx("div",{className:"row g-1",children:e.jsx("div",{className:"column sm-12",children:e.jsxs("div",{className:o(p.statisticContainerFeedbackList,i),children:[e.jsx("div",{className:"statistic-name",children:n("genAi.feedbackDetail")}),e.jsxs("div",{className:"feedback-list",children:[e.jsxs("div",{className:"table-top",children:[e.jsx("div",{className:"table-top-left",children:e.jsxs("div",{className:"table-info",children:[e.jsxs("span",{children:[(y-1)*E+1," - ",Math.min(y*E,s.length)," of"]}),e.jsxs("span",{children:[" ",s.length," items"]}),e.jsx("span",{children:M>0&&` | ${M} selected`})]})}),e.jsx("div",{className:"table-top-right",children:e.jsx("div",{className:"table-buttons",children:e.jsx(R.Button,{icon:g?"filter":"filter-off",onClick:()=>w(!g),children:"Filter"})})})]}),e.jsx(R.Table,{id:"multi-select-table",columns:d,multiSelect:!1,rowActions:!0,onSelect:v=>{const C=(y-1)*E,u=y*E,m=v.map(T=>T+(y-1)*E);x(s.map((T,f)=>f>=C&&f<u?{...T,selected:m.includes(f),key:T.id||`row-${f}`}:{...T,key:T.id||`row-${f}`}))},filters:e.jsxs(R.Row,{children:[e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"eid",placeholder:"Filter",fullwidth:!0,onChange:v=>_(s.filter(({eid:C})=>C.toLowerCase().includes(v.target.value.toLowerCase())))})},0),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"session_id",placeholder:"Filter",fullwidth:!0,onChange:v=>_(s.filter(({session_id:C})=>C.toLowerCase().includes(v.target.value.toLowerCase())))})},1),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"rating",placeholder:"Filter",fullwidth:!0,onChange:v=>_(s.filter(({rating:C})=>C.toString().includes(v.target.value)))})},2),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"agent",placeholder:"Filter",fullwidth:!0,onChange:v=>_(s.filter(({agent:C})=>C.toString().includes(v.target.value)))})},3),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"update_time",placeholder:"Filter",fullwidth:!0,onChange:v=>_(s.filter(({update_time:C})=>C.toString().includes(v.target.value)))})},4)]}),showFilters:g,expandableContentProvider:v=>e.jsxs(e.Fragment,{children:[e.jsx("b",{style:{fontSize:"16px"},children:"Question:"}),e.jsx("div",{dangerouslySetInnerHTML:{__html:ha.render(s[v].question_context)},className:o(p.mdTable,"md-table")}),e.jsx("b",{style:{fontSize:"16px"},children:"Answer:"}),e.jsx("div",{dangerouslySetInnerHTML:{__html:ha.render(s[v].answer_context)},className:o(p.mdTable,"md-table")}),e.jsx("b",{style:{fontSize:"16px"},children:"Comment:"}),e.jsx("div",{dangerouslySetInnerHTML:{__html:ha.render(s[v].comment)},className:o(p.mdTable,"md-table")})]}),children:k.slice((y-1)*E,y*E).map((v,C)=>e.jsx(R.Row,{selected:v.selected,disabled:v.disabled,actions:[e.jsx(R.Dropdown,{more:!0,children:e.jsx(R.MenuItem,{value:0,children:"TBD"},0)},"actions")],children:d.map(({attribute:u},m)=>e.jsx(R.Cell,{children:v[u]},m))},C))}),e.jsx(R.Pagination,{numPages:Math.ceil(k.length/E),selectedPage:y,onPaginationChangePage:j})]})]})})})})}const Fn=[{key:"agent",title:"Agent"},{key:"today",title:"Today"},{key:"yesterday",title:"-1d"},{key:"twoDaysAgo",title:"-2d"},{key:"threeDaysAgo",title:"-3d"},{key:"fourDaysAgo",title:"-4d"},{key:"fiveDaysAgo",title:"-5d"},{key:"sixDaysAgo",title:"-6d"},{key:"week",title:"Week"}],pn=["#2ecc71","#3498db","#9b59b6","#e67e22","#f5576c"],rn=["#4571d1","#4ECDC4","#667eea","#f5576c","#ff9a76","#a29bfe","#00b894","#e17055","#6c5ce7","#fdcb6e","#0984e3","#d63031","#00cec9","#e84393","#2d3436"],sn=t=>{var n;return((n=t==null?void 0:t.series)==null?void 0:n.length)>0};function Li({selectedDropdownValue:t,activeTab:n,kiroUserCount:p,kiroQuestionCount:o,kiroSessionCount:r,kiroSessionQuestionCount:i,kiroQuestionForAgent:d,kiroUserForAgent:s,kiroSessionForAgent:x,kiroSessionChatOnlyForAgent:g,kiroSessionCountTrend:w,kiroQuestionCountTrend:k,kiroUserCountTrend:_,kiroVisitorCountTrend:y,kiroAgentQuestionWeek:j,kiroAgentSessionWeek:E,kiroAgentVisitorWeek:M,kiroAgentUserWeek:v,kiroAgentQuestionTrend:C,skillUserCount:u,skillCount:m,skillSessionCount:T,skillInvocationCount:f,skillUserRank:D,skillInvocationRank:I,skillInvocationWeek:h,kiroPeakHours:$}){var Et,Yt,Pt,Wt,Xt,Kt,ht,Jt,Qt;const{t:z}=Ze(),{styles:b,cx:O,theme:J}=Ta(),{usedTheme:Z}=Gt(),ie=a.useMemo(()=>Z[0]===1?"dark":"light",[Z]),se=a.useMemo(()=>({5:"1D",6:"7D",0:"1M",1:"3M",2:"6M",3:"12M",4:"∞"})[t.selectedDropdownValue]||"",[t]),N=a.useMemo(()=>({5:1,0:30,1:90,2:180,3:360,4:1080})[t.selectedDropdownValue]||30,[t]),B=a.useMemo(()=>new aa({groupBy:null,length:10,offset:5}),[]),[P,Q]=a.useState("question"),[oe,Le]=a.useState("question"),[ue,ce]=a.useState("question"),G=a.useMemo(()=>mn(d),[d]),ee=a.useMemo(()=>mn(s),[s]),le=a.useMemo(()=>mn(x),[x]),de=a.useMemo(()=>mn(g),[g]),we=a.useMemo(()=>un(j),[j]),me=a.useMemo(()=>un(E),[E]);a.useMemo(()=>un(M),[M]);const be=a.useMemo(()=>un(v),[v]),ae=a.useMemo(()=>$o(C),[C]),je=((Et=G==null?void 0:G.common)==null?void 0:Et.length)||0,[L,K]=a.useState(!0),[Y,fe]=a.useState(!1),[De,Re]=a.useState(!1),[ye,$e]=a.useState(!0),[Ae,Oe]=a.useState(!1),[Ue,Xe]=a.useState(!1),Qe=a.useRef(null),nt=a.useRef(null),dt=a.useCallback((l,c,A)=>{const{scrollTop:q,scrollHeight:V,clientHeight:W}=l.target;c(q<=5),A(q+W>=V-5)},[]),He=a.useCallback((l,c)=>{l.current&&l.current.scrollBy({top:c*80,behavior:"smooth"})},[]),Ke=a.useCallback(l=>{Qe.current=l,l&&Re(l.scrollHeight>l.clientHeight)},[ee]),ft=a.useCallback(l=>{nt.current=l,l&&Xe(l.scrollHeight>l.clientHeight)},[G]),[_t,pt]=a.useState(!0),[st,zt]=a.useState(!1),[bt,Ge]=a.useState(!1),lt=a.useRef(null),Ye=a.useCallback(l=>{lt.current=l,l&&Ge(l.scrollHeight>l.clientHeight)},[we,me,be,ue]),[kt,ne]=a.useState(!0),[Me,We]=a.useState(!1),[qe,Je]=a.useState(!1),mt=a.useRef(null),ct=a.useCallback(l=>{mt.current=l,l&&Je(l.scrollHeight>l.clientHeight)},[h]),ut=(((Pt=(Yt=le==null?void 0:le.series)==null?void 0:Yt[0])==null?void 0:Pt.values)||[]).reduce((l,c)=>l+c,0),wt=[{label:"Users",value:p,tooltip:"Distinct users (eid) from Kiro CLI"},{label:"Visits",value:ut,tooltip:"Total agent visits (session_id per agent from both tables)"},{label:"Sessions",value:i,tooltip:"Distinct session_id from chat history only"},{label:"Questions",value:o,tooltip:"Total questions asked via Kiro CLI across all available agents"}],[yt,jt]=a.useState(!1),[St,At]=a.useState(!1),[vt,Fe]=a.useState(!1),Nt=a.useRef(null),en=a.useCallback(l=>{var A;const c=(A=Nt.current)==null?void 0:A.getBoundingClientRect();c&&jt(c.right-l.clientX<=50)},[]),tn=a.useCallback(()=>jt(!1),[]);return e.jsxs("div",{ref:Nt,className:O(b.dashboard,b.fadeIn,yt&&"scrollVisible"),onMouseMove:en,onMouseLeave:tn,children:[e.jsxs("div",{className:b.sectionTitle,onClick:()=>At(!St),style:{cursor:"pointer"},children:["Agent Statistics ",e.jsx("span",{style:{fontSize:10,opacity:.5,marginLeft:4},children:St?"▶":"▼"})]}),!St&&e.jsxs(e.Fragment,{children:[e.jsxs("div",{className:b.topRow,style:{gridTemplateColumns:"200px 1fr 200px 200px",gridTemplateRows:"320px"},children:[e.jsxs("div",{className:b.cardRow,style:{gridTemplateColumns:"1fr",gridTemplateRows:"repeat(3, 1fr)",gap:8},children:[e.jsxs("div",{className:b.statCard,style:{"--card-accent":pn[0],padding:"12px 16px 14px",display:"flex",flexDirection:"row",alignItems:"flex-start",justifyContent:"space-between",gap:12,overflow:"hidden"},children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:6},children:[e.jsx("div",{className:"stat-label",children:"Agents"}),e.jsx("div",{className:"stat-value",children:je})]}),e.jsxs("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:4,flex:1,overflow:"hidden"},children:[((G==null?void 0:G.common)||[]).slice(0,5).map((l,c)=>e.jsx("span",{style:{fontSize:9,padding:"2px 6px",borderRadius:3,background:"transparent",border:"1px dashed rgba(204,204,204,0.7)",color:"#999",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",textAlign:"center",...c===0?{gridColumn:"1 / -1",justifySelf:"end"}:{}},children:l},c)),((G==null?void 0:G.common)||[]).length>5&&e.jsxs("span",{style:{fontSize:9,opacity:.5,gridColumn:"1 / -1",justifySelf:"end"},children:["+",((G==null?void 0:G.common)||[]).length-5]})]}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:J.pageHeaderTitleColor},children:se})]}),e.jsx("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:10},children:wt.slice(0,2).map((l,c)=>e.jsxs("div",{className:b.statCard,style:{"--card-accent":pn[c+1]},children:[e.jsx("div",{className:"stat-label",children:l.label}),e.jsx("div",{className:"stat-value",children:l.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:J.pageHeaderTitleColor},children:se})]},c))}),e.jsx("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:10},children:wt.slice(2,4).map((l,c)=>e.jsxs("div",{className:b.statCard,style:{"--card-accent":pn[c+3]},children:[e.jsx("div",{className:"stat-label",children:l.label}),e.jsx("div",{className:"stat-value",children:l.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:J.pageHeaderTitleColor},children:se})]},c))})]}),e.jsxs("div",{className:O(b.panel,b.visitorTrendPanel,ie),style:{overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,padding:"12px 14px",position:"relative"},children:[e.jsxs("div",{className:"panel-header",style:{marginBottom:8},children:[e.jsx(Ce,{title:"Last 7 days from today",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:"Agent 7 Days (Kiro CLI)"})}),e.jsx("div",{className:"panel-actions",style:{gap:4},children:["question","session","user"].map(l=>e.jsx("span",{onClick:()=>ce(l),style:{cursor:"pointer",padding:"3px 10px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:ue===l?600:400,border:ue===l?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:ue===l?"#e6a817":J.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:l.charAt(0).toUpperCase()+l.slice(1)+"s"},l))})]}),e.jsx("div",{className:"panel-body",ref:Ye,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:l=>dt(l,pt,zt),children:e.jsxs("table",{className:b.dataTable,children:[e.jsx("thead",{children:e.jsx("tr",{children:Fn.map(l=>e.jsx("th",{children:l.title},l.key))})}),e.jsx("tbody",{children:(ue==="session"?me||[]:ue==="user"?be||[]:we||[]).map((l,c)=>e.jsx("tr",{children:Fn.map(A=>e.jsx("td",{children:l[A.key]},A.key))},c))})]})}),bt&&!_t&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintUp),onClick:()=>He(lt,-1),children:"↑"}),bt&&!st&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintDown),onClick:()=>He(lt,1),children:"↓"})]}),e.jsxs("div",{className:O(b.panel,b.visitorTrendPanel,ie),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`User Rank (${se})`})})}),e.jsx("div",{className:"panel-body scrollable",ref:Ke,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:l=>dt(l,K,fe),children:((ee==null?void 0:ee.common)||[]).map((l,c)=>{var ge,xe,pe,ke,S,H,F;const A=((pe=(xe=(ge=ee==null?void 0:ee.series)==null?void 0:ge[0])==null?void 0:xe.values)==null?void 0:pe[c])||0,q=(((S=(ke=ee==null?void 0:ee.series)==null?void 0:ke[0])==null?void 0:S.values)||[]).reduce((U,X)=>U+X,0),V=Math.max(...((F=(H=ee==null?void 0:ee.series)==null?void 0:H[0])==null?void 0:F.values)||[1]),W=q>0?(A/q*100).toFixed(1):"0.0";return e.jsxs("div",{className:b.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:l}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${A/V*100}%`,height:"100%",borderRadius:3,background:rn[c%rn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[A,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",W,"%)"]})]})]})]},c)})}),De&&!L&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintUp),onClick:()=>He(Qe,-1),children:"↑"}),De&&!Y&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintDown),onClick:()=>He(Qe,1),children:"↓"})]}),e.jsxs("div",{className:O(b.panel,b.visitorTrendPanel,ie),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Q Rank (${se})`})})}),e.jsx("div",{className:"panel-body scrollable",ref:ft,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:l=>dt(l,$e,Oe),children:((G==null?void 0:G.common)||[]).map((l,c)=>{var ge,xe,pe,ke,S,H,F;const A=((pe=(xe=(ge=G==null?void 0:G.series)==null?void 0:ge[0])==null?void 0:xe.values)==null?void 0:pe[c])||0,q=(((S=(ke=G==null?void 0:G.series)==null?void 0:ke[0])==null?void 0:S.values)||[]).reduce((U,X)=>U+X,0),V=Math.max(...((F=(H=G==null?void 0:G.series)==null?void 0:H[0])==null?void 0:F.values)||[1]),W=q>0?(A/q*100).toFixed(1):"0.0";return e.jsxs("div",{className:b.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:l}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${A/V*100}%`,height:"100%",borderRadius:3,background:rn[c%rn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[A,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",W,"%)"]})]})]})]},c)})}),Ue&&!ye&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintUp),onClick:()=>He(nt,-1),children:"↑"}),Ue&&!Ae&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintDown),onClick:()=>He(nt,1),children:"↓"})]})]}),e.jsxs("div",{className:b.middleRow,children:[e.jsxs("div",{className:O(b.panel,b.trendPanel,ie),children:[e.jsxs("div",{className:"panel-header",children:[e.jsx(Ce,{title:[0,5].includes(t.selectedDropdownValue)?`Last ${N} days from today`:t.selectedDropdownValue===4?"Up to last completed month":"Up to last completed week (Mon ~ +6 days)",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:z("genAi.visitTrend")+` (Kiro CLI · ${se})`})}),e.jsx("div",{className:"panel-actions",style:{marginRight:20,gap:4},children:["question","session","visitor","user"].map(l=>e.jsx("span",{onClick:()=>Q(l),style:{cursor:"pointer",padding:"3px 10px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:P===l?600:400,background:"transparent",border:P===l?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:P===l?"#e6a817":J.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:l.charAt(0).toUpperCase()+l.slice(1)+"s"},l))})]}),e.jsxs("div",{className:"panel-body",style:{minHeight:260,position:"relative"},children:[e.jsx("div",{style:P==="session"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:sn(w)&&e.jsx(R.StackedAreaChart,{id:"kiroSessionLine",data:w,height:260,colorScale:B,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:P==="question"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:sn(k)&&e.jsx(R.StackedAreaChart,{id:"kiroQuestionLine",data:k,height:260,colorScale:B,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:P==="visitor"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:sn(y)&&e.jsx(R.StackedAreaChart,{id:"kiroVisitorLine",data:y,height:260,colorScale:B,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:P==="user"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:sn(_)&&e.jsx(R.StackedAreaChart,{id:"kiroUserLine",data:_,height:260,colorScale:B,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})})]})]}),e.jsxs("div",{className:O(b.panel,b.rightPanel,ie),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsxs("span",{className:"panel-title",children:["Peak Hours (Kiro CLI · ",se,")"]})})}),e.jsx("div",{className:"panel-body",children:e.jsx(R.BarChart,{id:"kiroPeakHoursBar",data:($==null?void 0:$[P])||{common:[...Array(24)].map((l,c)=>String(c).padStart(2,"0")),series:[{name:"Count",values:Array(24).fill(0)}]},vertical:!0,height:260,colorScale:B,y:{unit:"Count",min:0,max:Math.max(1,...((Kt=(Xt=(Wt=$==null?void 0:$[P])==null?void 0:Wt.series)==null?void 0:Xt[0])==null?void 0:Kt.values)||[0])},margin:{left:35},legend:{isHidden:!0}})})]})]}),e.jsxs("div",{className:b.bottomRow,children:[e.jsxs("div",{className:O(b.panel,b.donutPanel,ie),children:[e.jsxs("div",{className:"panel-header",style:{flexDirection:"row",alignItems:"center",gap:8},children:[e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Usage Pie (${se})`})}),e.jsx("div",{className:"panel-actions",style:{marginLeft:0,gap:2},children:["question","visitor","session"].map(l=>e.jsx("span",{onClick:()=>Le(l),style:{cursor:"pointer",padding:"2px 5px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:oe===l?600:400,background:"transparent",border:oe===l?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:oe===l?"#e6a817":J.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:l.charAt(0).toUpperCase()+l.slice(1)+"s"},l))})]}),e.jsx("div",{className:"panel-body",children:oe==="visitor"?e.jsx(R.Donut,{id:"kiroAgentVisitorDonut",data:{series:((le==null?void 0:le.common)||[]).map((l,c)=>{var A,q,V;return{name:l,values:[((V=(q=(A=le==null?void 0:le.series)==null?void 0:A[0])==null?void 0:q.values)==null?void 0:V[c])??0]}})},showValue:!0,unit:"V",legend:{isHidden:!0},colorScale:B},"visitor"):oe==="session"?e.jsx(R.Donut,{id:"kiroAgentSessionDonut",data:{series:((de==null?void 0:de.common)||[]).map((l,c)=>{var A,q,V;return{name:l,values:[((V=(q=(A=de==null?void 0:de.series)==null?void 0:A[0])==null?void 0:q.values)==null?void 0:V[c])??0]}})},showValue:!0,unit:"S",legend:{isHidden:!0},colorScale:B},"session"):e.jsx(R.Donut,{id:"kiroAgentQuestionDonut",data:{series:((G==null?void 0:G.common)||[]).map((l,c)=>{var A,q,V;return{name:l,values:[((V=(q=(A=G==null?void 0:G.series)==null?void 0:A[0])==null?void 0:q.values)==null?void 0:V[c])??0]}})},showValue:!0,unit:"Q",legend:{isHidden:!0},colorScale:B},"question")})]}),e.jsxs("div",{className:O(b.panel,b.rightPanel,ie),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`${oe==="visitor"?"Visitor":oe==="session"?"Session":"Question"} Breakdown (${se})`})})}),e.jsx("div",{className:"panel-body",children:oe==="visitor"?sn(le)&&e.jsx(R.BarChart,{id:"kiroAgentVisitorBar",data:le,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((ht=le==null?void 0:le.common)==null?void 0:ht.length)||1)*36),colorScale:B,x:{unit:"Count"},margin:{left:10}}):oe==="session"?sn(de)&&e.jsx(R.BarChart,{id:"kiroAgentSessionBar",data:de,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((Jt=de==null?void 0:de.common)==null?void 0:Jt.length)||1)*36),colorScale:B,x:{unit:"Count"},margin:{left:10}}):sn(G)&&e.jsx(R.BarChart,{id:"kiroAgentQuestionBar",data:G,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((Qt=G==null?void 0:G.common)==null?void 0:Qt.length)||1)*36),colorScale:B,x:{unit:"Count"},margin:{left:10}})})]})]}),e.jsxs("div",{className:O(b.panel,b.trendPanel,ie),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:[0,5].includes(t.selectedDropdownValue)?`Last ${N} days from today`:t.selectedDropdownValue===4?"Up to last completed month":"Up to last completed week (Mon ~ +6 days)",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:z("genAi.agentQuestionTrend")+` (Kiro CLI · ${se})`})})}),e.jsx("div",{className:"panel-body",children:sn(ae)&&e.jsx(R.LineChart,{id:"kiroAgentQuestionTrendLine",data:ae,height:200,colorScale:B,y:{unit:"Count"},margin:{left:35},x:{isTime:!0,tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isTruncated:!1},interpolation:{name:"curve-monotone-x",showMarkers:!0}})})]})]}),e.jsxs("div",{className:b.sectionTitle,onClick:()=>Fe(!vt),style:{cursor:"pointer"},children:["Skill Statistics ",e.jsx("span",{style:{fontSize:10,opacity:.5,marginLeft:4},children:vt?"▶":"▼"})]}),!vt&&e.jsx(e.Fragment,{children:e.jsxs("div",{className:b.topRow,style:{gridTemplateColumns:"220px 1fr 200px 200px",gridTemplateRows:"260px"},children:[e.jsx("div",{className:b.cardRow,style:{gridTemplateColumns:"1fr 1fr",gridTemplateRows:"1fr 1fr",gap:10},children:[{label:"Users",value:u,accent:pn[0]},{label:"Skills",value:m,accent:pn[1]},{label:"Sessions",value:T,accent:pn[2]},{label:"Invocations",value:f,accent:pn[3]}].map((l,c)=>e.jsxs("div",{className:b.statCard,style:{"--card-accent":l.accent},children:[e.jsx("div",{className:"stat-label",children:l.label}),e.jsx("div",{className:"stat-value",children:l.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:J.pageHeaderTitleColor},children:se})]},c))}),e.jsxs("div",{className:O(b.panel,b.visitorTrendPanel,ie),style:{overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,padding:"12px 14px",position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:"Last 7 days from today",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:"Skill Invocations (7 Days)"})})}),e.jsx("div",{className:"panel-body",ref:ct,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:l=>dt(l,ne,We),children:e.jsxs("table",{className:b.dataTable,children:[e.jsx("thead",{children:e.jsx("tr",{children:Fn.map(l=>e.jsx("th",{children:l.key==="agent"?"Skill":l.title},l.key))})}),e.jsx("tbody",{children:(h||[]).map((l,c)=>e.jsx("tr",{children:Fn.map(A=>e.jsx("td",{children:l[A.key]},A.key))},c))})]})}),qe&&!kt&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintUp),onClick:()=>He(mt,-1),children:"↑"}),qe&&!Me&&e.jsx("span",{className:O(b.scrollHint,b.scrollHintDown),onClick:()=>He(mt,1),children:"↓"})]}),e.jsxs("div",{className:O(b.panel,b.visitorTrendPanel,ie),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`User Rank (${se})`})})}),e.jsx("div",{className:"panel-body",style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},children:((D==null?void 0:D.common)||[]).map((l,c)=>{var ge,xe,pe,ke,S,H,F;const A=((pe=(xe=(ge=D==null?void 0:D.series)==null?void 0:ge[0])==null?void 0:xe.values)==null?void 0:pe[c])||0,q=Math.max(...((S=(ke=D==null?void 0:D.series)==null?void 0:ke[0])==null?void 0:S.values)||[1]),V=(((F=(H=D==null?void 0:D.series)==null?void 0:H[0])==null?void 0:F.values)||[]).reduce((U,X)=>U+X,0),W=V>0?(A/V*100).toFixed(1):"0.0";return e.jsxs("div",{className:b.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:l}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${A/q*100}%`,height:"100%",borderRadius:3,background:rn[c%rn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[A,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",W,"%)"]})]})]})]},c)})})]}),e.jsxs("div",{className:O(b.panel,b.visitorTrendPanel,ie),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${N} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Invoke Rank (${se})`})})}),e.jsx("div",{className:"panel-body",style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},children:((I==null?void 0:I.common)||[]).map((l,c)=>{var ge,xe,pe,ke,S,H,F;const A=((pe=(xe=(ge=I==null?void 0:I.series)==null?void 0:ge[0])==null?void 0:xe.values)==null?void 0:pe[c])||0,q=Math.max(...((S=(ke=I==null?void 0:I.series)==null?void 0:ke[0])==null?void 0:S.values)||[1]),V=(((F=(H=I==null?void 0:I.series)==null?void 0:H[0])==null?void 0:F.values)||[]).reduce((U,X)=>U+X,0),W=V>0?(A/V*100).toFixed(1):"0.0";return e.jsxs("div",{className:b.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:l}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${A/q*100}%`,height:"100%",borderRadius:3,background:rn[c%rn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[A,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",W,"%)"]})]})]})]},c)})})]})]})})]})}const Va=[{key:"agent",title:"Agent"},{key:"today",title:"Today"},{key:"yesterday",title:"-1d"},{key:"twoDaysAgo",title:"-2d"},{key:"threeDaysAgo",title:"-3d"},{key:"fourDaysAgo",title:"-4d"},{key:"fiveDaysAgo",title:"-5d"},{key:"sixDaysAgo",title:"-6d"},{key:"week",title:"Week"}],xa=["#2ecc71","#3498db","#9b59b6","#e67e22","#f5576c"],qn=["#4571d1","#4ECDC4","#667eea","#f5576c","#ff9a76","#a29bfe","#00b894","#e17055","#6c5ce7","#fdcb6e","#0984e3","#d63031","#00cec9","#e84393","#2d3436"],ln=t=>{var n;return((n=t==null?void 0:t.series)==null?void 0:n.length)>0};function On(t,n){var p,o;return(p=t==null?void 0:t.series)!=null&&p.length?(o=n==null?void 0:n.series)!=null&&o.length?{common:t.common,series:t.series.map((r,i)=>({...r,values:r.values.map((d,s)=>{var x;return d+(((x=n.series[i])==null?void 0:x.values[s])||0)})}))}:t:n}function jn(t,n,p="Question"){var d,s;if(!((d=t==null?void 0:t.common)!=null&&d.length)&&!((s=n==null?void 0:n.common)!=null&&s.length))return t;const o={};((t==null?void 0:t.common)||[]).forEach((x,g)=>{var w,k,_;o[x]=(o[x]||0)+(((_=(k=(w=t.series)==null?void 0:w[0])==null?void 0:k.values)==null?void 0:_[g])||0)}),((n==null?void 0:n.common)||[]).forEach((x,g)=>{var w,k,_;o[x]=(o[x]||0)+(((_=(k=(w=n.series)==null?void 0:w[0])==null?void 0:k.values)==null?void 0:_[g])||0)});const r={};Object.entries(o).forEach(([x,g])=>{const w=vn(x);r[w]=(r[w]||0)+g});const i=Object.entries(r).sort((x,g)=>g[1]-x[1]);return{common:i.map(([x])=>x),series:[{name:p,values:i.map(([,x])=>x)}]}}function ga(t,n){const p=["today","yesterday","twoDaysAgo","threeDaysAgo","fourDaysAgo","fiveDaysAgo","sixDaysAgo","week"],o={};return[...t||[],...n||[]].forEach(r=>{const i=vn(r.agent);o[i]?p.forEach(d=>{o[i][d]=(o[i][d]||0)+(r[d]||0)}):o[i]={...r,agent:i}}),Object.values(o).sort((r,i)=>(i.today||0)-(r.today||0)||(i.yesterday||0)-(r.yesterday||0)||(i.twoDaysAgo||0)-(r.twoDaysAgo||0)||(i.threeDaysAgo||0)-(r.threeDaysAgo||0)||(i.fourDaysAgo||0)-(r.fourDaysAgo||0)||(i.fiveDaysAgo||0)-(r.fiveDaysAgo||0)||(i.sixDaysAgo||0)-(r.sixDaysAgo||0)||r.agent.localeCompare(i.agent))}function Ii(t,n){var r,i;if(!((r=t==null?void 0:t.series)!=null&&r.length)&&!((i=n==null?void 0:n.series)!=null&&i.length))return t||n;const p=[...(t==null?void 0:t.series)||[],...(n==null?void 0:n.series)||[]],o={};return p.forEach(d=>{const s=vn(d.name);o[s]?o[s]=o[s].map((x,g)=>x+(d.values[g]||0)):o[s]=[...d.values||[]]}),{common:(t==null?void 0:t.common)||(n==null?void 0:n.common),series:Object.entries(o).map(([d,s])=>({name:d,group:"a",values:s}))}}function Ri({selectedDropdownValue:t,activeTab:n,visitCount:p,webUserCount:o,questionCount:r,sessionCount:i,sessionQuestionCount:d,questionForAgent:s,userForAgent:x,sessionForAgent:g,sessionCountTrend:w,questionCountTrend:k,visitCountTrend:_,webUserCountTrend:y,agentQuestionWeek:j,agentSessionWeek:E,agentUserWeek:M,agentQuestionTrend:v,kiroUserCount:C,kiroQuestionCount:u,kiroSessionCount:m,kiroSessionQuestionCount:T,kiroQuestionForAgent:f,kiroUserForAgent:D,kiroSessionForAgent:I,kiroSessionChatOnlyForAgent:h,kiroSessionCountTrend:$,kiroQuestionCountTrend:z,kiroUserCountTrend:b,kiroVisitorCountTrend:O,kiroAgentQuestionWeek:J,kiroAgentSessionWeek:Z,kiroAgentUserWeek:ie,kiroAgentQuestionTrend:se,peakHours:N,kiroPeakHours:B}){var Wt,Xt,Kt,ht,Jt,Qt,l;const{t:P}=Ze(),{styles:Q,cx:oe,theme:Le}=Ta(),{usedTheme:ue}=Gt(),ce=a.useMemo(()=>ue[0]===1?"dark":"light",[ue]),G=a.useMemo(()=>({5:"1D",6:"7D",0:"1M",1:"3M",2:"6M",3:"12M",4:"∞"})[t.selectedDropdownValue]||"",[t]),ee=a.useMemo(()=>({5:1,0:30,1:90,2:180,3:360,4:1080})[t.selectedDropdownValue]||30,[t]),le=a.useMemo(()=>new aa({groupBy:null,length:10,offset:5}),[]),[de,we]=a.useState("question"),[me,be]=a.useState("question"),ae=a.useMemo(()=>jn(s,f,"Question"),[s,f]),je=a.useMemo(()=>jn(x,D,"User"),[x,D]),L=a.useMemo(()=>jn(g,I,"Visitor"),[g,I]),K=a.useMemo(()=>jn(g,h,"Session"),[g,h]),Y=((Wt=ae==null?void 0:ae.common)==null?void 0:Wt.length)||0,fe=a.useMemo(()=>{var A,q,V,W;const c=((W=(V=(q=(A=jn(I,null))==null?void 0:A.series)==null?void 0:q[0])==null?void 0:V.values)==null?void 0:W.reduce((ge,xe)=>ge+xe,0))||0;return(p||0)+c},[p,I]),De=(r||0)+(u||0),Re=(i||0)+(T||0),ye=a.useMemo(()=>On(_,O),[_,O]),$e=a.useMemo(()=>{if(!N&&!B)return null;const c=[...Array(24)].map((V,W)=>String(W).padStart(2,"0")),A=["question","session","visitor","user"],q={};return A.forEach(V=>{var xe,pe,ke,S,H,F,U,X,te;const W=((ke=(pe=(xe=N==null?void 0:N[V])==null?void 0:xe.series)==null?void 0:pe[0])==null?void 0:ke.values)||Array(24).fill(0),ge=((F=(H=(S=B==null?void 0:B[V])==null?void 0:S.series)==null?void 0:H[0])==null?void 0:F.values)||Array(24).fill(0);q[V]={common:c,series:[{name:((te=(X=(U=N==null?void 0:N[V])==null?void 0:U.series)==null?void 0:X[0])==null?void 0:te.name)||V,values:W.map((he,Te)=>he+(ge[Te]||0))}]}}),q},[N,B]),Ae=a.useMemo(()=>On(y,b),[y,b]),Oe=a.useMemo(()=>{var A;return(A=k==null?void 0:k.series)!=null&&A.length?{series:[{name:"Question",group:"a",values:k.series[0].values.map((q,V)=>{var W;return q+(((W=k.series[1])==null?void 0:W.values[V])||0)})}],common:k.common||[]}:k},[k]),Ue=a.useMemo(()=>On(w,$),[w,$]),Xe=a.useMemo(()=>On(Oe,z),[Oe,z]),Qe=a.useMemo(()=>ga(j,J),[j,J]),nt=a.useMemo(()=>ga(E,Z),[E,Z]),dt=a.useMemo(()=>ga(M,ie),[M,ie]),He=a.useMemo(()=>Ii(v,se),[v,se]),[Ke,ft]=a.useState("question"),[_t,pt]=a.useState(!0),[st,zt]=a.useState(!1),[bt,Ge]=a.useState(!1),[lt,Ye]=a.useState(!0),[kt,ne]=a.useState(!1),[Me,We]=a.useState(!1),qe=a.useRef(null),Je=a.useRef(null),mt=a.useCallback((c,A,q)=>{const{scrollTop:V,scrollHeight:W,clientHeight:ge}=c.target;A(V<=5),q(V+ge>=W-5)},[]),ct=a.useCallback((c,A)=>{c.current&&c.current.scrollBy({top:A*80,behavior:"smooth"})},[]),ut=a.useCallback(c=>{qe.current=c,c&&Ge(c.scrollHeight>c.clientHeight)},[je]),wt=a.useCallback(c=>{Je.current=c,c&&We(c.scrollHeight>c.clientHeight)},[ae]),[yt,jt]=a.useState(!0),[St,At]=a.useState(!1),[vt,Fe]=a.useState(!1),Nt=a.useRef(null),en=a.useCallback(c=>{Nt.current=c,c&&Fe(c.scrollHeight>c.clientHeight)},[Qe,nt,dt,me]),Et=[{label:"Users",value:(o||0)+(C||0),tooltip:"Unique users across Web Portal and Kiro CLI"},{label:"Visits",value:fe,tooltip:"Total login visits on Web Portal + agent session visits on Kiro CLI"},{label:"Sessions",value:Re,tooltip:"Web Portal chat sessions + Kiro CLI sessions with chat history"},{label:"Questions",value:De,tooltip:"Total questions asked on Web Portal and Kiro CLI"}],[Yt,Pt]=a.useState(!1);return e.jsxs("div",{className:oe(Q.dashboard,Q.fadeIn,Yt&&"scrollVisible"),onMouseMove:c=>Pt(c.currentTarget.getBoundingClientRect().right-c.clientX<=50),onMouseLeave:()=>Pt(!1),children:[e.jsx("div",{className:Q.sectionTitle,children:"Agent Statistics"}),e.jsxs("div",{className:Q.topRow,style:{gridTemplateColumns:"200px 1fr 200px 200px",gridTemplateRows:"320px"},children:[e.jsxs("div",{className:Q.cardRow,style:{gridTemplateColumns:"1fr",gridTemplateRows:"repeat(3, 1fr)"},children:[e.jsx(Ce,{title:"Number of AI agents available on both Web Portal and Kiro CLI",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:1,children:e.jsxs("div",{className:Q.statCard,style:{"--card-accent":xa[0],padding:"12px 16px 14px",display:"flex",flexDirection:"row",alignItems:"flex-start",justifyContent:"space-between",gap:12,overflow:"hidden"},children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:6},children:[e.jsx("div",{className:"stat-label",children:"Agents"}),e.jsx("div",{className:"stat-value",children:Y})]}),e.jsxs("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:4,flex:1,overflow:"hidden"},children:[((ae==null?void 0:ae.common)||[]).slice(0,5).map((c,A)=>e.jsx("span",{style:{fontSize:9,padding:"2px 6px",borderRadius:3,background:"transparent",border:"1px dashed rgba(204,204,204,0.7)",color:"#999",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",textAlign:"center",...A===0?{gridColumn:"1 / -1",justifySelf:"end"}:{}},children:c},A)),((ae==null?void 0:ae.common)||[]).length>5&&e.jsxs("span",{style:{fontSize:9,opacity:.5,gridColumn:"1 / -1",justifySelf:"end"},children:["+",((ae==null?void 0:ae.common)||[]).length-5]})]}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:Le.pageHeaderTitleColor},children:G})]})}),e.jsx("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:10},children:Et.slice(0,2).map((c,A)=>e.jsx(Ce,{title:c.tooltip,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:1,children:e.jsxs("div",{className:Q.statCard,style:{"--card-accent":xa[A+1]},children:[e.jsx("div",{className:"stat-label",children:c.label}),e.jsx("div",{className:"stat-value",children:c.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:Le.pageHeaderTitleColor},children:G})]})},A))}),e.jsx("div",{style:{display:"grid",gridTemplateColumns:"1fr 1fr",gap:10},children:Et.slice(2,4).map((c,A)=>e.jsx(Ce,{title:c.tooltip,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:1,children:e.jsxs("div",{className:Q.statCard,style:{"--card-accent":xa[A+3]},children:[e.jsx("div",{className:"stat-label",children:c.label}),e.jsx("div",{className:"stat-value",children:c.value}),e.jsx("span",{style:{position:"absolute",bottom:4,left:8,fontSize:9,opacity:.6,fontStyle:"italic",color:Le.pageHeaderTitleColor},children:G})]})},A))})]}),e.jsxs("div",{className:oe(Q.panel,Q.visitorTrendPanel,ce),style:{overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,padding:"12px 14px",position:"relative"},children:[e.jsxs("div",{className:"panel-header",style:{marginBottom:8},children:[e.jsx(Ce,{title:"Last 7 days from today",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:"Agent 7 Days (Combined)"})}),e.jsx("div",{className:"panel-actions",style:{gap:4},children:["question","session","user"].map(c=>e.jsx("span",{onClick:()=>be(c),style:{cursor:"pointer",padding:"3px 10px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:me===c?600:400,border:me===c?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:me===c?"#e6a817":Le.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:c.charAt(0).toUpperCase()+c.slice(1)+"s"},c))})]}),e.jsx("div",{className:"panel-body",ref:en,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:c=>mt(c,jt,At),children:e.jsxs("table",{className:Q.dataTable,children:[e.jsx("thead",{children:e.jsx("tr",{children:Va.map(c=>e.jsx("th",{children:c.title},c.key))})}),e.jsx("tbody",{children:(me==="session"?nt||[]:me==="user"?dt||[]:Qe||[]).map((c,A)=>e.jsx("tr",{children:Va.map(q=>e.jsx("td",{children:c[q.key]},q.key))},A))})]})}),vt&&!yt&&e.jsx("span",{className:oe(Q.scrollHint,Q.scrollHintUp),onClick:()=>ct(Nt,-1),children:"↑"}),vt&&!St&&e.jsx("span",{className:oe(Q.scrollHint,Q.scrollHintDown),onClick:()=>ct(Nt,1),children:"↓"})]}),e.jsxs("div",{className:oe(Q.panel,Q.visitorTrendPanel,ce),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${ee} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`User Rank (${G})`})})}),e.jsx("div",{className:"panel-body scrollable",ref:ut,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:c=>mt(c,pt,zt),children:((je==null?void 0:je.common)||[]).map((c,A)=>{var xe,pe,ke,S,H,F,U;const q=((ke=(pe=(xe=je==null?void 0:je.series)==null?void 0:xe[0])==null?void 0:pe.values)==null?void 0:ke[A])||0,V=(((H=(S=je==null?void 0:je.series)==null?void 0:S[0])==null?void 0:H.values)||[]).reduce((X,te)=>X+te,0),W=Math.max(...((U=(F=je==null?void 0:je.series)==null?void 0:F[0])==null?void 0:U.values)||[1]),ge=V>0?(q/V*100).toFixed(1):"0.0";return e.jsxs("div",{className:Q.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:c}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${q/W*100}%`,height:"100%",borderRadius:3,background:qn[A%qn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[q,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",ge,"%)"]})]})]})]},A)})}),bt&&!_t&&e.jsx("span",{className:oe(Q.scrollHint,Q.scrollHintUp),onClick:()=>ct(qe,-1),children:"↑"}),bt&&!st&&e.jsx("span",{className:oe(Q.scrollHint,Q.scrollHintDown),onClick:()=>ct(qe,1),children:"↓"})]}),e.jsxs("div",{className:oe(Q.panel,Q.visitorTrendPanel,ce),style:{padding:"12px 14px",overflow:"hidden",display:"flex",flexDirection:"column",minHeight:0,position:"relative"},children:[e.jsx("div",{className:"panel-header",style:{marginBottom:8},children:e.jsx(Ce,{title:`Last ${ee} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Q Rank (${G})`})})}),e.jsx("div",{className:"panel-body scrollable",ref:wt,style:{overflowY:"auto",flex:1,scrollbarWidth:"none"},onScroll:c=>mt(c,Ye,ne),children:((ae==null?void 0:ae.common)||[]).map((c,A)=>{var xe,pe,ke,S,H,F,U;const q=((ke=(pe=(xe=ae==null?void 0:ae.series)==null?void 0:xe[0])==null?void 0:pe.values)==null?void 0:ke[A])||0,V=(((H=(S=ae==null?void 0:ae.series)==null?void 0:S[0])==null?void 0:H.values)||[]).reduce((X,te)=>X+te,0),W=Math.max(...((U=(F=ae==null?void 0:ae.series)==null?void 0:F[0])==null?void 0:U.values)||[1]),ge=V>0?(q/V*100).toFixed(1):"0.0";return e.jsxs("div",{className:Q.rankItem,children:[e.jsx("div",{style:{fontSize:12,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",color:"#b0a060",marginBottom:3},children:c}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6},children:[e.jsx("div",{style:{width:110,height:6,borderRadius:3,background:"rgba(69,113,209,0.12)",overflow:"hidden"},children:e.jsx("div",{style:{width:`${q/W*100}%`,height:"100%",borderRadius:3,background:qn[A%qn.length]}})}),e.jsxs("span",{style:{fontWeight:600,fontSize:11,opacity:.5},children:[q,e.jsxs("span",{style:{color:"#ce93d8"},children:["(",ge,"%)"]})]})]})]},A)})}),Me&&!lt&&e.jsx("span",{className:oe(Q.scrollHint,Q.scrollHintUp),onClick:()=>ct(Je,-1),children:"↑"}),Me&&!kt&&e.jsx("span",{className:oe(Q.scrollHint,Q.scrollHintDown),onClick:()=>ct(Je,1),children:"↓"})]})]}),e.jsxs("div",{className:Q.middleRow,children:[e.jsxs("div",{className:oe(Q.panel,Q.trendPanel,ce),children:[e.jsxs("div",{className:"panel-header",children:[e.jsx(Ce,{title:[0,5].includes(t.selectedDropdownValue)?`Last ${ee} days from today`:t.selectedDropdownValue===4?"Up to last completed month":"Up to last completed week (Mon ~ +6 days)",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:P("genAi.visitTrend")+` (Combined · ${G})`})}),e.jsx("div",{className:"panel-actions",style:{marginRight:20,gap:4},children:["question","session","visitor","user"].map(c=>e.jsx("span",{onClick:()=>we(c),style:{cursor:"pointer",padding:"3px 10px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:de===c?600:400,background:"transparent",border:de===c?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:de===c?"#e6a817":Le.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:c.charAt(0).toUpperCase()+c.slice(1)+"s"},c))})]}),e.jsxs("div",{className:"panel-body",style:{minHeight:260,position:"relative"},children:[e.jsx("div",{style:de==="session"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:ln(Ue)&&e.jsx(R.StackedAreaChart,{id:"combinedSessionLine",data:Ue,height:260,colorScale:le,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:de==="question"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:ln(Xe)&&e.jsx(R.StackedAreaChart,{id:"combinedQuestionLine",data:Xe,height:260,colorScale:le,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:de==="visitor"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:ln(ye)&&e.jsx(R.StackedAreaChart,{id:"combinedVisitorAreaLine",data:ye,height:260,colorScale:le,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})}),e.jsx("div",{style:de==="user"?void 0:{position:"absolute",top:0,left:0,right:0,visibility:"hidden",pointerEvents:"none"},children:ln(Ae)&&e.jsx(R.StackedAreaChart,{id:"combinedUserLine",data:Ae,height:260,colorScale:le,y:{unit:"Count"},margin:{left:35},x:{scaleType:"time",tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},format:{input:"%Y-%m-%d"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isHidden:!0},interpolation:{name:"curve-monotone-x"}})})]})]}),e.jsxs("div",{className:oe(Q.panel,Q.rightPanel,ce),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:`Last ${ee} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsxs("span",{className:"panel-title",children:["Peak Hours (Combined · ",G,")"]})})}),e.jsx("div",{className:"panel-body",children:e.jsx(R.BarChart,{id:"combinedPeakHoursBar",data:($e==null?void 0:$e[de])||{common:[...Array(24)].map((c,A)=>String(A).padStart(2,"0")),series:[{name:"Count",values:Array(24).fill(0)}]},vertical:!0,height:260,colorScale:le,y:{unit:"Count",min:0,max:Math.max(1,...((ht=(Kt=(Xt=$e==null?void 0:$e[de])==null?void 0:Xt.series)==null?void 0:Kt[0])==null?void 0:ht.values)||[0])},margin:{left:35},legend:{isHidden:!0}})})]})]}),e.jsxs("div",{className:Q.bottomRow,children:[e.jsxs("div",{className:oe(Q.panel,Q.donutPanel,ce),children:[e.jsxs("div",{className:"panel-header",style:{flexDirection:"row",alignItems:"center",gap:8},children:[e.jsx(Ce,{title:`Last ${ee} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`Usage Pie (${G})`})}),e.jsx("div",{className:"panel-actions",style:{marginLeft:0,gap:2},children:["question","visitor","session"].map(c=>e.jsx("span",{onClick:()=>ft(c),style:{cursor:"pointer",padding:"2px 5px",borderRadius:10,fontSize:11,opacity:.7,fontWeight:Ke===c?600:400,background:"transparent",border:Ke===c?"1px solid rgba(69,113,209,0.3)":"1px solid transparent",color:Ke===c?"#e6a817":Le.pageHeaderTitleColor,userSelect:"none",transition:"all 0.2s"},children:c.charAt(0).toUpperCase()+c.slice(1)+"s"},c))})]}),e.jsx("div",{className:"panel-body",children:Ke==="visitor"?e.jsx(R.Donut,{id:"combinedAgentVisitorDonut",data:{series:((L==null?void 0:L.common)||[]).map((c,A)=>{var q,V,W;return{name:c,values:[((W=(V=(q=L==null?void 0:L.series)==null?void 0:q[0])==null?void 0:V.values)==null?void 0:W[A])??0]}})},showValue:!0,unit:"V",legend:{isHidden:!0},colorScale:le},"visitor"):Ke==="session"?e.jsx(R.Donut,{id:"combinedAgentSessionDonut",data:{series:((K==null?void 0:K.common)||[]).map((c,A)=>{var q,V,W;return{name:c,values:[((W=(V=(q=K==null?void 0:K.series)==null?void 0:q[0])==null?void 0:V.values)==null?void 0:W[A])??0]}})},showValue:!0,unit:"S",legend:{isHidden:!0},colorScale:le},"session"):e.jsx(R.Donut,{id:"combinedAgentQuestionDonut",data:{series:((ae==null?void 0:ae.common)||[]).map((c,A)=>{var q,V,W;return{name:c,values:[((W=(V=(q=ae==null?void 0:ae.series)==null?void 0:q[0])==null?void 0:V.values)==null?void 0:W[A])??0]}})},showValue:!0,unit:"Q",legend:{isHidden:!0},colorScale:le},"question")})]}),e.jsxs("div",{className:oe(Q.panel,Q.rightPanel,ce),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:`Last ${ee} days from today`,placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:`${Ke==="visitor"?"Visitor":Ke==="session"?"Session":"Question"} Breakdown (${G})`})})}),e.jsx("div",{className:"panel-body",children:Ke==="visitor"?ln(L)&&e.jsx(R.BarChart,{id:"combinedAgentVisitorBar",data:L,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((Jt=L==null?void 0:L.common)==null?void 0:Jt.length)||1)*36),colorScale:le,x:{unit:"Count"},margin:{left:10}}):Ke==="session"?ln(K)&&e.jsx(R.BarChart,{id:"combinedAgentSessionBar",data:K,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((Qt=K==null?void 0:K.common)==null?void 0:Qt.length)||1)*36),colorScale:le,x:{unit:"Count"},margin:{left:10}}):ln(ae)&&e.jsx(R.BarChart,{id:"combinedAgentQuestionBar",data:ae,horizontal:!0,legend:{isHidden:!0},height:Math.max(260,(((l=ae==null?void 0:ae.common)==null?void 0:l.length)||1)*36),colorScale:le,x:{unit:"Count"},margin:{left:10}})})]})]}),e.jsxs("div",{className:oe(Q.panel,Q.trendPanel,ce),children:[e.jsx("div",{className:"panel-header",children:e.jsx(Ce,{title:[0,5].includes(t.selectedDropdownValue)?`Last ${ee} days from today`:t.selectedDropdownValue===4?"Up to last completed month":"Up to last completed week (Mon ~ +6 days)",placement:"top",color:"rgba(51, 51, 51, 0.7)",overlayInnerStyle:{color:"#f0f4c3"},mouseEnterDelay:.5,children:e.jsx("span",{className:"panel-title",children:P("genAi.agentQuestionTrend")+` (All Agents · ${G})`})})}),e.jsx("div",{className:"panel-body",children:ln(He)&&e.jsx(R.LineChart,{id:"combinedAgentQuestionTrendLine",data:He,height:200,colorScale:le,y:{unit:"Count"},margin:{left:35},x:{isTime:!0,tickFormat:t.selectedDropdownValue===0?"%b %d":t.selectedDropdownValue===4?"%y %b":"%y W%V"},tooltip:{format:t.selectedDropdownValue===0?{title:"%d %B",value:"d"}:t.selectedDropdownValue===4?{title:"%B %Y",value:"d"}:{title:"W%V (%b %d ~ +6d)",value:"d"}},legend:{isTruncated:!1},interpolation:{name:"curve-monotone-x",showMarkers:!0}})})]})]})}var Di={common:[],series:[]},Mi={series:[]},Ei={series:[]},Pi={series:[],common:[]},Hi={common:[],series:[]},Fi={common:[],series:[]},Ua={common:[],series:[]},Ga={series:[],common:[]},Ya={series:[],common:[]},Wn={series:[],common:[]},Xa={series:[],common:[]},qi=[],Ka=[],Oi=[];const Wi=ot(({token:t,css:n})=>({statisticContainer:n`
        margin: 1px auto;
        width: 75vw;
        height: calc(100vh - 120px);
        overflow: hidden;
        scrollbar-width: none;
        -ms-overflow-style: none;
        &::-webkit-scrollbar { display: none; }
        background-color: ${t.colorBgLayout} !important;
        color: ${t.colorText} !important;
        //border: 1px solid ${t.colorBorder} !important;
        border-radius: ${t.borderRadius}px;
        gap: 1%;
        animation: fadeInOnly 0.6s ease-in;
        
        @keyframes fadeInOnly {
            from {
                opacity: 0;
            }
            to {
                opacity: 1;
            }
        }

        .statistic-firstDiv {
            display: flex;
            justify-content: space-between;
            align-items: center;
            user-select: none;
            min-height: 80px;
            height: 80px;
            border-bottom: 1px solid ${t.colorBorder};
            color: ${t.pageHeaderTitleColor};
        }

        .tabs {
          .titles {
            .tab-title {
              transition: transform 0.2s ease;
              outline: none !important;

              &:hover {
                font-weight: 600;
                background: ${t.primaryGradient};
                background-size: 200% auto !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                animation: gradient-shift 7s linear infinite !important;
              }
              
              &[selected] {
                font-weight: 600 !important;
                background: ${t.primaryGradient};
                background-size: 200% auto !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                animation: gradient-shift 7s linear infinite !important;
              }
            }
          }
        }

        .statistic-header {
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            font-size: 20px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${t.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin: 0;
        }

    `,loading:n`
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        color: ${t.colorTextQuaternary} !important;
    `}));function Ja(t){return t==="tab1"||t==="tab2"||t==="tab3"?"visit":t==="tab4"?"grade":t==="tab5"?"feedback":null}const Vi=["eeeeeee","ejiomaa"];function Ui(){const{t}=Ze(),[n,p]=a.useState(!1),{styles:o,cx:r}=Wi(),i=a.useMemo(()=>{try{return JSON.parse(xn("userInfo")||"{}").eid||""}catch{return""}},[]),d=Vi.includes(i),[s,x]=a.useState("tab1"),[g,w]=a.useState(2),k=a.useRef(Ja("tab1")),[_,y]=a.useState({agentComment:Mi,feedbackData:Di,feedbackDataRadar:Fi,agentRate:Ei,agentRateTrend:Pi,aveRateData:0,aveRateHunData:0,rateCount:0,commentCount:0,agentAverageGrade:Hi,agentRateWeek:Oi}),[j,E]=a.useState({visitCount:0,webUserCount:0,questionCount:0,sessionCount:0,sessionQuestionCount:0,questionForAgent:Ua,userForAgent:{common:[],series:[]},sessionForAgent:{common:[],series:[]},sessionCountTrend:Ga,questionCountTrend:Ya,visitCountTrend:Wn,webUserCountTrend:Wn,agentQuestionWeek:Ka,agentSessionWeek:[],agentUserWeek:[],kiroUserCount:0,kiroQuestionCount:0,kiroSessionCount:0,kiroSessionQuestionCount:0,kiroQuestionForAgent:Ua,kiroUserForAgent:{common:[],series:[]},kiroSessionForAgent:{common:[],series:[]},kiroSessionChatOnlyForAgent:{common:[],series:[]},kiroSessionCountTrend:Ga,kiroQuestionCountTrend:Ya,kiroUserCountTrend:Wn,kiroVisitorCountTrend:Wn,kiroAgentQuestionWeek:Ka,kiroAgentSessionWeek:[],kiroAgentVisitorWeek:[],kiroAgentUserWeek:[],kiroAgentQuestionTrend:Xa,agentQuestionTrend:Xa,skillUserCount:0,skillCount:0,skillSessionCount:0,skillInvocationCount:0,skillUserRank:{common:[],series:[]},skillInvocationRank:{common:[],series:[]},skillInvocationWeek:[]}),[M,v]=a.useState({feedbackDetail:qi}),C=async()=>{try{const h=await Br({selectedDropdownValue:g});return h.code===200?h.data:(Ve.error("Feedback","Get grade stats failed"),null)}catch(h){return console.error("request failed",h),Ve.error("Error","Network error!"),null}},u=async()=>{try{const h=await Ar({selectedDropdownValue:g});return h.code===200?h.data:(Ve.error("Feedback","Get grade stats failed"),null)}catch(h){return console.error("request failed",h),Ve.error("Error","Network error!"),null}},m=async()=>{try{const h=await Lr({selectedDropdownValue:g});return h.code===200?h.data:(Ve.error("Feedback","Get feedback detail failed"),null)}catch(h){return console.error("request failed",h),Ve.error("Error","Network error!"),null}},T=async h=>{const $=Ja(h),z=k.current;if(k.current=$,$===z)return;let b;p(!0);try{h==="tab1"||h==="tab2"||h==="tab3"?(b=await u(),b&&E(b)):h==="tab4"?(b=await C(),b&&y(b)):h==="tab5"&&(b=await m(),b&&v(b))}catch(O){console.error(`get ${h} failed:`,O)}finally{p(!1)}},f=[{value:0,label:"1 Month"},{value:1,label:"3 Month"},{value:2,label:"6 Month"},{value:3,label:"12 Month"},{value:4,label:"Infinite"}],D=h=>{const $=f.find(z=>z.value===h);return $?$.label:""},I=a.useMemo(()=>D(g),[g]);return a.useEffect(()=>{T(s)},[s]),a.useEffect(()=>{k.current=null,T(s)},[g]),e.jsxs("div",{className:o.statisticContainer,children:[e.jsxs("div",{className:"statistic-firstDiv",children:[e.jsx("div",{className:"statistic-header",children:t("genAi.statistics")}),e.jsxs("div",{className:"statistic-dropdown",children:[e.jsx(R.Button,{onClick:()=>{k.current=null,T(s)},style:{marginRight:8},children:"Refresh"}),e.jsx(R.Dropdown,{label:I,primary:!0,onChange:h=>w(h.target.value),children:f.map(h=>e.jsx(R.MenuItem,{value:h.value,onClick:()=>w(h.value),children:h.label},h.value))})]})]}),e.jsx(gn,{spinning:n,tip:"Loading...",children:e.jsxs(R.Tabs,{children:[e.jsx(R.Tab,{title:"Unified Stats Dashboard(1)",selected:s==="tab1",onClick:()=>x("tab1"),style:{userSelect:"none"},children:s==="tab1"&&e.jsx(Ri,{...j,selectedDropdownValue:{selectedDropdownValue:g},activeTab:s})}),e.jsx(R.Tab,{title:"Web Portal Stats Dashboard(2)",selected:s==="tab2",onClick:()=>x("tab2"),style:{userSelect:"none"},children:s==="tab2"&&e.jsx(zi,{...j,selectedDropdownValue:{selectedDropdownValue:g},activeTab:s})}),e.jsx(R.Tab,{title:"Kiro CLI Stats Dashboard(3)",selected:s==="tab3",onClick:()=>x("tab3"),style:{userSelect:"none"},children:s==="tab3"&&e.jsx(Li,{selectedDropdownValue:{selectedDropdownValue:g},activeTab:s,kiroUserCount:j.kiroUserCount,kiroQuestionCount:j.kiroQuestionCount,kiroSessionCount:j.kiroSessionCount,kiroSessionQuestionCount:j.kiroSessionQuestionCount,kiroQuestionForAgent:j.kiroQuestionForAgent,kiroUserForAgent:j.kiroUserForAgent,kiroSessionForAgent:j.kiroSessionForAgent,kiroSessionChatOnlyForAgent:j.kiroSessionChatOnlyForAgent,kiroSessionCountTrend:j.kiroSessionCountTrend,kiroQuestionCountTrend:j.kiroQuestionCountTrend,kiroUserCountTrend:j.kiroUserCountTrend,kiroVisitorCountTrend:j.kiroVisitorCountTrend,kiroAgentQuestionWeek:j.kiroAgentQuestionWeek,kiroAgentSessionWeek:j.kiroAgentSessionWeek,kiroAgentVisitorWeek:j.kiroAgentVisitorWeek,kiroAgentUserWeek:j.kiroAgentUserWeek,kiroAgentQuestionTrend:j.kiroAgentQuestionTrend,skillUserCount:j.skillUserCount,skillCount:j.skillCount,skillSessionCount:j.skillSessionCount,skillInvocationCount:j.skillInvocationCount,skillUserRank:j.skillUserRank,skillInvocationRank:j.skillInvocationRank,skillInvocationWeek:j.skillInvocationWeek,kiroPeakHours:j.kiroPeakHours})}),d&&e.jsx(R.Tab,{title:t("genAi.feedbackStats")+"(4)",selected:s==="tab4",onClick:()=>x("tab4"),style:{userSelect:"none"},children:s==="tab4"&&e.jsx(Ti,{..._,selectedDropdownValue:{selectedDropdownValue:g}})}),d&&e.jsx(R.Tab,{title:t("genAi.feedbackDetail")+"(5)",selected:s==="tab5",onClick:()=>x("tab5"),style:{userSelect:"none"},children:s==="tab5"&&e.jsx(Bi,{...M,selectedDropdownValue:{selectedDropdownValue:g}})})]})})]})}const _a=ot(({token:t,css:n})=>({statisticContainerFeedbackList:n`
        width: 100% !important;
        height: auto !important;
        padding: 2px !important;
        margin: 1px !important;
        background-color: ${t.colorBgLayout} !important;
        color: ${t.colorText} !important;
        font-family: ${t.fontFamily} !important;
        box-sizing: border-box;
        opacity: 0;
        transform: perspective(800px) rotateX(-10deg);
        animation: flipIn 0.5s ease-out 0.1s forwards;
        
        @keyframes flipIn {
            to {
                opacity: 1;
                transform: perspective(800px) rotateX(0);
            }
        }

        td {
          border-top: 1px solid ${t.colorBorder} !important;
          border-bottom: 1px solid ${t.colorBorder} !important;
          font-size: 12px !important;
        }

        .statistic-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 16px;
            box-sizing: border-box;
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;
        }

        .rate-comment {
            width: 100% !important;
            padding: 5px;
            margin-top: 10px;
            display: inline-block;
            text-align: center;
            box-sizing: border-box;
            color: ${t.colorText} !important;

            .rate-comment-count {
                margin-top: 10px;
                margin-bottom: 10px;
                font-size: 34px;
                font-display: auto;
                box-sizing: border-box;
                color: ${t.colorTextSecondary} !important;
                //font-weight : 10 !important;
            }
        }
    `,mdTable:n`
      .table {
        width: auto;
        //border: 1px solid #ddd;
        max-width: 100%;
        margin-bottom: 20px;
        border-collapse: collapse;
        background-color: transparent;


        thead > tr > th {
          padding: 8px;
          line-height: 1.4285714;
          border: none !important;
          border-bottom: 2px solid ${t.colorBorder} !important;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${t.colorBgLayout} !important;
        }

        tbody > tr:hover > td,
        tbody > tr:hover > th {
          background-color: ${t.colorBgTextHover} !important;
        }

    
        tbody > tr > td {
          padding: 8px;
          line-height: 1.4285714;
          vertical-align: top;
          border: none;
          border-bottom: 1px solid ${t.colorBorder} !important;
        }

        
      }

      .table:after {
          background-color: ${t.colorBorder} !important;
        }
    `}));function Gi({accountApproval:t,selectedDropdownValue:n}){const{username:p}=Mt(),{t:o}=Ze(),{styles:r,cx:i}=_a(),{usedTheme:d}=Gt(),s=a.useMemo(()=>d[0]===0?"light":"dark",[d]),x=[{title:"ID",attribute:"id",width:"60px"},{title:"Signum",attribute:"eid",width:"100px"},{title:"Name",attribute:"user_name",width:"120px"},{title:"Email",attribute:"email",width:"150px"},{title:"Group",attribute:"solu_group",width:"100px"},{title:"Application Time",attribute:"create_time",width:"150px"},{title:"Update Time",attribute:"update_time",width:"150px"},{title:"Approver",attribute:"approver",width:"120px"}],[g,w]=a.useState(t),[k,_]=a.useState(!1),[y,j]=a.useState(g),[E,M]=a.useState({key:null,direction:"asc"}),v=h=>{const $=E.key===h&&E.direction==="asc"?"desc":"asc";M({key:h,direction:$})},C=()=>{if(!Array.isArray(g))return[];let h=[...g];return E.key&&h.sort(($,z)=>{let b=$[E.key],O=z[E.key];return b==null&&(b=""),O==null&&(O=""),b=b.toString().toLowerCase(),O=O.toString().toLowerCase(),b<O?E.direction==="asc"?-1:1:b>O?E.direction==="asc"?1:-1:0}),h};a.useEffect(()=>{j(C())},[g,E]);const[u,m]=a.useState(1),T=8,f=a.useMemo(()=>g.reduce((h,$)=>$.selected?h+1:h,0),[g]),D=async h=>{try{const $=await Ir({idx:h,selectedDropdownValue:n,approver:p});if($.code===200)w(Array.isArray($.data)?$.data:[]);else return Ve.error("Feedback","Get account that waiting for approval failed"),null}catch($){return console.error("request failed",$),Ve.error("Error","Network error!"),null}},I=async h=>{try{const $=await jo({idx:h,selectedDropdownValue:n,getApprovalData:!0,approver:p});if($.code===200)w(Array.isArray($.data)?$.data:[]);else return Ve.error("Feedback","Delete account that waiting for approval failed"),null}catch($){return console.error("request failed",$),Ve.error("Error","Network error!"),null}};return e.jsx("div",{className:"row",children:e.jsx("div",{className:"row g-1",children:e.jsx("div",{className:"column sm-12",children:e.jsxs("div",{className:i(r.statisticContainerFeedbackList,s),children:[e.jsx("div",{className:"statistic-name",children:o("genAi.accountApproval")}),e.jsxs("div",{className:"feedback-list",children:[e.jsxs("div",{className:"table-top",children:[e.jsx("div",{className:"table-top-left",children:e.jsxs("div",{className:"table-info",children:[e.jsxs("span",{children:[(u-1)*T+1," - ",Math.min(u*T,g.length)," of"]}),e.jsxs("span",{children:[" ",g.length," items"]}),e.jsx("span",{children:f>0&&` | ${f} selected`})]})}),e.jsx("div",{className:"table-top-right",children:e.jsx("div",{className:"table-buttons",children:e.jsx(R.Button,{icon:k?"filter":"filter-off",onClick:()=>_(!k),children:"Filter"})})})]}),e.jsx(R.Table,{id:"multi-select-table",className:r.mdTable,columns:x.map(h=>({...h,title:e.jsxs("span",{style:{cursor:"pointer",userSelect:"none"},onClick:()=>v(h.attribute),children:[h.title,E.key===h.attribute&&e.jsx("span",{style:{marginLeft:"4px"},children:E.direction==="asc"?"↑":"↓"})]})})),multiSelect:!1,rowActions:!0,onSelect:h=>{const $=(u-1)*T,z=u*T,b=h.map(O=>O+(u-1)*T);w(g.map((O,J)=>J>=$&&J<z?{...O,selected:b.includes(J),key:O.id||`row-${J}`}:{...O,key:O.id||`row-${J}`}))},filters:e.jsxs(R.Row,{children:[e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"id",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({id:$})=>$.toLowerCase().includes(h.target.value.toLowerCase())))})},7),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"eid",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({eid:$})=>$.toLowerCase().includes(h.target.value.toLowerCase())))})},0),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"user_name",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({user_name:$})=>$.toString().includes(h.target.value)))})},2),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"email",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({email:$})=>$.toLowerCase().includes(h.target.value.toLowerCase())))})},1),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"solu_group",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({solu_group:$})=>$.toString().includes(h.target.value)))})},3),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"create_time",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({create_time:$})=>$.toString().includes(h.target.value)))})},4),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"update_time",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({update_time:$})=>$.toString().includes(h.target.value)))})},5),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"approver",placeholder:"Filter",fullwidth:!0,onChange:h=>j(g.filter(({approver:$})=>$.toString().includes(h.target.value)))})},6)]}),showFilters:k,children:y.slice((u-1)*T,u*T).map((h,$)=>e.jsx(R.Row,{selected:h.selected,disabled:h.disabled,actions:[e.jsxs(R.Dropdown,{more:!0,children:[e.jsx(R.MenuItem,{value:0,id:h.id,onClick:()=>D(h.id),children:"Approve"},0),e.jsx(R.MenuItem,{value:1,id:h.id,onClick:()=>I(h.id),children:"Delete"},1)]},"actions")],children:x.map(({attribute:z},b)=>e.jsx(R.Cell,{children:h[z]},b))},$))}),e.jsx(R.Pagination,{numPages:Math.ceil(y.length/T),selectedPage:u,onPaginationChangePage:m})]})]})})})})}function Yi({accountAll:t,selectedDropdownValue:n}){const{username:p}=Mt(),{t:o}=Ze(),{styles:r,cx:i}=_a(),{usedTheme:d}=Gt(),s=a.useMemo(()=>d[0]===0?"light":"dark",[d]),x=[{title:"ID",attribute:"id",width:"30px"},{title:"Signum",attribute:"eid",width:"60px"},{title:"Name",attribute:"user_name",width:"120px"},{title:"Email",attribute:"email",width:"150px"},{title:"Group",attribute:"solu_group",width:"120px"},{title:"Application Time",attribute:"create_time",width:"150px"},{title:"Update Time",attribute:"update_time",width:"150px"},{title:"Approver",attribute:"approver",width:"120px"},{title:"Order",attribute:"order",width:"50px"},{title:"SSO Order",attribute:"sso_order",width:"90px"}],[g,w]=a.useState(t),[k,_]=a.useState(!1),[y,j]=a.useState(g),[E,M]=a.useState({key:"update_time",direction:"desc"}),v=I=>{const h=E.key===I&&E.direction==="asc"?"desc":"asc";M({key:I,direction:h})},C=()=>{let I=[...g];return E.key&&I.sort((h,$)=>{let z=h[E.key],b=$[E.key];return z==null&&(z=""),b==null&&(b=""),z=z.toString().toLowerCase(),b=b.toString().toLowerCase(),z<b?E.direction==="asc"?-1:1:z>b?E.direction==="asc"?1:-1:0}),I};a.useEffect(()=>{j(C())},[g,E]);const[u,m]=a.useState(1),T=8,f=a.useMemo(()=>{g.reduce((I,h)=>h.selected?I+1:I,[g])}),D=async I=>{try{const h=await jo({idx:I,selectedDropdownValue:n,getApprovalData:!1,approver:p});if(h.code===200)w(h.data.accountAll||h.data);else return Ve.error("Feedback","Delete account that waiting for approval failed"),null}catch(h){return console.error("request failed",h),Ve.error("Error","Network error!"),null}};return e.jsx("div",{className:"row",children:e.jsx("div",{className:"row g-1",children:e.jsx("div",{className:"column sm-12",children:e.jsxs("div",{className:i(r.statisticContainerFeedbackList,s),children:[e.jsx("div",{className:"statistic-name",children:o("genAi.accountAll")}),e.jsxs("div",{className:"feedback-list",children:[e.jsxs("div",{className:"table-top",children:[e.jsx("div",{className:"table-top-left",children:e.jsxs("div",{className:"table-info",children:[e.jsxs("span",{children:[(u-1)*T+1," - ",Math.min(u*T,g.length)," of"]}),e.jsxs("span",{children:[" ",g.length," items"]}),e.jsx("span",{children:f>0&&` | ${f} selected`})]})}),e.jsx("div",{className:"table-top-right",children:e.jsx("div",{className:"table-buttons",children:e.jsx(R.Button,{icon:k?"filter":"filter-off",onClick:()=>_(!k),children:"Filter"})})})]}),e.jsx(R.Table,{id:"multi-select-table",className:r.mdTable,columns:x.map(I=>({...I,title:e.jsxs("span",{style:{cursor:"pointer",userSelect:"none"},onClick:()=>v(I.attribute),children:[I.title,E.key===I.attribute&&e.jsx("span",{style:{marginLeft:"4px"},children:E.direction==="asc"?"↑":"↓"})]})})),multiSelect:!1,rowActions:!0,onSelect:I=>{const h=(u-1)*T,$=u*T,z=I.map(b=>b+(u-1)*T);w(g.map((b,O)=>O>=h&&O<$?{...b,selected:z.includes(O),key:b.id||`row-${O}`}:{...b,key:b.id||`row-${O}`}))},filters:e.jsxs(R.Row,{children:[e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"id",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({id:h})=>h.toLowerCase().includes(I.target.value.toLowerCase())))})},7),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"eid",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({eid:h})=>h.toLowerCase().includes(I.target.value.toLowerCase())))})},0),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"user_name",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({user_name:h})=>h.toString().includes(I.target.value)))})},2),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"email",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({email:h})=>h.toLowerCase().includes(I.target.value.toLowerCase())))})},1),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"solu_group",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({solu_group:h})=>h.toString().includes(I.target.value)))})},3),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"create_time",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({create_time:h})=>h.toString().includes(I.target.value)))})},4),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"update_time",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({update_time:h})=>h.toString().includes(I.target.value)))})},5),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"approver",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({approver:h})=>h.toString().includes(I.target.value)))})},6),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"order",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({order:h})=>h.toString().includes(I.target.value)))})},8),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"sso_order",placeholder:"Filter",fullwidth:!0,onChange:I=>j(g.filter(({sso_order:h})=>h.toString().includes(I.target.value)))})},9)]}),showFilters:k,children:y.slice((u-1)*T,u*T).map((I,h)=>e.jsx(R.Row,{selected:I.selected,disabled:I.disabled,actions:[e.jsx(R.Dropdown,{more:!0,children:e.jsx(R.MenuItem,{value:0,id:I.id,onClick:()=>D(I.id),children:"Delete"},0)},"actions")],children:x.map(({attribute:$},z)=>e.jsx(R.Cell,{children:I[$]},z))},h))}),e.jsx(R.Pagination,{numPages:Math.ceil(y.length/T),selectedPage:u,onPaginationChangePage:m})]})]})})})})}const Xi=ot(({token:t,css:n})=>({statisticContainerFeedbackList:n`
        width: 100% !important;
        height: auto !important;
        padding: 2px !important;
        margin: 1px !important;
        background-color: ${t.colorBgLayout} !important;
        color: ${t.colorText} !important;
        font-family: ${t.fontFamily} !important;
        box-sizing: border-box;
        opacity: 0;
        transform: translateX(30px);
        animation: slideInFromRight 0.5s ease-out 0.1s forwards;
        
        @keyframes slideInFromRight {
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        td {
          border-top: 1px solid ${t.colorBorder} !important;
          border-bottom: 1px solid ${t.colorBorder} !important;
          font-size: 12px !important;
        }

        .statistic-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 16px;
            box-sizing: border-box;
            color: ${t.colorText} !important;
            font-family: ${t.fontFamily} !important;
        }

        .rate-comment {
            width: 100% !important;
            padding: 5px;
            margin-top: 10px;
            display: inline-block;
            text-align: center;
            box-sizing: border-box;
            color: ${t.colorText} !important;

            .rate-comment-count {
                margin-top: 10px;
                margin-bottom: 10px;
                font-size: 34px;
                font-display: auto;
                box-sizing: border-box;
                color: ${t.colorTextSecondary} !important;
                //font-weight : 10 !important;
            }
        }
    `,mdTable:n`
      .table {
        width: auto;
        //border: 1px solid #ddd;
        max-width: 100%;
        margin-bottom: 20px;
        border-collapse: collapse;
        background-color: transparent;


        thead > tr > th {
          padding: 8px;
          line-height: 1.4285714;
          border: none !important;
          border-bottom: 2px solid ${t.colorBorder} !important;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${t.colorBgLayout} !important;
        }

        tbody > tr:hover > td,
        tbody > tr:hover > th {
          background-color: ${t.colorBgTextHover} !important;
        }

    
        tbody > tr > td {
          padding: 8px;
          line-height: 1.4285714;
          vertical-align: top;
          border: none;
          border-bottom: 1px solid ${t.colorBorder} !important;
        }

        
      }

      .table:after {
          background-color: ${t.colorBorder} !important;
        }
    `}));function Ki({accountSso:t,selectedDropdownValue:n}){Mt();const{t:p}=Ze(),{styles:o,cx:r}=Xi(),{usedTheme:i}=Gt(),d=a.useMemo(()=>i[0]===0?"light":"dark",[i]),s=[{title:"ID",attribute:"id",width:"50px",sort:"asc"},{title:"Signum",attribute:"eid",width:"80px",sort:"none"},{title:"Name",attribute:"user_name",width:"150px",sort:"none"},{title:"Email",attribute:"email",width:"180px",sort:"none"},{title:"Group",attribute:"solu_group",width:"120px",sort:"none"},{title:"Login Time",attribute:"login_time",width:"160px",sort:"none"},{title:"Basic Order",attribute:"basic_order",width:"120px",sort:"none"},{title:"SSO Order",attribute:"sso_order",width:"120px",sort:"none"}],[x,g]=a.useState(t),[w,k]=a.useState(!1),[_,y]=a.useState(x),[j,E]=a.useState({key:null,direction:"asc"}),M=f=>{const D=j.key===f&&j.direction==="asc"?"desc":"asc";E({key:f,direction:D})},v=()=>{let f=[...x];return j.key&&f.sort((D,I)=>{let h=D[j.key],$=I[j.key];return h==null&&(h=""),$==null&&($=""),h=h.toString().toLowerCase(),$=$.toString().toLowerCase(),h<$?j.direction==="asc"?-1:1:h>$?j.direction==="asc"?1:-1:0}),f};a.useEffect(()=>{y(v())},[x,j]);const[C,u]=a.useState(1),m=8,T=a.useMemo(()=>{x.reduce((f,D)=>D.selected?f+1:f,[x])});return e.jsx("div",{className:"row",children:e.jsx("div",{className:"row g-1",children:e.jsx("div",{className:"column sm-12",children:e.jsxs("div",{className:r(o.statisticContainerFeedbackList,d),children:[e.jsx("div",{className:"statistic-name",children:p("genAi.accountSso")}),e.jsxs("div",{className:"feedback-list",children:[e.jsxs("div",{className:"table-top",children:[e.jsx("div",{className:"table-top-left",children:e.jsxs("div",{className:"table-info",children:[e.jsxs("span",{children:[(C-1)*m+1," - ",Math.min(C*m,x.length)," of"]}),e.jsxs("span",{children:[" ",x.length," items"]}),e.jsx("span",{children:T>0&&` | ${T} selected`})]})}),e.jsx("div",{className:"table-top-right",children:e.jsx("div",{className:"table-buttons",children:e.jsx(R.Button,{icon:w?"filter":"filter-off",onClick:()=>k(!w),children:"Filter"})})})]}),e.jsx(R.Table,{id:"sso-table",className:o.mdTable,columns:s.map(f=>({...f,title:e.jsxs("span",{style:{cursor:"pointer",userSelect:"none"},onClick:()=>M(f.attribute),children:[f.title,j.key===f.attribute&&e.jsx("span",{style:{marginLeft:"4px"},children:j.direction==="asc"?"↑":"↓"})]})})),multiSelect:!1,rowActions:!0,onSelect:f=>{const D=(C-1)*m,I=C*m,h=f.map($=>$+(C-1)*m);g(x.map(($,z)=>z>=D&&z<I?{...$,selected:h.includes(z),key:$.id||`row-${z}`}:{...$,key:$.id||`row-${z}`}))},filters:e.jsxs(R.Row,{children:[e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"id",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({id:D})=>D.toLowerCase().includes(f.target.value.toLowerCase())))})},7),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"eid",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({eid:D})=>D.toLowerCase().includes(f.target.value.toLowerCase())))})},0),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"user_name",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({user_name:D})=>D.toString().includes(f.target.value)))})},2),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"email",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({email:D})=>D.toLowerCase().includes(f.target.value.toLowerCase())))})},1),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"solu_group",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({solu_group:D})=>D.toString().includes(f.target.value)))})},3),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"login_time",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({login_time:D})=>D.toString().includes(f.target.value)))})},4),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"basic_order",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({basic_order:D})=>D.toString().includes(f.target.value)))})},6),e.jsx(R.Cell,{children:e.jsx(R.Input,{id:"sso_order",placeholder:"Filter",fullwidth:!0,onChange:f=>y(x.filter(({sso_order:D})=>D.toString().includes(f.target.value)))})},8)]}),showFilters:w,children:_.slice((C-1)*m,C*m).map((f,D)=>e.jsx(R.Row,{selected:f.selected,disabled:f.disabled,actions:[e.jsx(R.Dropdown,{more:!0},"actions")],children:s.map(({attribute:I},h)=>e.jsx(R.Cell,{children:f[I]},h))},D))}),e.jsx(R.Pagination,{numPages:Math.ceil(_.length/m),selectedPage:C,onPaginationChangePage:u})]})]})})})})}const Ji=new Ln,{useToken:Qi}=Dt,Zi={info:"blue",warning:"orange",error:"red"},{TextArea:es}=it;function ts(){var $;const{t}=Ze(),{styles:n,cx:p}=_a(),{usedTheme:o}=Gt(),r=a.useMemo(()=>o[0]===0?"light":"dark",[o]),[i,d]=a.useState([]),[s,x]=a.useState(1),[g,w]=a.useState(!1),[k,_]=a.useState(null),[y,j]=a.useState(!1),[E]=fn.useForm(),{token:M}=Qi(),v=8,C=[{title:"ID",attribute:"id",width:"36px"},{title:"Title",attribute:"title",width:"160px"},{title:"Type",attribute:"type",width:"56px"},{title:"Status",attribute:"is_active",width:"64px"},{title:"Create Time",attribute:"create_time",width:"148px"},{title:"Expire Time",attribute:"expire_time",width:"148px"}],u=z=>z?new Date(z).toLocaleString():"—",m=z=>z===1?"Active":"Expired",T=async()=>{const z=await pr();z!=null&&z.data&&d(z.data)};a.useEffect(()=>{T()},[]);const f=async()=>{try{const z=await E.validateFields();j(!0);const b=await hr(z);(b==null?void 0:b.code)===200?(Ve.success("Success","Notification created"),E.resetFields(),w(!1),T()):Ve.error("Error","Create notification failed")}catch{}finally{j(!1)}},D=async z=>{const b=await mr(z);(b==null?void 0:b.code)===200?(Ve.success("Success","Notification deleted"),T()):Ve.error("Error","Delete notification failed")},I=async z=>{const b=await ur(z);(b==null?void 0:b.code)===200?(Ve.success("Success","Notification removed"),T()):Ve.error("Error","Remove notification failed")},h=i.slice((s-1)*v,s*v);return e.jsxs("div",{className:"row",children:[e.jsx("div",{className:"row g-1",children:e.jsx("div",{className:"column sm-12",children:e.jsxs("div",{className:p(n.statisticContainerFeedbackList,r),children:[e.jsx("div",{className:"statistic-name",children:"Notification Management"}),e.jsxs("div",{className:"feedback-list",children:[e.jsxs("div",{className:"table-top",children:[e.jsx("div",{className:"table-top-left",children:e.jsx("div",{className:"table-info",children:e.jsxs("span",{children:[i.length," items"]})})}),e.jsx("div",{className:"table-top-right",children:e.jsx("div",{className:"table-buttons",children:e.jsx(R.Button,{icon:"plus",primary:!0,onClick:()=>w(!0),children:"New Notification"})})})]}),e.jsx(R.Table,{id:"notification-table",className:n.mdTable,columns:C,multiSelect:!1,rowActions:!0,children:h.map((z,b)=>e.jsx(R.Row,{actions:[e.jsxs(R.Dropdown,{more:!0,children:[e.jsx(R.MenuItem,{value:0,onClick:()=>_(z),children:"Preview"},0),e.jsx(R.MenuItem,{value:1,onClick:()=>D(z.id),children:"Expire"},1),e.jsx(R.MenuItem,{value:2,onClick:()=>I(z.id),children:"Delete"},2)]},"actions")],children:C.map(({attribute:O},J)=>e.jsx(R.Cell,{children:O==="expire_time"||O==="create_time"?u(z[O]):O==="is_active"?m(z[O]):O==="content"?e.jsx("span",{style:{whiteSpace:"pre-wrap",wordBreak:"break-word"},children:z[O]}):z[O]},J))},z.id))}),e.jsx(R.Pagination,{numPages:Math.ceil(i.length/v),selectedPage:s,onPaginationChangePage:x})]})]})})}),e.jsx(tt,{title:"New Notification",open:g,onOk:f,onCancel:()=>{w(!1),E.resetFields()},confirmLoading:y,okText:"Send",cancelText:"Cancel",width:800,children:e.jsxs(fn,{form:E,layout:"vertical",style:{marginTop:16},children:[e.jsx(fn.Item,{name:"title",label:"Title",rules:[{required:!0,message:"Please enter title"}],children:e.jsx(it,{placeholder:"Notification title"})}),e.jsx(fn.Item,{name:"content",label:"Content",children:e.jsx(es,{rows:4,placeholder:"Notification content (optional)"})}),e.jsx(fn.Item,{name:"type",label:"Type",initialValue:"info",children:e.jsxs(Ie,{children:[e.jsx(Ie.Option,{value:"info",children:"Info"}),e.jsx(Ie.Option,{value:"warning",children:"Warning"}),e.jsx(Ie.Option,{value:"error",children:"Error"})]})}),e.jsx(fn.Item,{name:"expire_seconds",label:"Auto Disable After",children:e.jsxs(Ie,{placeholder:"Never (always active)",allowClear:!0,children:[e.jsx(Ie.Option,{value:30,children:"30 Seconds"}),e.jsx(Ie.Option,{value:60,children:"1 Minute"}),e.jsx(Ie.Option,{value:300,children:"5 Minutes"}),e.jsx(Ie.Option,{value:1800,children:"30 Minutes"}),e.jsx(Ie.Option,{value:3600,children:"1 Hour"}),e.jsx(Ie.Option,{value:21600,children:"6 Hours"}),e.jsx(Ie.Option,{value:43200,children:"12 Hours"}),e.jsx(Ie.Option,{value:86400,children:"1 Day"}),e.jsx(Ie.Option,{value:259200,children:"3 Days"}),e.jsx(Ie.Option,{value:604800,children:"7 Days"}),e.jsx(Ie.Option,{value:2592e3,children:"30 Days"})]})})]})}),e.jsx(tt,{open:!!k,onCancel:()=>_(null),footer:null,width:800,title:k&&e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:8},children:[e.jsx(at,{color:Zi[k.type]||"blue",style:{margin:0},children:($=k.type)==null?void 0:$.toUpperCase()}),k.title]}),children:k&&e.jsxs(e.Fragment,{children:[e.jsx("div",{style:{fontSize:13,lineHeight:1.7,wordBreak:"break-word"},dangerouslySetInnerHTML:{__html:Ji.render(k.content||"")}}),e.jsx("div",{style:{fontSize:11,color:M.colorTextSecondary,marginTop:12,opacity:.7},children:k.create_time?new Date(k.create_time).toLocaleString():""})]})})]})}var ns=[],as=[],os=[];const rs=ot(({token:t,css:n})=>({statisticContainer:n`
        margin: 1px auto;
        width: 75vw;
        overflow: auto;
        scrollbar-width: none;
        -ms-overflow-style: none;
        background-color: ${t.colorBgLayout} !important;
        color: ${t.colorText} !important;
        border-radius: ${t.borderRadius}px;
        gap: 1%;
        animation: slideInFromRight 0.35s ease-out forwards;
        
        @keyframes slideInFromRight {
            from {
                opacity: 0;
                transform: translateX(30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .statistic-firstDiv {
            display: flex;
            justify-content: space-between;
            align-items: center;
            user-select: none;
            border-bottom: 1px solid ${t.colorBorder};
            color: ${t.pageHeaderTitleColor};
        }

        .tabs {
          .titles {
            .tab-title {
              transition: transform 0.2s ease;
              outline: none !important;

              &:hover {
                font-weight: 600;
                background: ${t.primaryGradient};
                background-size: 200% auto !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                animation: gradient-shift 7s linear infinite !important;
              }
              
              &[selected] {
                font-weight: 600 !important;
                background: ${t.primaryGradient};
                background-size: 200% auto !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                animation: gradient-shift 7s linear infinite !important;
              }
            }
          }
        }

        .statistic-header {
            height: 80px;
            position: sticky;
            align-items: center;
            justify-content: center;
            user-select: none;
            display: flex;
            font-size: 20px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${t.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            //margin-bottom: 24px;
            
            &::before {
                content: '';
                font-size: 28px;
                margin-right: 0px;
            }
        }

    `,loading:n`
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        color: ${t.colorTextQuaternary} !important;
    `}));function is(){const{t}=Ze(),[n,p]=a.useState(!1),{styles:o,cx:r}=rs(),[i,d]=a.useState("tab1"),[s,x]=a.useState(3),[g,w]=a.useState({accountApproval:ns}),[k,_]=a.useState({accountAll:as}),[y,j]=a.useState({accountSso:os}),E=async()=>{try{const f=await Rr({selectedDropdownValue:s});return f.code===200?f.data:(Ve.error("Feedback","Get account that waiting for approval failed"),null)}catch(f){return console.error("request failed",f),Ve.error("Error","Network error!"),null}},M=async()=>{try{const f=await Dr({selectedDropdownValue:s});return f.code===200?f.data:(Ve.error("Feedback","Get all account failed"),null)}catch(f){return console.error("request failed",f),Ve.error("Error","Network error!"),null}},v=async()=>{try{const f=await Mr({selectedDropdownValue:s});return f.code===200?f.data:(Ve.error("Feedback","Get SSO account failed"),null)}catch(f){return console.error("request failed",f),Ve.error("Error","Network error!"),null}},C=async f=>{let D;p(!0);try{f==="tab1"?(D=await E(),D&&w(D)):f==="tab2"?(D=await M(),D&&_(D)):f==="tab3"&&(D=await v(),D&&j(D))}catch(I){console.error(`get ${f} failed:`,I)}finally{p(!1)}};a.useEffect(()=>{C(i)},[s,i]);const u=[{value:0,label:"1 Month"},{value:1,label:"3 Month"},{value:2,label:"6 Month"},{value:3,label:"12 Month"},{value:4,label:"Infinite Month"}],m=f=>{const D=u.find(I=>I.value===f);return D?D.label:""},T=a.useMemo(()=>m(s),[s]);return e.jsxs("div",{className:o.statisticContainer,children:[e.jsxs("div",{className:"statistic-firstDiv",children:[e.jsx("div",{className:"statistic-header",children:t("genAi.accountMg")}),e.jsx("div",{className:"statistic-dropdown",children:e.jsx(R.Dropdown,{label:T,primary:!0,onChange:f=>x(f.target.value),children:u.map(f=>e.jsx(R.MenuItem,{value:f.value,onClick:()=>x(f.value),children:f.label},f.value))})})]}),e.jsxs(R.Tabs,{children:[e.jsx(R.Tab,{title:t("genAi.accountApproval"),selected:i==="tab1",onClick:()=>{d("tab1")},style:{userSelect:"none"},children:n?e.jsx(R.Loading,{className:r(o.loading,"loadingId")}):e.jsx(Gi,{...g,selectedDropdownValue:s})}),e.jsx(R.Tab,{title:t("genAi.accountAll"),selected:i==="tab2",onClick:()=>{d("tab2")},style:{userSelect:"none"},children:n?e.jsx(R.Loading,{className:r(o.loading,"loadingId")}):e.jsx(Yi,{...k,selectedDropdownValue:s})}),e.jsx(R.Tab,{title:t("genAi.accountSso"),selected:i==="tab3",onClick:()=>{d("tab3")},style:{userSelect:"none"},children:n?e.jsx(R.Loading,{className:r(o.loading,"loadingId")}):e.jsx(Ki,{...y,selectedDropdownValue:s})}),e.jsx(R.Tab,{title:t("genAi.accountNotification"),selected:i==="tab4",onClick:()=>{d("tab4")},style:{userSelect:"none"},children:e.jsx(ts,{})})]})]})}const ss=ot(({token:t,css:n})=>({tabBar:n`
        display: flex;
        align-items: center;
        background: ${t.terminalTabBarBg};
        border-bottom: 1px solid ${t.colorBorder};
            color: ${t.pageHeaderTitleColor};
        flex-shrink: 0;
        overflow-x: auto;
        scrollbar-width: none;
        width: 100%;
    `,tabItem:n`
        display: flex;
        align-items: center;
        gap: 6px;
        padding: 6px 12px;
        cursor: pointer;
        flex-shrink: 0;
        font-size: 13px;
        border-bottom: 2px solid transparent;
        color: ${t.terminalTabTextColor} !important;
        &.active {
            border-bottom: 2px solid rgb(157, 96, 249);
            color: rgb(157, 96, 249);
        }
    `,headerActions:n`
        display: flex;
        align-items: center;
        gap: 8px;
        .ant-input-affix-wrapper { display: flex; align-items: center; }
        .ant-input-affix-wrapper input { line-height: 1; }
    `,toolContainer:n`
        margin: 0 auto;
        width: 75vw;
        overflow: scroll;
        scrollbar-width: none;
        animation: slideInFromRight 0.35s ease-out forwards;

        @keyframes slideInFromRight {
            from { opacity: 0; transform: translateX(30px); }
            to { opacity: 1; transform: translateX(0); }
        }

        .tool-header {
            height: 80px;
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            justify-content: space-between;
            font-size: 18px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${t.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin-bottom: 24px;
            border-bottom: 1px solid ${t.colorBorder};
            color: ${t.pageHeaderTitleColor};
        }

        .tool-flex {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            max-width: 980px;
            margin: 0 auto;

            .ant-card {
                position: relative;
                min-height: 180px;
                border-radius: 12px;
                border: 1px solid rgba(128, 128, 128, 0.12);
                background: ${t.colorBgLayout};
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

                .ant-card-body {
                    padding: 16px 24px 52px;
                }

                .card-type-label {
                    position: absolute;
                    top: 16px;
                    right: 16px;
                    padding: 4px 10px;
                    background: transparent;
                    border: 1px solid rgba(102, 126, 234, 0.3);
                    border-radius: 12px;
                    z-index: 3;
                    font-size: 11px;
                    color: ${t.pageHeaderTitleColor};
                    font-weight: 500;
                    text-transform: uppercase;
                    user-select: none;
                    pointer-events: none;
                    letter-spacing: 0.5px;
                }
            }
        }
    `,avatar:n`
        background: linear-gradient(135deg, #f46b45 0%, #eea849 50%, #f46b45 100%);
        font-weight: 300;
        display: flex;
        align-items: center;
        justify-content: center;
        position: relative;
        overflow: hidden;
        font-size: 20px;
        color: white;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
        user-select: none;
        pointer-events: none;
    `})),oa=ot(({token:t,css:n})=>({chartSvg:n`
    display: block;
    margin-top: 8px;
  `,legend:n`
    display: flex;
    gap: 12px;
    margin-top: -8px;
    justify-content: center;
  `,legendItem:n`
    font-size: 11px;
    color: #888;
    display: flex;
    align-items: center;
    gap: 4px;
  `,legendDot:n`
    display: inline-block;
    width: 12px;
    height: 8px;
    border-radius: 2px;
  `,irRow:n`
    display: flex;
    justify-content: space-between;
    padding: 2px 0;
  `,irLabel:n`
    font-size: 11px;
  `,irValue:n`
    font-size: 11px;
  `,bandSelectRow:n`
    margin-bottom: 16px;
    display: flex;
    gap: 8px;
  `,bandSelectFlex:n`
    flex: 1;
  `,rasterFlex:n`
    flex: 0 0 120px;
  `,fieldLabel:n`
    font-size: 12px;
  `,fieldSelect:n`
    width: 100%;
    margin-top: 4px;
  `,panelRow:n`
    display: flex;
    gap: 20px;
    align-items: flex-start;
  `,bandInfoCol:n`
    flex: 0 0 200px;
    min-width: 0;
  `,bandInfoBox:n`
    background: rgba(102, 126, 234, 0.07);
    border-radius: 8px;
    padding: 10px 12px;
  `,bandTagRow:n`
    display: flex;
    gap: 4px;
    margin-bottom: 6px;
    flex-wrap: wrap;
  `,bandTag:n`
    font-size: 11px;
  `,bwText:n`
    margin-top: 6px;
    font-size: 10px;
    color: #888;
  `,scsText:n`
    font-size: 10px;
    color: #888;
    margin-top: 2px;
  `,inputCol:n`
    flex: 1;
    min-width: 0;
  `,convertRow:n`
    display: flex;
    gap: 16px;
  `,convertItem:n`
    flex: 1;
  `,compactInput:n`
    width: 100%;
    margin-top: 4px;
  `,resultBox:n`
    background: rgba(102, 126, 234, 0.08);
    border-radius: 8px;
    padding: 10px 12px;
  `,resultWarning:n`
    margin-top: 6px;
    color: #ff4d4f;
    font-size: 11px;
  `,resultNote:n`
    margin-top: 4px;
    color: #06b6d4;
    font-size: 11px;
  `,resultFootnote:n`
    margin-top: 4px;
    font-size: 10px;
    color: #aaa;
  `,chartWrapper:n`
    margin-top: 16px;
  `})),{Text:Zt}=cn,Qa=new Set(["n41","n48","n77","n78","n79","n90","n104"]);function To({bandInfo:t,markerFreq:n,markerUlFreq:p,duplexMode:o}){const{styles:r}=oa();if(!t)return null;const i=t.dl_freq_range,d=t.ul_freq_range,s=[];if((i==null?void 0:i[0])!=null&&s.push({label:"DL",lo:i[0],hi:i[1],color:"#976cf4"}),(d==null?void 0:d[0])!=null&&s.push({label:"UL",lo:d[0],hi:d[1],color:"#d82177"}),!s.length)return null;const x=500,g=36,w=14,k=20,_=s.length*(w+k)+4,y=s.flatMap(C=>[C.lo,C.hi]);n!=null&&y.push(n),p!=null&&o!=="TDD"&&y.push(p);const j=Math.min(...y),M=Math.max(...y)-j||1,v=C=>g+(C-j)/M*(x-g*2);return e.jsx("svg",{width:"100%",viewBox:`0 0 ${x} ${_}`,preserveAspectRatio:"none",className:r.chartSvg,children:s.map((C,u)=>{const m=v(C.lo),T=v(C.hi),f=12+u*(w+k),D=o==="TDD"||C.label==="DL"?n:p,I=D!=null?v(D):null,h=D!=null&&D>=C.lo&&D<=C.hi;return e.jsxs("g",{children:[e.jsx("rect",{x:g,y:f,width:x-g*2,height:w,rx:3,fill:"rgba(128,128,128,0.1)"}),e.jsx("rect",{x:m,y:f,width:Math.max(T-m,2),height:w,rx:3,fill:C.color}),e.jsx("text",{x:m-4,y:f+w/2+4,style:{fontSize:8},fill:"#a5a889",textAnchor:"end",children:C.lo}),e.jsx("text",{x:T+4,y:f+w/2+4,style:{fontSize:8},fill:"#a5a889",textAnchor:"start",children:C.hi}),I!=null&&e.jsxs(e.Fragment,{children:[e.jsx("line",{x1:I,y1:f-2,x2:I,y2:f+w+2,stroke:h?"#23969A":"#e65d6a",strokeWidth:1,strokeDasharray:h?"0":"3,2"}),e.jsx("text",{x:I,y:f-4,style:{fontSize:8},fill:h?"#23969A":"#e65d6a",textAnchor:"middle",children:D})]})]},C.label)})})}const et=({label:t,value:n})=>{const{styles:p}=oa();return e.jsxs("div",{className:p.irRow,children:[e.jsx(Zt,{type:"secondary",className:p.irLabel,children:t}),e.jsx(Zt,{className:p.irValue,children:n??"—"})]})};function ls({bands:t}){var D,I,h,$,z,b,O,J,Z,ie,se,N;const{styles:n}=oa(),[p,o]=a.useState(null),[r,i]=a.useState(null),[d,s]=a.useState(!1),[x,g]=a.useState(null),[w,k]=a.useState(""),[_,y]=a.useState(""),[j,E]=a.useState(null),[M,v]=a.useState(!1),C=async B=>{var Q;o(B),i(null),s(!0),E(null);const P=Qa.has(B);g(P?null:15);try{const oe=await Rt.get(`/solu/tools/nr/band/${B}`);if(i(oe==null?void 0:oe.data),P&&((Q=oe==null?void 0:oe.data)!=null&&Q.supported_bw)){const Le=Number(Object.keys(oe.data.supported_bw).find(ue=>oe.data.supported_bw[ue].length>0));Le&&g(Le)}}finally{s(!1)}},u=async B=>{v(!0);try{const P=await Rt.post("/solu/tools/nr/arfcn/convert",{...B,band:p,scs_khz:x});console.log("NR Convert Response:",P),(P==null?void 0:P.success)===!1?ve.error(P.message):E(P==null?void 0:P.data)}catch{ve.error("Request failed")}finally{v(!1)}},m=j?j.freq_mhz??j.freq_actual_mhz??null:null,T=((D=r==null?void 0:r.dl_arfcn_range)==null?void 0:D[0])!=null?`e.g. ${Math.round((r.dl_arfcn_range[0]+r.dl_arfcn_range[1])/2)}`:((I=r==null?void 0:r.ul_arfcn_range)==null?void 0:I[0])!=null?`e.g. ${Math.round((r.ul_arfcn_range[0]+r.ul_arfcn_range[1])/2)}`:"e.g. 422000",f=((h=r==null?void 0:r.dl_freq_range)==null?void 0:h[0])!=null?`e.g. ${((r.dl_freq_range[0]+r.dl_freq_range[1])/2).toFixed(1)}`:(($=r==null?void 0:r.ul_freq_range)==null?void 0:$[0])!=null?`e.g. ${((r.ul_freq_range[0]+r.ul_freq_range[1])/2).toFixed(1)}`:"e.g. 2110.0";return e.jsxs(e.Fragment,{children:[e.jsxs("div",{className:n.bandSelectRow,children:[e.jsxs("div",{className:n.bandSelectFlex,children:[e.jsxs(Zt,{type:"secondary",className:n.fieldLabel,children:["Select Band ",e.jsx("span",{style:{color:"#ff4d4f"},children:"*"})]}),e.jsx(Ie,{showSearch:!0,placeholder:"e.g. n3, n41, n78",className:n.fieldSelect,options:t,value:p,onChange:C,listHeight:400,filterOption:(B,P)=>P.value.includes(B.toLowerCase())})]}),p&&Qa.has(p)&&e.jsxs("div",{className:n.rasterFlex,children:[e.jsx(Zt,{type:"secondary",className:n.fieldLabel,children:"ΔF Raster"}),e.jsx(Ie,{allowClear:!0,placeholder:"kHz",className:n.fieldSelect,value:x,onChange:B=>{g(B),E(null)},onClear:()=>g(null),options:r!=null&&r.delta_f_raster_by_scs?Object.entries(r.delta_f_raster_by_scs).sort(([B],[P])=>Number(B)-Number(P)).map(([B,P])=>({label:`${P} kHz`,value:Number(B)})):[]})]})]}),e.jsxs("div",{className:n.panelRow,children:[(d||r)&&e.jsxs("div",{className:n.bandInfoCol,children:[d&&e.jsx(gn,{size:"small"}),r&&e.jsxs("div",{className:n.bandInfoBox,children:[e.jsxs("div",{className:n.bandTagRow,children:[e.jsx(at,{color:"blue",className:n.bandTag,children:r.duplex_mode}),e.jsx(at,{color:"purple",className:n.bandTag,children:r.band})]}),((z=r.dl_freq_range)==null?void 0:z[0])!=null&&e.jsx(et,{label:r.duplex_mode==="TDD"?"Freq":"DL Freq",value:`${r.dl_freq_range[0]}–${r.dl_freq_range[1]} MHz`}),r.duplex_mode!=="TDD"&&((b=r.ul_freq_range)==null?void 0:b[0])!=null&&e.jsx(et,{label:"UL Freq",value:`${r.ul_freq_range[0]}–${r.ul_freq_range[1]} MHz`}),((O=r.dl_arfcn_range)==null?void 0:O[0])!=null&&e.jsx(et,{label:r.duplex_mode==="TDD"?"ARFCN":"DL ARFCN",value:`${r.dl_arfcn_range[0]}–${r.dl_arfcn_range[1]}`}),r.duplex_mode!=="TDD"&&((J=r.ul_arfcn_range)==null?void 0:J[0])!=null&&e.jsx(et,{label:"UL ARFCN",value:`${r.ul_arfcn_range[0]}–${r.ul_arfcn_range[1]}`}),e.jsx(et,{label:"Step",value:x&&((Z=r.nref_step_by_scs)==null?void 0:Z[x])!=null?r.nref_step_by_scs[x]:r.nref_step}),e.jsx(et,{label:"F Raster",value:x&&((ie=r.delta_f_raster_by_scs)==null?void 0:ie[x])!=null?`${r.delta_f_raster_by_scs[x]} kHz`:r.delta_f_raster!=null?`${r.delta_f_raster} kHz`:"—"}),r.duplex_spacing_mhz!=null&&r.duplex_spacing_mhz!==0&&e.jsx(et,{label:"Duplex Spacing",value:`${r.duplex_spacing_mhz} MHz`}),r.supported_bw&&e.jsx("div",{style:{marginTop:6},children:Object.entries(r.supported_bw).map(([B,P])=>P.length>0&&e.jsxs("div",{className:n.scsText,children:["SCS ",B,"kHz: ",P.join(", ")," MHz"]},B))})]})]}),e.jsx("div",{className:n.inputCol,children:e.jsxs(Ot,{direction:"vertical",style:{width:"100%"},size:12,children:[e.jsxs("div",{className:n.convertRow,children:[e.jsxs("div",{className:n.convertItem,children:[e.jsx(Zt,{type:"secondary",className:n.fieldLabel,children:"ARFCN → Frequency (MHz)"}),e.jsxs(Ot.Compact,{className:n.compactInput,children:[e.jsx(it,{placeholder:T,value:w,onChange:B=>{k(B.target.value),E(null)},onPressEnter:()=>{if(!p)return ve.warning("Please select a band first");const B=parseInt(w||T.replace("e.g. ",""));isNaN(B)||u({arfcn:B})}}),e.jsx(Be,{type:"primary",icon:e.jsx(An,{}),loading:M,onClick:()=>{if(!p)return ve.warning("Please select a band first");const B=parseInt(w||T.replace("e.g. ",""));if(isNaN(B))return ve.warning("Invalid ARFCN");u({arfcn:B})},children:"Convert"})]})]}),e.jsxs("div",{className:n.convertItem,children:[e.jsx(Zt,{type:"secondary",className:n.fieldLabel,children:"Frequency (MHz) → ARFCN"}),e.jsxs(Ot.Compact,{className:n.compactInput,children:[e.jsx(it,{placeholder:f,value:_,onChange:B=>{y(B.target.value),E(null)},onPressEnter:()=>{if(!p)return ve.warning("Please select a band first");const B=parseFloat(_||f.replace("e.g. ",""));isNaN(B)||u({freq_mhz:B})}}),e.jsx(Be,{type:"primary",icon:e.jsx(An,{}),loading:M,onClick:()=>{if(!p)return ve.warning("Please select a band first");const B=parseFloat(_||f.replace("e.g. ",""));if(isNaN(B))return ve.warning("Invalid frequency");u({freq_mhz:B})},children:"Convert"})]})]})]}),j&&e.jsxs("div",{className:n.resultBox,children:[j.arfcn!==void 0&&e.jsx(et,{label:j.duplex_mode==="TDD"?"DL/UL ARFCN":"DL ARFCN",value:j.arfcn}),j.freq_mhz!==void 0&&e.jsx(et,{label:j.duplex_mode==="TDD"?"DL/UL Frequency":"DL Frequency",value:`${j.freq_mhz} MHz`}),j.freq_actual_mhz!==void 0&&j.freq_actual_mhz!==j.freq_mhz&&e.jsx(et,{label:"Snapped to",value:`${j.freq_actual_mhz} MHz`}),j.ul_arfcn!==void 0&&j.duplex_mode!=="TDD"&&e.jsx(et,{label:"UL ARFCN",value:j.ul_arfcn}),j.ul_freq_mhz!==void 0&&j.duplex_mode!=="TDD"&&e.jsx(et,{label:"UL Frequency",value:`${j.ul_freq_mhz} MHz`}),j.warning&&e.jsxs("div",{className:n.resultWarning,children:["⚠️ ",j.warning]}),j.note&&e.jsxs("div",{className:n.resultNote,children:["ℹ️ ",j.note]})]})]})})]}),r&&e.jsxs("div",{className:n.chartWrapper,children:[e.jsx(To,{bandInfo:r,markerFreq:m,markerUlFreq:(j==null?void 0:j.ul_freq_mhz)??null,duplexMode:r==null?void 0:r.duplex_mode}),e.jsxs("div",{className:n.legend,children:[((se=r.dl_freq_range)==null?void 0:se[0])!=null&&e.jsxs("span",{className:n.legendItem,children:[e.jsx("span",{className:n.legendDot,style:{background:"#976cf4"}}),"DL"]}),((N=r.ul_freq_range)==null?void 0:N[0])!=null&&e.jsxs("span",{className:n.legendItem,children:[e.jsx("span",{className:n.legendDot,style:{background:"#d82177"}}),"UL"]})]})]})]})}function cs({bands:t}){var T,f,D,I,h,$,z,b,O;const{styles:n}=oa(),[p,o]=a.useState(null),[r,i]=a.useState(null),[d,s]=a.useState(!1),[x,g]=a.useState(""),[w,k]=a.useState(""),[_,y]=a.useState(null),[j,E]=a.useState(!1),M=async J=>{o(J),i(null),s(!0),y(null);try{const Z=await Rt.get(`/solu/tools/lte/band/${J}`);i(Z==null?void 0:Z.data)}finally{s(!1)}},v=async J=>{E(!0);try{const Z=await Rt.post("/solu/tools/lte/earfcn/convert",{...J,band:p});(Z==null?void 0:Z.success)===!1?ve.error(Z.message):y(Z==null?void 0:Z.data)}catch{ve.error("Request failed")}finally{E(!1)}},C=(_==null?void 0:_.dl_freq_mhz)??null,u=((T=r==null?void 0:r.dl_earfcn_range)==null?void 0:T[0])!=null?`e.g. ${Math.round((r.dl_earfcn_range[0]+r.dl_earfcn_range[1])/2)}`:"e.g. 1575",m=((f=r==null?void 0:r.dl_freq_range)==null?void 0:f[0])!=null?`e.g. ${((r.dl_freq_range[0]+r.dl_freq_range[1])/2).toFixed(1)}`:"e.g. 1842.5";return e.jsxs(e.Fragment,{children:[e.jsx("div",{className:n.bandSelectRow,children:e.jsxs("div",{className:n.bandSelectFlex,children:[e.jsxs(Zt,{type:"secondary",className:n.fieldLabel,children:["Select Band ",e.jsx("span",{style:{color:"#ff4d4f"},children:"*"})]}),e.jsx(Ie,{showSearch:!0,placeholder:"e.g. B1, B3, B41",className:n.fieldSelect,options:t,value:p,onChange:M,listHeight:400,filterOption:(J,Z)=>Z.value.toLowerCase().includes(J.toLowerCase())})]})}),e.jsxs("div",{className:n.panelRow,children:[(d||r)&&e.jsxs("div",{className:n.bandInfoCol,children:[d&&e.jsx(gn,{size:"small"}),r&&e.jsxs("div",{className:n.bandInfoBox,children:[e.jsxs("div",{className:n.bandTagRow,children:[e.jsx(at,{color:"blue",className:n.bandTag,children:r.duplex_mode}),e.jsx(at,{color:"green",className:n.bandTag,children:r.band})]}),((D=r.dl_freq_range)==null?void 0:D[0])!=null&&e.jsx(et,{label:r.duplex_mode==="TDD"?"Freq":"DL Freq",value:`${r.dl_freq_range[0]}–${r.dl_freq_range[1]} MHz`}),r.duplex_mode!=="TDD"&&((I=r.ul_freq_range)==null?void 0:I[0])!=null&&e.jsx(et,{label:"UL Freq",value:`${r.ul_freq_range[0]}–${r.ul_freq_range[1]} MHz`}),((h=r.dl_earfcn_range)==null?void 0:h[0])!=null&&e.jsx(et,{label:r.duplex_mode==="TDD"?"EARFCN":"DL EARFCN",value:`${r.dl_earfcn_range[0]}–${r.dl_earfcn_range[1]}`}),r.duplex_mode!=="TDD"&&(($=r.ul_earfcn_range)==null?void 0:$[0])!=null&&e.jsx(et,{label:"UL EARFCN",value:`${r.ul_earfcn_range[0]}–${r.ul_earfcn_range[1]}`}),r.duplex_spacing_mhz!=null&&r.duplex_spacing_mhz!==0&&e.jsx(et,{label:"Duplex Spacing",value:`${r.duplex_spacing_mhz} MHz`}),((z=r.supported_bw)==null?void 0:z.length)>0&&e.jsxs("div",{className:n.bwText,children:["BW: ",r.supported_bw.join(", ")," MHz"]})]})]}),e.jsx("div",{className:n.inputCol,children:e.jsxs(Ot,{direction:"vertical",style:{width:"100%"},size:12,children:[e.jsxs("div",{className:n.convertRow,children:[e.jsxs("div",{className:n.convertItem,children:[e.jsx(Zt,{type:"secondary",className:n.fieldLabel,children:"EARFCN → Frequency (MHz)"}),e.jsxs(Ot.Compact,{className:n.compactInput,children:[e.jsx(it,{placeholder:u,value:x,onChange:J=>{g(J.target.value),y(null)},onPressEnter:()=>{if(!p)return ve.warning("Please select a band first");const J=parseInt(x||u.replace("e.g. ",""));isNaN(J)||v({earfcn:J})}}),e.jsx(Be,{type:"primary",icon:e.jsx(An,{}),loading:j,onClick:()=>{if(!p)return ve.warning("Please select a band first");const J=parseInt(x||u.replace("e.g. ",""));if(isNaN(J))return ve.warning("Invalid EARFCN");v({earfcn:J})},children:"Convert"})]})]}),e.jsxs("div",{className:n.convertItem,children:[e.jsx(Zt,{type:"secondary",className:n.fieldLabel,children:"Frequency (MHz) → EARFCN"}),e.jsxs(Ot.Compact,{className:n.compactInput,children:[e.jsx(it,{placeholder:m,value:w,onChange:J=>{k(J.target.value),y(null)},onPressEnter:()=>{if(!p)return ve.warning("Please select a band first");const J=parseFloat(w||m.replace("e.g. ",""));isNaN(J)||v({freq_mhz:J})}}),e.jsx(Be,{type:"primary",icon:e.jsx(An,{}),loading:j,onClick:()=>{if(!p)return ve.warning("Please select a band first");const J=parseFloat(w||m.replace("e.g. ",""));if(isNaN(J))return ve.warning("Invalid frequency");v({freq_mhz:J})},children:"Convert"})]})]})]}),_&&e.jsxs("div",{className:n.resultBox,children:[_.band&&e.jsx(et,{label:"Band",value:_.band}),_.dl_earfcn!==void 0&&e.jsx(et,{label:"DL EARFCN",value:_.dl_earfcn}),_.dl_freq_mhz!==void 0&&e.jsx(et,{label:"DL Frequency",value:`${_.dl_freq_mhz} MHz`}),_.freq_actual_mhz!==void 0&&e.jsx(et,{label:"Snapped to",value:`${_.freq_actual_mhz} MHz`}),_.ul_earfcn!==void 0&&e.jsx(et,{label:"UL EARFCN",value:_.ul_earfcn}),_.ul_freq_mhz!==void 0&&e.jsx(et,{label:"UL Frequency",value:`${_.ul_freq_mhz} MHz`}),_.warning&&e.jsxs("div",{className:n.resultWarning,children:["⚠️ ",_.warning]}),_.note&&e.jsxs("div",{className:n.resultNote,children:["ℹ️ ",_.note]})]})]})})]}),r&&e.jsxs("div",{className:n.chartWrapper,children:[e.jsx(To,{bandInfo:{...r,dl_freq_range:r.dl_freq_range_chart??r.dl_freq_range,ul_freq_range:r.ul_freq_range_chart??r.ul_freq_range},markerFreq:C,markerUlFreq:(_==null?void 0:_.ul_freq_mhz)??null,duplexMode:r==null?void 0:r.duplex_mode}),e.jsxs("div",{className:n.legend,children:[((b=r.dl_freq_range)==null?void 0:b[0])!=null&&e.jsxs("span",{className:n.legendItem,children:[e.jsx("span",{className:n.legendDot,style:{background:"#976cf4"}}),"DL"]}),((O=r.ul_freq_range)==null?void 0:O[0])!=null&&e.jsxs("span",{className:n.legendItem,children:[e.jsx("span",{className:n.legendDot,style:{background:"#d82177"}}),"UL"]})]})]})]})}function ds({open:t,onClose:n,inline:p}){const[o,r]=a.useState([]),[i,d]=a.useState([]);a.useEffect(()=>{!p&&!t||(Rt.get("/solu/tools/nr/bands").then(x=>r(((x==null?void 0:x.data)||[]).map(g=>({label:g,value:g})))),Rt.get("/solu/tools/lte/bands").then(x=>d(((x==null?void 0:x.data)||[]).map(g=>({label:g,value:g})))))},[t,p]);const s=e.jsx(Jo,{defaultActiveKey:"nr",items:[{key:"nr",label:"NR (FR1)",children:e.jsx(ls,{bands:o})},{key:"lte",label:"LTE",children:e.jsx(cs,{bands:i})}]});return p?s:e.jsx(tt,{title:"ARFCN ↔ Frequency Converter",open:t,onCancel:n,footer:null,width:860,styles:{body:{maxHeight:"75vh",overflowY:"auto",padding:"8px 24px 16px"}},children:s})}const ra=ot(({token:t,css:n})=>({chartWrapper:n`
    margin-top: 16px;
    margin-bottom: 8px;
    position: relative;
  `,chartSvg:n`
    display: block;
    outline: none;
    border: none;
  `,chartLegend:n`
    display: flex;
    gap: 16px;
    margin-top: 8px;
    justify-content: center;
    flex-wrap: wrap;
  `,legendItem:n`
    font-size: 11px;
    color: ${t.colorTextSecondary};
    display: flex;
    align-items: center;
    gap: 4px;
  `,legendDot:n`
    display: inline-block;
    width: 12px;
    height: 8px;
    border-radius: 2px;
    opacity: 0.7;
  `,tooltipBox:n`
    background: ${t.colorBgElevated};
    border: 1px solid ${t.colorBorder};
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 12px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    line-height: 1.6;
  `,tooltipTitle:n`
    font-weight: 700;
    margin-bottom: 2px;
  `,tooltipText:n`
    color: ${t.colorTextSecondary};
  `,tooltipLabel:n`
    font-weight: 700;
  `,contentWrapper:n`
    padding: 8px 24px 16px;
  `,topRow:n`
    margin-bottom: 12px;
    display: flex;
    gap: 16px;
    align-items: flex-start;
  `,ordersSection:n`
    flex: 1;
  `,sectionLabel:n`
    font-size: 12px;
  `,ordersSelect:n`
    width: 100%;
    margin-top: 4px;
  `,attemptsInput:n`
    margin-top: 4px;
  `,cellsSection:n`
    margin-bottom: 8px;
  `,cellsInner:n`
    margin-top: 8px;
  `,addCellBtn:n`
    margin-top: 4px;
  `,runRow:n`
    margin-top: 16px;
    display: flex;
    justify-content: flex-end;
  `,spinWrapper:n`
    text-align: center;
    margin-top: 24px;
  `,resultWrapper:n`
    margin-top: 8px;
  `,resultBlock:n`
    margin-bottom: 16px;
  `,resultHeader:n`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 4px;
  `,attemptsText:n`
    font-size: 12px;
  `,noResultText:n`
    padding: 12px 0;
    color: #999;
    font-size: 12px;
  `,noResultLink:n`
    font-size: 12px;
  `,resultTable:n`
    margin-top: 16px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,cellRow:n`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    .ant-select .ant-select-selector {
      cursor: pointer !important;
    }
    .ant-select .ant-select-selector input {
      cursor: pointer !important;
    }
    .ant-select .ant-select-arrow {
      cursor: pointer !important;
    }
  `,cellLabel:n`
    font-size: 12px;
    min-width: 48px;
  `})),{Text:yn}=cn,ps=[1,3,7,25,66];function Za({cells:t}){const{token:n}=Dt.useToken(),{styles:p}=ra(),[o,r]=a.useState(null),[i,d]=a.useState(null),s=a.useRef(null),x=a.useRef(null);if(!t||t.length===0)return null;const g={};t.forEach($=>{const z=Number(String($.band).toLowerCase().replace(/^[nb]/,""));g[z]||(g[z]={bandNum:z,cells:[],dl_min:1/0,dl_max:-1/0,ul_min:1/0,ul_max:-1/0});const b=g[z];b.cells.push($),$.dl_freq_low_mhz!=null&&(b.dl_min=Math.min(b.dl_min,$.dl_freq_low_mhz),b.dl_max=Math.max(b.dl_max,$.dl_freq_high_mhz)),$.ul_freq_low_mhz!=null&&(b.ul_min=Math.min(b.ul_min,$.ul_freq_low_mhz),b.ul_max=Math.max(b.ul_max,$.ul_freq_high_mhz))});const w=700,k=100,_=16,y=14,j=16,E=14,M=8,v=[];let C=4;Object.values(g).forEach($=>{const z=[];$.dl_min!==1/0&&z.push({type:"dl",cells:$.cells});const b=$.ul_min!==1/0&&Math.abs($.ul_min-$.dl_min)<=1;if($.ul_min!==1/0&&!b&&z.push({type:"ul",cells:$.cells}),!z.length)return;const O=_+z.length*y+(z.length-1)*j+6;v.push({bandLabel:`Band ${$.bandNum}`,bandKey:$.bandNum,rows:z,y:C,groupH:O,isTdd:b}),C+=O+E});const u=C,m=[];if(v.forEach(({rows:$})=>{$.forEach(z=>{z.cells.forEach(b=>{const O=z.type==="dl"?b.dl_freq_low_mhz:b.ul_freq_low_mhz,J=z.type==="dl"?b.dl_freq_high_mhz:b.ul_freq_high_mhz;O!=null&&(m.push(O),m.push(J))})})}),!m.length)return null;const T=Math.min(...m),D=Math.max(...m)-T||1,I=$=>k+($-T)/D*(w-k*2),h=["#976cf4","#23969a","#e65d6a","#b98327","#5b85d0","#d82177"];return e.jsxs("div",{ref:s,className:p.chartWrapper,children:[e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:12,marginBottom:2,flexWrap:"wrap"},children:[e.jsx(at,{style:{marginBottom:0,marginTop:0,color:"#23969A",background:"#23969A20",borderColor:"#23969A60"},children:"Frequency Spectrum Allocation"}),t.map(($,z)=>e.jsxs("span",{className:p.legendItem,children:[e.jsx("span",{className:p.legendDot,style:{background:h[z%h.length]}}),$.name]},z))]}),e.jsx("svg",{width:"100%",viewBox:`0 0 ${w} ${u}`,preserveAspectRatio:"xMidYMid meet",className:p.chartSvg,onMouseLeave:()=>d(null),children:v.map(($,z)=>{const{bandLabel:b,bandKey:O,rows:J,y:Z,groupH:ie,isTdd:se}=$,N=o===O;return e.jsxs("g",{children:[e.jsx("rect",{x:4,y:Z+M,width:w-8,height:ie-M,fill:"transparent",onMouseEnter:()=>{x.current=setTimeout(()=>r(O),5e3)},onMouseLeave:()=>{clearTimeout(x.current),r(null)},style:{cursor:"default"}}),e.jsx("path",{d:`M ${10+b.length*6+8} ${Z+M} H ${w-8} a4,4 0 0 1 4,4 V ${Z+ie-4} a4,4 0 0 1 -4,4 H 8 a4,4 0 0 1 -4,-4 V ${Z+M+4} a4,4 0 0 1 4,-4 H 10`,fill:"none",stroke:n.colorBorder,strokeWidth:1,strokeDasharray:"4,4",style:{pointerEvents:"none"}}),e.jsx("text",{x:14,y:Z+M+4,style:{fontSize:9,fontWeight:700,fontStyle:"italic",fontFamily:"Forte Forward",pointerEvents:"none"},fill:n.colorTextTertiary,textAnchor:"start",children:b}),J.map((B,P)=>{const Q=Z+_+P*(y+j),oe=B.cells.map(ee=>B.type==="dl"?ee.dl_freq_low_mhz:ee.ul_freq_low_mhz).filter(ee=>ee!=null),Le=B.cells.map(ee=>B.type==="dl"?ee.dl_freq_high_mhz:ee.ul_freq_high_mhz).filter(ee=>ee!=null),ue=oe.length?Math.min(...oe):null,ce=Le.length?Math.max(...Le):null,G=Q+y/2+3;return e.jsxs("g",{style:{pointerEvents:"none"},children:[B.cells.map((ee,le)=>{const de=t.findIndex(L=>L.name===ee.name),we=h[de%h.length],me=B.type==="dl"?ee.dl_freq_low_mhz:ee.ul_freq_low_mhz,be=B.type==="dl"?ee.dl_freq_high_mhz:ee.ul_freq_high_mhz;if(me==null||be==null)return null;const ae=Math.round(I(me)),je=Math.round(I(be));return e.jsx("rect",{x:ae,y:Q,width:Math.max(je-ae,2),height:y,fill:we,opacity:.85,stroke:"none",rx:2,style:{cursor:"pointer",pointerEvents:"all"},onMouseMove:L=>{const K=s.current;if(!K)return;const Y=K.getBoundingClientRect();d({cell:ee,rowType:B.type,isTdd:se,x:L.clientX-Y.left,y:L.clientY-Y.top,containerW:Y.width})},onMouseLeave:()=>d(null)},le)}),ue!=null&&e.jsx("text",{x:Math.round(I(ue))-3,y:G,style:{fontSize:8},fill:n.colorTextSecondary,textAnchor:"end",children:ue.toFixed(1)}),ce!=null&&e.jsx("text",{x:Math.round(I(ce))+3,y:G,style:{fontSize:8},fill:n.colorTextSecondary,textAnchor:"start",children:ce.toFixed(1)})]},P)}),J.map((B,P)=>{const Q=Z+_+P*(y+j);return e.jsx("text",{x:12,y:Q+y/2+4,style:{fontSize:9,fontWeight:700,pointerEvents:"none",opacity:N?1:0,transition:"opacity 0.15s"},textAnchor:"start",children:B.type==="dl"&&se?e.jsxs(e.Fragment,{children:[e.jsx("tspan",{fill:"#23969a",children:"DL"}),e.jsx("tspan",{fill:"#888",children:"/"}),e.jsx("tspan",{fill:"#e75fa0",children:"UL"})]}):e.jsx("tspan",{fill:B.type==="dl"?"#23969a":"#e75fa0",children:B.type.toUpperCase()})},`label-${P}`)})]},z)})}),i&&(()=>{const{cell:$,rowType:z,isTdd:b,x:O,y:J,containerW:Z}=i,ie=z==="dl",se=ie?$.dl_freq_low_mhz:$.ul_freq_low_mhz,N=ie?$.dl_freq_high_mhz:$.ul_freq_high_mhz,B=ie?$.dl_freq_mhz:$.ul_freq_mhz,P=ie?$.dl_arfcn??$.dl_earfcn:$.ul_arfcn??$.ul_earfcn,Q=200,oe=Z&&O+12+Q>Z;return e.jsxs("div",{className:p.tooltipBox,style:{position:"absolute",left:oe?O-Q-8:O+12,top:J-10,transform:"translateY(-100%)",pointerEvents:"none",zIndex:100,width:Q},children:[e.jsxs("div",{className:p.tooltipTitle,children:[$.name," · ",e.jsx("span",{style:{color:$.rat==="lte"?"#52c41a":"#5b85d0",fontWeight:700},children:($.rat||"nr").toUpperCase()})," · ",ie&&b?e.jsxs(e.Fragment,{children:[e.jsx("span",{style:{color:"#23969a"},children:"DL"}),e.jsx("span",{style:{color:"#888"},children:"/"}),e.jsx("span",{style:{color:"#e75fa0"},children:"UL"})]}):e.jsx("span",{style:{color:ie?"#23969a":"#e75fa0"},children:z.toUpperCase()})]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"BW:"})," ",$.bw_mhz," MHz"]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"ARFCN:"})," ",P??"—"]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"Freq:"})," ",B," MHz"]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"Range:"})," ",se==null?void 0:se.toFixed(2),"–",N==null?void 0:N.toFixed(2)," MHz"]})]})})()]})}function ms({cell:t,idx:n,onChange:p,onRemove:o,loading:r,nrBandBw:i,lteBandBw:d,nrRaster:s}){var u;const{styles:x}=ra(),g=t.rat||"nr",w=t.scs??15,k=g==="lte"?Object.keys(d).map(Number):Object.keys(i).map(Number),_=ps.filter(m=>k.includes(m)),y=k.filter(m=>!_.includes(m)),j=[{label:"Common",options:_.map(m=>({label:String(m),value:m}))},{label:"All",options:y.map(m=>({label:String(m),value:m}))}],E=g==="lte"?t.band?d[t.band]||[]:[]:t.band?((u=i[t.band])==null?void 0:u[w])||[]:[],M=g==="nr"&&t.band?s[t.band]??s[String(t.band)]??[]:[],v=M.length>1,C=t.raster??M[0]??null;return e.jsxs("div",{className:x.cellRow,children:[e.jsxs(yn,{type:"secondary",className:x.cellLabel,children:["Cell ",n+1]}),e.jsx(Ce,{title:"Radio Access Technology",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:g,style:{width:72,cursor:"pointer"},options:[{label:"NR",value:"nr"},{label:"LTE",value:"lte"}],onChange:m=>p({...t,rat:m,band:null,bw:null,scs:null,raster:null})})}),e.jsx(Ce,{title:"Frequency Band",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",showSearch:!0,placeholder:"Band",value:t.band??null,style:{width:90,cursor:"pointer"},options:j,onChange:m=>p({...t,band:m,bw:null,raster:null}),filterOption:(m,T)=>String(T.value).includes(m)})}),g==="nr"?e.jsx(Ce,{title:"Subcarrier Spacing",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:w,style:{width:110,cursor:"pointer"},options:[15,30,60].map(m=>({label:`SCS ${m} kHz`,value:m})),onChange:m=>p({...t,scs:m,bw:null})})}):e.jsx(Ce,{title:"Subcarrier Spacing (fixed for LTE)",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:15,style:{width:110,cursor:"pointer"},disabled:!0,options:[{label:"SCS 15 kHz",value:15}]})}),v?e.jsx(Ce,{title:"ΔFRaster: frequency raster step for ARFCN alignment",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:C,style:{width:110,cursor:"pointer"},options:M.map(m=>({label:`ΔF ${m} kHz`,value:m})),onChange:m=>p({...t,raster:m})})}):e.jsx("div",{style:{width:110}}),e.jsx(Ce,{title:"Channel Bandwidth",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",placeholder:"BW (MHz)",value:t.bw??null,style:{width:100,cursor:"pointer"},disabled:!t.band,options:E.map(m=>({label:`${m} MHz`,value:m})),onChange:m=>p({...t,bw:m})})}),e.jsx(Ce,{title:"Remove",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Be,{size:"small",type:"text",danger:!0,icon:e.jsx(Ut,{}),onClick:o,disabled:r})})]})}function eo({cells:t,bandFreq:n}){const{styles:p}=ra(),o=i=>{var w,k;const d=Number(String(i.band).toLowerCase().replace(/^[nb]/,"")),s=i.rat==="lte"?(w=n==null?void 0:n.lte)==null?void 0:w[d]:(k=n==null?void 0:n.nr)==null?void 0:k[d];if(!s)return null;const x=s.dl?`${s.dl[0]}–${s.dl[1]}`:null,g=s.ul?`${s.ul[0]}–${s.ul[1]}`:null;return[x,g].filter(Boolean).join(" / ")},r=[{title:"Cell",dataIndex:"name",width:60},{title:"Band",dataIndex:"band",width:70,render:(i,d)=>{var s;return e.jsxs(at,{color:d.rat==="lte"?"green":"blue",children:[(s=d.rat)==null?void 0:s.toUpperCase()," ",i]})}},{title:"Band Range (MHz)",width:180,render:(i,d)=>o(d)??"—"},{title:"BW (MHz)",dataIndex:"bw_mhz",width:70,render:i=>i},{title:"DL ARFCN",width:90,render:(i,d)=>d.dl_arfcn??d.dl_earfcn??"—"},{title:"DL Freq (MHz)",dataIndex:"dl_freq_mhz",width:100,render:i=>i},{title:"DL Range (MHz)",width:160,render:(i,d)=>`${d.dl_freq_low_mhz} – ${d.dl_freq_high_mhz}`},{title:"UL ARFCN",width:90,render:(i,d)=>d.ul_arfcn??d.ul_earfcn??"—"},{title:"UL Freq (MHz)",dataIndex:"ul_freq_mhz",width:100,render:i=>i??"—"},{title:"UL Range (MHz)",width:160,render:(i,d)=>d.ul_freq_low_mhz!=null?`${d.ul_freq_low_mhz} – ${d.ul_freq_high_mhz}`:"—"}];return e.jsx(Na,{size:"small",dataSource:(t||[]).map((i,d)=>({...i,key:d})),columns:r,pagination:!1,scroll:{x:!0},className:p.resultTable})}function to({cells:t,setCells:n,orders:p,setOrders:o,maxAttempts:r,setMaxAttempts:i,loading:d,result:s,run:x,nrBandBw:g,lteBandBw:w,nrRaster:k,bandFreq:_}){const{styles:y}=ra(),j=()=>n(v=>[...v,{rat:"nr",band:null,bw:null}]),E=v=>n(C=>C.filter((u,m)=>m!==v)),M=(v,C)=>n(u=>u.map((m,T)=>T===v?C:m));return e.jsxs("div",{className:y.contentWrapper,children:[e.jsxs("div",{className:y.topRow,children:[e.jsxs("div",{className:y.ordersSection,children:[e.jsx(yn,{type:"secondary",className:y.sectionLabel,children:"PIM Orders"}),e.jsx(Ie,{mode:"multiple",size:"small",value:p,className:y.ordersSelect,options:[2,3,5,7].map(v=>({label:`Order ${v}`,value:v,disabled:v===2||v===7||v===3||v===5})),onChange:v=>o([3,5,...v.filter(C=>C!==2&&C!==7&&C!==3&&C!==5)]),tagRender:({label:v,value:C,onClose:u})=>e.jsx(at,{closable:C!==3&&C!==5,onClose:u,style:{marginRight:4},children:v})})]}),e.jsxs("div",{children:[e.jsx(yn,{type:"secondary",className:y.sectionLabel,children:"Max Attempts"}),e.jsx("div",{className:y.attemptsInput,children:e.jsx(go,{size:"small",className:"pim-max-attempts",min:1e3,max:5e4,step:r<1e4?1e3:1e4,value:r,onChange:v=>i(v||1e3),style:{width:110}})})]})]}),e.jsxs("div",{className:y.cellsSection,children:[e.jsx(yn,{type:"secondary",className:y.sectionLabel,children:"Cells"}),e.jsx("div",{className:y.cellsInner,children:t.map((v,C)=>e.jsx(ms,{cell:v,idx:C,onChange:u=>M(C,u),onRemove:()=>E(C),loading:d,nrBandBw:g,lteBandBw:w,nrRaster:k},C))}),e.jsx(Be,{size:"small",icon:e.jsx(hn,{}),onClick:j,disabled:d||t.length>=6,className:y.addCellBtn,children:"Add Cell"})]}),e.jsx("div",{className:y.runRow,children:e.jsx(Be,{type:"primary",icon:e.jsx(Qo,{}),loading:d,onClick:x,children:"Find PIM-Free Combination"})}),d&&e.jsx("div",{className:y.spinWrapper,children:e.jsx(gn,{})}),s&&(()=>{var u,m;const v=s.error?null:s,C=s.error?s.fallback:null;return e.jsxs("div",{className:y.resultWrapper,children:[e.jsxs("div",{className:y.resultBlock,children:[e.jsx("div",{className:y.resultHeader,children:v?e.jsxs(e.Fragment,{children:[e.jsx(at,{color:"success",children:"PIM Free (no 3rd & 5th order PIM interference)"}),e.jsxs(yn,{type:"secondary",className:y.attemptsText,children:["Attempts: ",(u=v.attempts)==null?void 0:u.toLocaleString()]})]}):e.jsx(at,{color:"error",children:"Not PIM-Free: 3rd & 5th order PIM interference detected"})}),v?e.jsxs(e.Fragment,{children:[e.jsx(eo,{cells:v.cells,bandFreq:_}),e.jsx(Za,{cells:v.cells})]}):e.jsxs("div",{className:y.noResultText,children:["No PIM-free combination found after ",r.toLocaleString()," attempts."," Try increasing ",e.jsx(cn.Link,{onClick:()=>{const T=document.querySelector(".pim-max-attempts");T==null||T.focus(),T==null||T.select()},className:y.noResultLink,children:"Max Attempts"})," and retry."]})]}),s.error&&e.jsxs("div",{children:[e.jsx("div",{className:y.resultHeader,children:C?e.jsxs(e.Fragment,{children:[e.jsx(at,{color:"warning",children:"PIM Free (no 3rd order PIM, but 5th order exists)"}),e.jsxs(yn,{type:"secondary",className:y.attemptsText,children:["Attempts: ",(m=C.attempts)==null?void 0:m.toLocaleString()]})]}):e.jsx(at,{color:"error",children:"Not PIM-Free: 3rd order PIM interference detected"})}),C?e.jsxs(e.Fragment,{children:[e.jsx(eo,{cells:C.cells,bandFreq:_}),e.jsx(Za,{cells:C.cells})]}):e.jsxs("div",{className:y.noResultText,children:["No PIM-free combination found after ",r.toLocaleString()," attempts."," Try increasing ",e.jsx(cn.Link,{onClick:()=>{const T=document.querySelector(".pim-max-attempts");T==null||T.focus(),T==null||T.select()},className:y.noResultLink,children:"Max Attempts"})," and retry."]})]})]})})()]})}function us({open:t,onClose:n,inline:p}){const[o,r]=a.useState([{rat:"nr",band:null,bw:null}]),[i,d]=a.useState([3,5]),[s,x]=a.useState(1e4),[g,w]=a.useState(!1),[k,_]=a.useState(null),[y,j]=a.useState({}),[E,M]=a.useState({}),[v,C]=a.useState({}),[u,m]=a.useState({nr:{},lte:{}});a.useEffect(()=>{Rt.get("/solu/tools/nr/band-bw").then(D=>{D!=null&&D.data&&(j(D.data.nr||{}),M(D.data.lte||{}),C(D.data.nr_raster||{}),m({nr:D.data.nr_freq||{},lte:D.data.lte_freq||{}}))})},[]);const f={cells:o,setCells:r,orders:i,setOrders:d,maxAttempts:s,setMaxAttempts:x,loading:g,result:k,run:async()=>{if(o.find(I=>!I.band||!I.bw))return ve.warning("Please fill in band and bandwidth for all cells");w(!0),_(null);try{const I={cells:o.map((z,b)=>({name:`cell${b+1}`,band:z.band,rat:z.rat||"nr",bw:z.bw,...z.scs?{scs:z.scs}:{},...z.raster?{raster:z.raster}:{}})),orders:i,max_attempts:s},h=await Rt.post("/solu/tools/pim/cell-combination",I),$=h==null?void 0:h.data;!$||$.error?_({error:($==null?void 0:$.error)||"No PIM-free combination found",fallback:$==null?void 0:$.fallback}):_($)}catch(I){_({error:(I==null?void 0:I.message)||"Request failed"})}finally{w(!1)}},nrBandBw:y,lteBandBw:E,nrRaster:v,bandFreq:u};return p?e.jsx(to,{...f}):e.jsx(tt,{title:"PIM Free Finder",open:t,onCancel:n,footer:null,width:1100,styles:{body:{maxHeight:"80vh",overflowY:"auto",padding:"12px 24px 16px"}},children:e.jsx(to,{...f})})}const ia=ot(({token:t,css:n})=>({contentWrapper:n`
    padding: 8px 24px 16px;
  `,sectionLabel:n`
    font-size: 12px;
  `,cellsSection:n`
    margin-bottom: 8px;
  `,cellsInner:n`
    margin-top: 8px;
  `,cellRow:n`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    .ant-select:not(.ant-select-disabled) .ant-select-selector {
      cursor: pointer;
    }
    .ant-select:not(.ant-select-disabled) .ant-select-selector input {
      cursor: pointer;
    }
  `,cellLabel:n`
    font-size: 12px;
    min-width: 48px;
  `,addCellBtn:n`
    margin-top: 4px;
  `,runRow:n`
    margin-top: 16px;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 16px;
  `,adjacentCell:n`
    display: flex;
    align-items: center;
    gap: 4px;
    min-width: 52px;
  `,spinWrapper:n`
    text-align: center;
    margin-top: 24px;
  `,resultWrapper:n`
    margin-top: 16px;
  `,resultHeader:n`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
  `,resultTable:n`
    margin-top: 4px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,chartWrapper:n`
    margin-top: 16px;
    margin-bottom: 8px;
    position: relative;
  `,chartSvg:n`
    display: block;
    outline: none;
    border: none;
  `,chartLegend:n`
    display: flex;
    gap: 16px;
    margin-top: 8px;
    justify-content: center;
    flex-wrap: wrap;
  `,legendItem:n`
    font-size: 11px;
    color: ${t.colorTextSecondary};
    display: flex;
    align-items: center;
    gap: 4px;
  `,legendDot:n`
    display: inline-block;
    width: 12px;
    height: 8px;
    border-radius: 2px;
    opacity: 0.7;
  `,tooltipBox:n`
    background: ${t.colorBgElevated};
    border: 1px solid ${t.colorBorder};
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 12px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    line-height: 1.6;
  `,tooltipTitle:n`
    font-weight: 700;
    margin-bottom: 2px;
  `,tooltipText:n`
    color: ${t.colorTextSecondary};
  `,tooltipLabel:n`
    font-weight: 700;
  `})),{Text:Zn}=cn,hs=[1,3,7,25,66],xs=new Set([41,48,77,78,79,90,104]),wa=t=>xs.has(t)?30:15,Vn=["#976cf4","#23969a","#e65d6a","#b98327","#5b85d0","#d82177"];function gs({cells:t,bandFreq:n}){const{token:p}=Dt.useToken(),{styles:o}=ia(),[r,i]=a.useState(null),[d,s]=a.useState(null),x=a.useRef(null),g=a.useRef(null);if(!(t!=null&&t.length))return null;const w=b=>{if(b==null)return null;const O=String(b).toLowerCase().replace(/^n/,"");return isNaN(O)?b:Number(O)},k={};t.forEach(b=>{const O=w(b.band);k[O]||(k[O]={bandNum:O,cells:[]}),k[O].cells.push(b)});const _=700,y=100,j=16,E=14,M=16,v=14,C=8,u=[];let m=4;Object.values(k).forEach(b=>{const O=b.cells.some(B=>B.dl_freq_low_mhz!=null),J=b.cells.some(B=>B.ul_freq_low_mhz!=null&&B.ul_freq_low_mhz===B.dl_freq_low_mhz),Z=b.cells.some(B=>B.ul_freq_low_mhz!=null&&B.ul_freq_low_mhz!==B.dl_freq_low_mhz),ie=[];if(O&&ie.push("dl"),Z&&ie.push("ul"),!ie.length)return;const se=j+ie.length*E+(ie.length-1)*M+6,N=`Band ${b.bandNum}`;u.push({bandKey:b.bandNum,bandLabel:N,cells:b.cells,rows:ie,y:m,groupH:se,isTdd:J}),m+=se+v});const T=[];if(t.forEach(b=>{b.dl_freq_low_mhz!=null&&T.push(b.dl_freq_low_mhz,b.dl_freq_high_mhz),b.ul_freq_low_mhz!=null&&T.push(b.ul_freq_low_mhz,b.ul_freq_high_mhz)}),!T.length)return null;const f=Math.min(...T),I=Math.max(...T)-f||1,h=b=>y+(b-f)/I*(_-y*2),$=(b,O)=>{var B;const J=(B=n==null?void 0:n[O])==null?void 0:B[b],Z=[];if(J!=null&&J.dl&&Z.push(J.dl[0],J.dl[1]),J!=null&&J.ul&&Z.push(J.ul[0],J.ul[1]),!Z.length)return null;const ie=Math.min(...Z),N=Math.max(...Z)-ie||1;return P=>y+(P-ie)/N*(_-y*2)},z=m;return e.jsxs("div",{ref:x,className:o.chartWrapper,style:{position:"relative"},children:[e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:12,marginBottom:2,flexWrap:"wrap"},children:[e.jsx(at,{style:{marginBottom:0,marginTop:0,color:"#23969A",background:"#23969A20",borderColor:"#23969A60"},children:"Frequency Spectrum Allocation"}),t.map((b,O)=>e.jsxs("span",{className:o.legendItem,children:[e.jsx("span",{className:o.legendDot,style:{background:Vn[O%Vn.length]}}),"Cell ",b.cell_index]},O))]}),e.jsx("svg",{width:"100%",viewBox:`0 0 ${_} ${z}`,preserveAspectRatio:"xMidYMid meet",className:o.chartSvg,onMouseLeave:()=>s(null),children:u.map((b,O)=>{const{bandKey:J,bandLabel:Z,cells:ie,rows:se,y:N,groupH:B,isTdd:P}=b,Q=r===J;return e.jsxs("g",{children:[e.jsx("rect",{x:0,y:N+C,width:_,height:B-C,fill:"transparent",onMouseEnter:()=>{g.current=setTimeout(()=>i(J),5e3)},onMouseLeave:()=>{clearTimeout(g.current),i(null)},style:{cursor:"default"}}),e.jsx("path",{d:`M ${4+Z.length*5.5} ${N+C} H ${_} V ${N+B} H 0 V ${N+C} H 4`,fill:"none",stroke:p.colorBorder,strokeWidth:1,strokeDasharray:"4,4",style:{pointerEvents:"none"}}),e.jsx("text",{x:4,y:N+C+4,style:{fontSize:9,fontWeight:700,fontStyle:"italic",fontFamily:"Forte Forward",pointerEvents:"none"},fill:p.colorTextTertiary,children:Z}),se.map((oe,Le)=>{var Re,ye;const ue=N+j+Le*(E+M),ce=ue+E/2+3,G=ie.map($e=>oe==="dl"?$e.dl_freq_low_mhz:$e.ul_freq_low_mhz).filter($e=>$e!=null),ee=ie.map($e=>oe==="dl"?$e.dl_freq_high_mhz:$e.ul_freq_high_mhz).filter($e=>$e!=null),le=G.length?Math.min(...G):null,de=ee.length?Math.max(...ee):null,we=((Re=ie[0])==null?void 0:Re.rat)||"nr",me=(ye=n==null?void 0:n[we])==null?void 0:ye[J],be=me==null?void 0:me[oe],ae=be?be[0]:null,je=be?be[1]:null,L=$(J,we),K=L&&ae!=null?Math.round(L(ae)):null,Y=L&&je!=null?Math.round(L(je)):null,fe=L||h,De=ae!=null&&je!=null?(je-ae).toFixed(1):null;return e.jsxs("g",{style:{pointerEvents:"none"},children:[K!=null&&Y!=null&&e.jsxs(e.Fragment,{children:[e.jsx("rect",{x:K,y:ue,width:Math.max(Y-K,2),height:E,fill:"none",stroke:"#878787",strokeWidth:.5,rx:2}),e.jsxs("text",{x:Y+3,y:ce-E/2-1,style:{fontSize:7.5},fill:p.colorTextQuaternary,textAnchor:"start",children:[De," MHz"]})]}),ie.map(($e,Ae)=>{const Oe=t.findIndex(He=>He.cell_index===$e.cell_index),Ue=Vn[Oe%Vn.length],Xe=oe==="dl"?$e.dl_freq_low_mhz:$e.ul_freq_low_mhz,Qe=oe==="dl"?$e.dl_freq_high_mhz:$e.ul_freq_high_mhz;if(Xe==null||Qe==null)return null;const nt=Math.round(fe(Xe)),dt=Math.round(fe(Qe));return e.jsx("rect",{x:nt,y:ue,width:Math.max(dt-nt,2),height:E,fill:Ue,opacity:.85,rx:2,style:{cursor:"pointer",pointerEvents:"all"},onMouseMove:He=>{const Ke=x.current;if(!Ke)return;const ft=Ke.getBoundingClientRect();s({cell:$e,rowType:oe,isTdd:P,x:He.clientX-ft.left,y:He.clientY-ft.top,containerW:ft.width})},onMouseLeave:()=>s(null)},Ae)}),le!=null&&e.jsx("text",{x:Math.round(fe(le))-3,y:ce,style:{fontSize:8},fill:p.colorTextSecondary,textAnchor:"end",children:le.toFixed(1)}),de!=null&&e.jsx("text",{x:Math.round(fe(de))+3,y:ce,style:{fontSize:8},fill:p.colorTextSecondary,textAnchor:"start",children:de.toFixed(1)})]},Le)}),se.map((oe,Le)=>{const ue=N+j+Le*(E+M);return e.jsx("text",{x:12,y:ue+E/2+4,style:{fontSize:9,fontWeight:700,pointerEvents:"none",opacity:Q?1:0,transition:"opacity 0.15s"},children:oe==="dl"&&P?e.jsxs(e.Fragment,{children:[e.jsx("tspan",{fill:"#23969a",children:"DL"}),e.jsx("tspan",{fill:"#888",children:"/"}),e.jsx("tspan",{fill:"#e75fa0",children:"UL"})]}):e.jsx("tspan",{fill:oe==="dl"?"#23969a":"#e75fa0",children:oe.toUpperCase()})},`lbl-${Le}`)})]},O)})}),d&&(()=>{const{cell:b,rowType:O,isTdd:J,x:Z,y:ie,containerW:se}=d,N=O==="dl",B=N?b.dl_freq_low_mhz:b.ul_freq_low_mhz,P=N?b.dl_freq_high_mhz:b.ul_freq_high_mhz,Q=N?b.dl_freq_mhz:b.ul_freq_mhz,oe=N?b.dl_arfcn??b.dl_earfcn:b.ul_arfcn??b.ul_earfcn;N&&J||O.toUpperCase();const Le=200,ue=se&&Z+12+Le>se;return e.jsxs("div",{className:o.tooltipBox,style:{position:"absolute",left:ue?Z-Le-8:Z+12,top:ie-10,transform:"translateY(-100%)",pointerEvents:"none",zIndex:100,width:Le},children:[e.jsxs("div",{className:o.tooltipTitle,children:["Cell ",b.cell_index," · ",e.jsx("span",{style:{color:b.rat==="lte"?"#52c41a":"#5b85d0",fontWeight:700},children:(b.rat||"nr").toUpperCase()})," · ",N&&J?e.jsxs(e.Fragment,{children:[e.jsx("span",{style:{color:"#23969a"},children:"DL"}),e.jsx("span",{style:{color:"#888"},children:"/"}),e.jsx("span",{style:{color:"#e75fa0"},children:"UL"})]}):e.jsx("span",{style:{color:N?"#23969a":"#e75fa0"},children:O.toUpperCase()})]}),e.jsxs("div",{className:o.tooltipText,children:[e.jsx("span",{className:o.tooltipLabel,children:"Band:"})," ",b.band]}),e.jsxs("div",{className:o.tooltipText,children:[e.jsx("span",{className:o.tooltipLabel,children:"ARFCN:"})," ",oe??"—"]}),e.jsxs("div",{className:o.tooltipText,children:[e.jsx("span",{className:o.tooltipLabel,children:"Freq:"})," ",Q," MHz"]}),e.jsxs("div",{className:o.tooltipText,children:[e.jsx("span",{className:o.tooltipLabel,children:"Range:"})," ",B==null?void 0:B.toFixed(2),"–",P==null?void 0:P.toFixed(2)," MHz"]})]})})()]})}function fs({cell:t,idx:n,onChange:p,onRemove:o,loading:r,nrBandBw:i,lteBandBw:d,nrRaster:s,showAdjacent:x}){var T;const{styles:g}=ia(),w=t.rat||"nr",k=t.scs??wa(t.band),_=w==="lte"?Object.keys(d).map(Number):Object.keys(i).map(Number),y=hs.filter(f=>_.includes(f)),j=_.filter(f=>!y.includes(f)),E=[{label:"Common",options:y.map(f=>({label:String(f),value:f}))},{label:"All",options:j.map(f=>({label:String(f),value:f}))}],M=w==="lte"?t.band?d[String(t.band)]||[]:[]:t.band?((T=i[String(t.band)])==null?void 0:T[k])??[]:[],v=Array.isArray(M)?M:[],C=w==="nr"&&t.band?s[t.band]??s[String(t.band)]??[]:[],u=C.length>1,m=t.raster??C[0]??null;return e.jsxs("div",{className:g.cellRow,children:[e.jsxs(Zn,{type:"secondary",className:g.cellLabel,children:["Cell ",n+1]}),e.jsx(Ce,{title:"Radio Access Technology",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsx(Ie,{size:"small",value:w,style:{width:72},options:[{label:"NR",value:"nr"},{label:"LTE",value:"lte"}],onChange:f=>p({...t,rat:f,band:null,bw:null,scs:null,raster:null})})}),e.jsx(Ce,{title:"Frequency Band",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsx(Ie,{size:"small",showSearch:!0,placeholder:"Band",value:t.band??null,style:{width:90},options:E,onChange:f=>p({...t,band:f,bw:null,scs:null,raster:null}),filterOption:(f,D)=>String(D.value).includes(f)})}),w==="nr"?e.jsx(Ce,{title:"Subcarrier Spacing",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsx(Ie,{size:"small",value:k,style:{width:110},options:[15,30,60].map(f=>({label:`SCS ${f} kHz`,value:f})),onChange:f=>p({...t,scs:f,bw:null})})}):e.jsx(Ce,{title:"Subcarrier Spacing (fixed for LTE)",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsx(Ie,{size:"small",value:15,style:{width:110},disabled:!0,options:[{label:"SCS 15 kHz",value:15}]})}),u?e.jsx(Ce,{title:"ΔFRaster: frequency raster step for ARFCN alignment",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsx(Ie,{size:"small",value:m,style:{width:110},options:C.map(f=>({label:`ΔF ${f} kHz`,value:f})),onChange:f=>p({...t,raster:f})})}):e.jsx("div",{style:{width:110}}),e.jsx(Ce,{title:"Channel Bandwidth",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsx(Ie,{size:"small",placeholder:"BW (MHz)",value:t.bw??null,style:{width:100},disabled:!t.band,options:v.map(f=>({label:`${f} MHz`,value:f})),onChange:f=>p({...t,bw:f})})}),x?e.jsx(Ce,{title:"Place this cell adjacent to the previous cell in the same band",mouseEnterDelay:3,mouseLeaveDelay:0,children:e.jsxs("div",{className:g.adjacentCell,children:[e.jsx(Zn,{type:"secondary",style:{fontSize:11},children:"Adj"}),e.jsx(co,{size:"small",checked:!!t.adjacent,onChange:f=>p({...t,adjacent:f})})]})}):e.jsx("div",{className:g.adjacentCell}),e.jsx(Ce,{title:"Remove",mouseEnterDelay:3,children:e.jsx(Be,{size:"small",type:"text",danger:!0,icon:e.jsx(Ut,{}),onClick:o,disabled:r})})]})}function bs({cells:t,bandFreq:n}){const{styles:p}=ia(),o=i=>{var w,k;const d=Number(String(i.band).toLowerCase().replace(/^n/,"")),s=i.rat==="lte"?(w=n==null?void 0:n.lte)==null?void 0:w[d]:(k=n==null?void 0:n.nr)==null?void 0:k[d];if(!s)return"—";const x=s.dl?`${s.dl[0]}–${s.dl[1]}`:null,g=s.ul?`${s.ul[0]}–${s.ul[1]}`:null;return[x,g].filter(Boolean).join(" / ")},r=[{title:"#",dataIndex:"cell_index",width:50},{title:"Band",dataIndex:"band",width:80,render:(i,d)=>{var x;const s=d.rat==="lte"?`B${String(i).replace(/^b/i,"")}`:String(i).toUpperCase();return e.jsxs(at,{color:d.rat==="lte"?"green":"blue",children:[((x=d.rat)==null?void 0:x.toUpperCase())||"NR"," ",s]})}},{title:"Band Range (MHz)",width:180,render:(i,d)=>e.jsx("span",{children:o(d)})},{title:"BW (MHz)",dataIndex:"bandwidth_mhz",width:70,render:i=>i??"—"},{title:"DL ARFCN",width:90,render:(i,d)=>d.dl_freq_mhz!=null?d.dl_arfcn??d.dl_earfcn??"—":"—"},{title:"DL Freq (MHz)",dataIndex:"dl_freq_mhz",width:100,render:i=>i??"—"},{title:"DL Range (MHz)",width:170,render:(i,d)=>d.dl_freq_low_mhz!=null?`${d.dl_freq_low_mhz} – ${d.dl_freq_high_mhz}`:"—"},{title:"UL ARFCN",width:90,render:(i,d)=>d.ul_freq_mhz!=null?d.ul_arfcn??d.ul_earfcn??"—":"—"},{title:"UL Freq (MHz)",dataIndex:"ul_freq_mhz",width:100,render:i=>i??"—"},{title:"UL Range (MHz)",width:170,render:(i,d)=>d.ul_freq_low_mhz!=null?`${d.ul_freq_low_mhz} – ${d.ul_freq_high_mhz}`:"—"}].filter(Boolean);return e.jsx(Na,{size:"small",dataSource:(t||[]).map((i,d)=>({...i,key:d})),columns:r,pagination:!1,scroll:{x:!0},className:p.resultTable})}function ys({nrBandBw:t,lteBandBw:n,nrRaster:p,bandFreq:o}){var u;const{styles:r}=ia(),[i,d]=a.useState([{rat:"nr",band:null,bw:null,adjacent:!1}]),[s,x]=a.useState(!1),[g,w]=a.useState(null),[k,_]=a.useState(null),y=()=>d(m=>[...m,{rat:"nr",band:null,bw:null,adjacent:!1}]),j=m=>d(T=>T.filter((f,D)=>D!==m)),E=(m,T)=>d(f=>f.map((D,I)=>I===m?T:D)),M=m=>m.band,v=i.map((m,T)=>!m.band||T===0?!1:i.slice(0,T).some(f=>f.band&&M(f)===M(m))),C=async()=>{var T,f,D,I,h,$;if(i.find(z=>!z.band||!z.bw))return ve.warning("Please fill in band and bandwidth for all cells");x(!0),w(null),_(null);try{const z=i.map(B=>B.bw),b=i.map(B=>B.rat==="lte"?String(B.band):`n${B.band}`),O=((T=i.find(B=>B.rat==="nr"))==null?void 0:T.scs)??wa((f=i.find(B=>B.rat==="nr"))==null?void 0:f.band),J=i.map(B=>B.rat==="nr"?B.raster??null:null),Z=i.map(B=>B.rat==="nr"?B.scs??wa(B.band):null),ie={band:b[0],bandwidths:z,bands:b,scs_khz:O,adjacent:!1,adjacent_flags:i.map((B,P)=>v[P]?!!B.adjacent:null),per_cell_raster:J,per_cell_scs:Z},se=await Rt.post("/solu/tools/nr/arfcn",ie),N=se==null?void 0:se.data;if(N)if(N.error)_(N.error);else{const B=(N.results||[]).map((P,Q)=>{var oe;return{...P,band:P.band??b[Q],rat:((oe=i[Q])==null?void 0:oe.rat)||"nr",bandwidth_mhz:P.bandwidth_mhz??z[Q]}});w({...N,results:B})}else{const B=(se==null?void 0:se.message)||((I=(D=se==null?void 0:se.response)==null?void 0:D.data)==null?void 0:I.message)||(se instanceof Error?se.message:null);_(B||"Request failed")}}catch(z){console.error("ArfcnSlotTool error:",z),_((($=(h=z==null?void 0:z.response)==null?void 0:h.data)==null?void 0:$.message)||(z==null?void 0:z.message)||"Request failed")}finally{x(!1)}};return e.jsxs("div",{className:r.contentWrapper,children:[e.jsxs("div",{className:r.cellsSection,children:[e.jsx(Zn,{type:"secondary",className:r.sectionLabel,children:"Cells"}),e.jsx("div",{className:r.cellsInner,children:i.map((m,T)=>e.jsx(fs,{cell:m,idx:T,onChange:f=>E(T,f),onRemove:()=>j(T),loading:s,nrBandBw:t,lteBandBw:n,nrRaster:p,bandFreq:o,showAdjacent:v[T]},T))}),e.jsx(Be,{size:"small",icon:e.jsx(hn,{}),onClick:y,disabled:s||i.length>=6,className:r.addCellBtn,children:"Add Cell"})]}),e.jsx("div",{className:r.runRow,children:e.jsx(Be,{type:"primary",icon:e.jsx(ta,{}),loading:s,onClick:C,children:"Calculate ARFCN"})}),s&&e.jsx("div",{className:r.spinWrapper,children:e.jsx(gn,{})}),k&&e.jsx("div",{style:{color:"#e65d6a",fontSize:13,marginTop:12},children:k}),g&&!k&&e.jsxs("div",{className:r.resultWrapper,children:[e.jsxs("div",{className:r.resultHeader,children:[e.jsx(at,{color:"success",children:"ARFCN Calculated"}),e.jsxs(Zn,{type:"secondary",style:{fontSize:12},children:[(u=g.results)==null?void 0:u.length," cell(s)"]})]}),e.jsx(bs,{cells:g.results,bandFreq:o}),e.jsx(gs,{cells:g.results,bandFreq:o})]})]})}function vs({inline:t}){const[n,p]=a.useState({}),[o,r]=a.useState({}),[i,d]=a.useState({}),[s,x]=a.useState({nr:{},lte:{}});return a.useEffect(()=>{Rt.get("/solu/tools/nr/band-bw").then(g=>{const w=g==null?void 0:g.data;w&&(p(w.nr||{}),r(w.lte||{}),d(w.nr_raster||{}),x({nr:w.nr_freq||{},lte:w.lte_freq||{}}))})},[]),e.jsx(ys,{nrBandBw:n,lteBandBw:o,nrRaster:i,bandFreq:s})}const Rn=ot(({token:t,css:n})=>({chartWrapper:n`
    margin-top: 16px;
    margin-bottom: 8px;
    position: relative;
  `,chartSvg:n`
    display: block;
    outline: none;
    border: none;
  `,legendItem:n`
    font-size: 11px;
    color: ${t.colorTextSecondary};
    display: flex;
    align-items: center;
    gap: 4px;
  `,legendDot:n`
    display: inline-block;
    width: 12px;
    height: 8px;
    border-radius: 2px;
    opacity: 0.7;
  `,tooltipBox:n`
    background: ${t.colorBgElevated};
    border: 1px solid ${t.colorBorder};
    border-radius: 6px;
    padding: 6px 10px;
    font-size: 12px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
    line-height: 1.6;
  `,tooltipTitle:n`
    font-weight: 700;
    margin-bottom: 2px;
  `,tooltipText:n`
    color: ${t.colorTextSecondary};
  `,tooltipLabel:n`
    font-weight: 700;
  `,contentWrapper:n`
    padding: 8px 24px 16px;
  `,topRow:n`
    margin-bottom: 12px;
    display: flex;
    gap: 24px;
    align-items: center;
    flex-wrap: nowrap;
  `,sectionLabel:n`
    font-size: 12px;
  `,attemptsInput:n`
    margin-top: 4px;
  `,cellsSection:n`
    margin-bottom: 8px;
  `,cellsInner:n`
    margin-top: 8px;
  `,addCellBtn:n`
    margin-top: 4px;
  `,runRow:n`
    margin-top: 16px;
    display: flex;
    justify-content: flex-end;
  `,spinWrapper:n`
    text-align: center;
    margin-top: 24px;
  `,resultWrapper:n`
    margin-top: 8px;
  `,resultBlock:n`
    margin-bottom: 16px;
  `,resultHeader:n`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    flex-wrap: wrap;
  `,attemptsText:n`
    font-size: 12px;
  `,noResultText:n`
    padding: 12px 0;
    color: #999;
    font-size: 12px;
  `,noResultLink:n`
    font-size: 12px;
  `,resultTable:n`
    margin-top: 8px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,victimTable:n`
    margin-top: 12px;
    .ant-table-thead > tr > th {
      font-size: 12px;
      white-space: nowrap;
    }
    .ant-table-tbody > tr > td {
      font-size: 11px;
    }
  `,sectionTitle:n`
    font-size: 12px;
    font-weight: 600;
    color: ${t.colorTextSecondary};
    margin: 12px 0 4px;
  `,pimModeGroup:n`
    display: inline-flex;
    gap: 6px;
    position: relative;
  `,pimModeIndicator:n`
    position: absolute;
    border-radius: 4px;
    background: #976CF420;
    border: 1px dashed #976CF4;
    transition: left 0.25s cubic-bezier(0.4, 0, 0.2, 1), width 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    pointer-events: none;
    box-sizing: border-box;
  `,pimModeBtn:n`
    font-size: 13px;
    padding: 2px 8px;
    border-radius: 4px;
    border: 1px dashed ${t.colorBorder};
    background: transparent;
    color: ${t.colorTextSecondary};
    cursor: pointer;
    position: relative;
    transition: color 0.2s, border-color 0.2s, transform 0.15s;
    &:hover {
      border-color: #976CF480;
      color: #976CF4;
    }
    &:active {
      transform: scale(0.95);
    }
  `,cellRow:n`
    display: flex;
    gap: 8px;
    align-items: center;
    margin-bottom: 8px;
    .ant-select .ant-select-selector {
      cursor: pointer !important;
    }
    .ant-select .ant-select-selector input {
      cursor: pointer !important;
    }
    .ant-select .ant-select-arrow {
      cursor: pointer !important;
    }
  `,cellLabel:n`
    font-size: 12px;
    min-width: 48px;
  `})),{Text:kn}=cn,ws=[{label:"3rd & 5th Order PIM",value:"order3_5"},{label:"3rd Order PIM Only",value:"order3_only"},{label:"5th Order PIM Only",value:"order5_only"}],js=[1,3,7,25,66];function Ss({cells:t}){const{token:n}=Dt.useToken(),{styles:p}=Rn(),[o,r]=a.useState(null),[i,d]=a.useState(null),s=a.useRef(null),x=a.useRef(null);if(!t||t.length===0)return null;const g={};t.forEach(h=>{const $=Number(String(h.band).toLowerCase().replace(/^[nb]/,""));g[$]||(g[$]={bandNum:$,cells:[],dl_min:1/0,dl_max:-1/0,ul_min:1/0,ul_max:-1/0});const z=g[$];z.cells.push(h),h.dl_freq_low_mhz!=null&&(z.dl_min=Math.min(z.dl_min,h.dl_freq_low_mhz),z.dl_max=Math.max(z.dl_max,h.dl_freq_high_mhz)),h.ul_freq_low_mhz!=null&&(z.ul_min=Math.min(z.ul_min,h.ul_freq_low_mhz),z.ul_max=Math.max(z.ul_max,h.ul_freq_high_mhz))});const w=700,k=100,_=16,y=14,j=16,E=14,M=8,v=[];let C=4;Object.values(g).forEach(h=>{const $=[];h.dl_min!==1/0&&$.push({type:"dl",cells:h.cells});const z=h.ul_min!==1/0&&Math.abs(h.ul_min-h.dl_min)<=1;if(h.ul_min!==1/0&&!z&&$.push({type:"ul",cells:h.cells}),!$.length)return;const b=_+$.length*y+($.length-1)*j+6;v.push({bandLabel:`Band ${h.bandNum}`,bandKey:h.bandNum,rows:$,y:C,groupH:b,isTdd:z}),C+=b+E});const u=[];if(v.forEach(({rows:h})=>h.forEach($=>$.cells.forEach(z=>{const b=$.type==="dl"?z.dl_freq_low_mhz:z.ul_freq_low_mhz,O=$.type==="dl"?z.dl_freq_high_mhz:z.ul_freq_high_mhz;b!=null&&(u.push(b),u.push(O))}))),!u.length)return null;const m=Math.min(...u),f=Math.max(...u)-m||1,D=h=>k+(h-m)/f*(w-k*2),I=["#976cf4","#23969a","#e65d6a","#b98327","#5b85d0","#d82177"];return e.jsxs("div",{ref:s,className:p.chartWrapper,children:[e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:12,marginBottom:2,flexWrap:"wrap"},children:[e.jsx(at,{style:{marginBottom:0,marginTop:0,color:"#23969A",background:"#23969A20",borderColor:"#23969A60"},children:"Frequency Spectrum Allocation"}),t.map((h,$)=>e.jsxs("span",{className:p.legendItem,children:[e.jsx("span",{className:p.legendDot,style:{background:I[$%I.length]}}),h.name]},$))]}),e.jsx("svg",{width:"100%",viewBox:`0 0 ${w} ${C}`,preserveAspectRatio:"xMidYMid meet",className:p.chartSvg,onMouseLeave:()=>d(null),children:v.map((h,$)=>{const{bandLabel:z,bandKey:b,rows:O,y:J,groupH:Z,isTdd:ie}=h,se=o===b;return e.jsxs("g",{children:[e.jsx("rect",{x:4,y:J+M,width:w-8,height:Z-M,fill:"transparent",onMouseEnter:()=>{x.current=setTimeout(()=>r(b),5e3)},onMouseLeave:()=>{clearTimeout(x.current),r(null)},style:{cursor:"default"}}),e.jsx("path",{d:`M ${10+z.length*6+8} ${J+M} H ${w-8} a4,4 0 0 1 4,4 V ${J+Z-4} a4,4 0 0 1 -4,4 H 8 a4,4 0 0 1 -4,-4 V ${J+M+4} a4,4 0 0 1 4,-4 H 10`,fill:"none",stroke:n.colorBorder,strokeWidth:1,strokeDasharray:"4,4",style:{pointerEvents:"none"}}),e.jsx("text",{x:14,y:J+M+4,style:{fontSize:9,fontWeight:700,fontStyle:"italic",fontFamily:"Forte Forward",pointerEvents:"none"},fill:n.colorTextTertiary,textAnchor:"start",children:z}),O.map((N,B)=>{const P=J+_+B*(y+j),Q=N.cells.map(ue=>N.type==="dl"?ue.dl_freq_low_mhz:ue.ul_freq_low_mhz).filter(ue=>ue!=null),oe=N.cells.map(ue=>N.type==="dl"?ue.dl_freq_high_mhz:ue.ul_freq_high_mhz).filter(ue=>ue!=null),Le=P+y/2+3;return e.jsxs("g",{style:{pointerEvents:"none"},children:[N.cells.map((ue,ce)=>{const G=t.findIndex(be=>be.name===ue.name),ee=I[G%I.length],le=N.type==="dl"?ue.dl_freq_low_mhz:ue.ul_freq_low_mhz,de=N.type==="dl"?ue.dl_freq_high_mhz:ue.ul_freq_high_mhz;if(le==null||de==null)return null;const we=Math.round(D(le)),me=Math.round(D(de));return e.jsx("rect",{x:we,y:P,width:Math.max(me-we,2),height:y,fill:ee,opacity:.85,rx:2,style:{cursor:"pointer",pointerEvents:"all"},onMouseMove:be=>{const ae=s.current;if(!ae)return;const je=ae.getBoundingClientRect();d({cell:ue,rowType:N.type,isTdd:ie,x:be.clientX-je.left,y:be.clientY-je.top,containerW:je.width})},onMouseLeave:()=>d(null)},ce)}),Q.length>0&&e.jsx("text",{x:Math.round(D(Math.min(...Q)))-3,y:Le,style:{fontSize:8},fill:n.colorTextSecondary,textAnchor:"end",children:Math.min(...Q).toFixed(1)}),oe.length>0&&e.jsx("text",{x:Math.round(D(Math.max(...oe)))+3,y:Le,style:{fontSize:8},fill:n.colorTextSecondary,textAnchor:"start",children:Math.max(...oe).toFixed(1)})]},B)}),O.map((N,B)=>{const P=J+_+B*(y+j);return e.jsx("text",{x:12,y:P+y/2+4,style:{fontSize:9,fontWeight:700,pointerEvents:"none",opacity:se?1:0,transition:"opacity 0.15s"},textAnchor:"start",children:N.type==="dl"&&ie?e.jsxs(e.Fragment,{children:[e.jsx("tspan",{fill:"#23969a",children:"DL"}),e.jsx("tspan",{fill:"#888",children:"/"}),e.jsx("tspan",{fill:"#e75fa0",children:"UL"})]}):e.jsx("tspan",{fill:N.type==="dl"?"#23969a":"#e75fa0",children:N.type.toUpperCase()})},`label-${B}`)})]},$)})}),i&&(()=>{const{cell:h,rowType:$,isTdd:z,x:b,y:O,containerW:J}=i,Z=$==="dl",ie=Z?h.dl_freq_low_mhz:h.ul_freq_low_mhz,se=Z?h.dl_freq_high_mhz:h.ul_freq_high_mhz,N=Z?h.dl_freq_mhz:h.ul_freq_mhz,B=Z?h.dl_arfcn??h.dl_earfcn:h.ul_arfcn??h.ul_earfcn,P=200,Q=J&&b+12+P>J;return e.jsxs("div",{className:p.tooltipBox,style:{position:"absolute",left:Q?b-P-8:b+12,top:O-10,transform:"translateY(-100%)",pointerEvents:"none",zIndex:100,width:P},children:[e.jsxs("div",{className:p.tooltipTitle,children:[h.name," · ",e.jsx("span",{style:{color:h.rat==="lte"?"#52c41a":"#5b85d0",fontWeight:700},children:(h.rat||"nr").toUpperCase()})," · ",Z&&z?e.jsxs(e.Fragment,{children:[e.jsx("span",{style:{color:"#23969a"},children:"DL"}),e.jsx("span",{style:{color:"#888"},children:"/"}),e.jsx("span",{style:{color:"#e75fa0"},children:"UL"})]}):e.jsx("span",{style:{color:Z?"#23969a":"#e75fa0"},children:$.toUpperCase()})]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"BW:"})," ",h.bw_mhz," MHz"]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"ARFCN:"})," ",B??"—"]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"Freq:"})," ",N," MHz"]}),e.jsxs("div",{className:p.tooltipText,children:[e.jsx("span",{className:p.tooltipLabel,children:"Range:"})," ",ie==null?void 0:ie.toFixed(2),"–",se==null?void 0:se.toFixed(2)," MHz"]})]})})()]})}function Cs({cell:t,idx:n,onChange:p,onRemove:o,loading:r,nrBandBw:i,lteBandBw:d,nrRaster:s}){var u;const{styles:x}=Rn(),g=t.rat||"nr",w=t.scs??15,k=g==="lte"?Object.keys(d).map(Number):Object.keys(i).map(Number),_=js.filter(m=>k.includes(m)),y=k.filter(m=>!_.includes(m)),j=[{label:"Common",options:_.map(m=>({label:String(m),value:m}))},{label:"All",options:y.map(m=>({label:String(m),value:m}))}],E=g==="lte"?t.band?d[t.band]||[]:[]:t.band?((u=i[t.band])==null?void 0:u[w])||[]:[],M=g==="nr"&&t.band?s[t.band]??s[String(t.band)]??[]:[],v=M.length>1,C=t.raster??M[0]??null;return e.jsxs("div",{className:x.cellRow,children:[e.jsxs(kn,{type:"secondary",className:x.cellLabel,children:["Cell ",n+1]}),e.jsx(Ce,{title:"Radio Access Technology",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:g,style:{width:72,cursor:"pointer"},options:[{label:"NR",value:"nr"},{label:"LTE",value:"lte"}],onChange:m=>p({...t,rat:m,band:null,bw:null,scs:null,raster:null})})}),e.jsx(Ce,{title:"Frequency Band",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",showSearch:!0,placeholder:"Band",value:t.band??null,style:{width:90,cursor:"pointer"},options:j,onChange:m=>p({...t,band:m,bw:null,raster:null}),filterOption:(m,T)=>String(T.value).includes(m)})}),g==="nr"?e.jsx(Ce,{title:"Subcarrier Spacing",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:w,style:{width:110,cursor:"pointer"},options:[15,30,60].map(m=>({label:`SCS ${m} kHz`,value:m})),onChange:m=>p({...t,scs:m,bw:null})})}):e.jsx(Ce,{title:"Subcarrier Spacing (fixed for LTE)",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:15,style:{width:110,cursor:"pointer"},disabled:!0,options:[{label:"SCS 15 kHz",value:15}]})}),v?e.jsx(Ce,{title:"ΔFRaster: frequency raster step for ARFCN alignment",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",value:C,style:{width:110,cursor:"pointer"},options:M.map(m=>({label:`ΔF ${m} kHz`,value:m})),onChange:m=>p({...t,raster:m})})}):e.jsx("div",{style:{width:110}}),e.jsx(Ce,{title:"Channel Bandwidth",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Ie,{size:"small",placeholder:"BW (MHz)",value:t.bw??null,style:{width:100,cursor:"pointer"},disabled:!t.band,options:E.map(m=>({label:`${m} MHz`,value:m})),onChange:m=>p({...t,bw:m})})}),e.jsx(Ce,{title:"Remove",mouseEnterDelay:3,mouseLeaveDelay:0,trigger:["hover"],children:e.jsx(Be,{size:"small",type:"text",danger:!0,icon:e.jsx(Ut,{}),onClick:o,disabled:r})})]})}function ks({cells:t,bandFreq:n}){const{styles:p}=Rn(),o=i=>{var x,g;const d=Number(String(i.band).toLowerCase().replace(/^[nb]/,"")),s=i.rat==="lte"?(x=n==null?void 0:n.lte)==null?void 0:x[d]:(g=n==null?void 0:n.nr)==null?void 0:g[d];return s?[s.dl?`${s.dl[0]}–${s.dl[1]}`:null,s.ul?`${s.ul[0]}–${s.ul[1]}`:null].filter(Boolean).join(" / "):null},r=[{title:"Cell",dataIndex:"name",width:60},{title:"Band",dataIndex:"band",width:70,render:(i,d)=>{var s;return e.jsxs(at,{color:d.rat==="lte"?"green":"blue",children:[(s=d.rat)==null?void 0:s.toUpperCase()," ",i]})}},{title:"Band Range (MHz)",width:180,render:(i,d)=>o(d)??"—"},{title:"BW (MHz)",dataIndex:"bw_mhz",width:70},{title:"DL ARFCN",width:90,render:(i,d)=>d.dl_arfcn??d.dl_earfcn??"—"},{title:"DL Freq (MHz)",dataIndex:"dl_freq_mhz",width:100},{title:"DL Range (MHz)",width:160,render:(i,d)=>`${d.dl_freq_low_mhz} – ${d.dl_freq_high_mhz}`},{title:"UL ARFCN",width:90,render:(i,d)=>d.ul_arfcn??d.ul_earfcn??"—"},{title:"UL Freq (MHz)",dataIndex:"ul_freq_mhz",width:100,render:i=>i??"—"},{title:"UL Range (MHz)",width:160,render:(i,d)=>d.ul_freq_low_mhz!=null?`${d.ul_freq_low_mhz} – ${d.ul_freq_high_mhz}`:"—"}];return e.jsx(Na,{size:"small",dataSource:(t||[]).map((i,d)=>({...i,key:d})),columns:r,pagination:!1,scroll:{x:!0},className:p.resultTable})}function Ns({value:t,onChange:n}){const{styles:p}=Rn(),o=a.useRef(null),[r,i]=a.useState({}),d=()=>{if(!o.current)return;const s=o.current.querySelector(`[data-value="${t}"]`);if(!s)return;const x=o.current.getBoundingClientRect();if(!x.width)return;const g=s.getBoundingClientRect();i({width:g.width,height:g.height,left:g.left-x.left,top:g.top-x.top})};return a.useEffect(()=>{d();const s=new ResizeObserver(()=>d());return o.current&&s.observe(o.current),()=>s.disconnect()},[t]),e.jsxs("div",{ref:o,className:p.pimModeGroup,children:[e.jsx("div",{className:p.pimModeIndicator,style:r}),ws.map(s=>e.jsx("button",{"data-value":s.value,className:p.pimModeBtn,style:t===s.value?{color:"#976CF4",fontWeight:600,borderColor:"transparent"}:{},onClick:()=>n(s.value),children:s.label},s.value))]})}function $s({cells:t,setCells:n,pimMode:p,setPimMode:o,maxAttempts:r,setMaxAttempts:i,loading:d,result:s,run:x,nrBandBw:g,lteBandBw:w,nrRaster:k,bandFreq:_}){const{styles:y}=Rn(),j=()=>n(v=>[...v,{rat:"nr",band:null,bw:null}]),E=v=>n(C=>C.filter((u,m)=>m!==v)),M=(v,C)=>n(u=>u.map((m,T)=>T===v?C:m));return e.jsxs("div",{className:y.contentWrapper,children:[e.jsxs("div",{className:y.topRow,children:[e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:8,flexShrink:0},children:[e.jsx(kn,{type:"secondary",className:y.sectionLabel,children:"PIM Interference"}),e.jsx(Ns,{value:p,onChange:o})]}),e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:8,flexShrink:0},children:[e.jsx(kn,{type:"secondary",className:y.sectionLabel,children:"Max Attempts"}),e.jsx(go,{size:"small",className:"pim-interference-max-attempts",min:1e3,max:5e4,step:r<1e4?1e3:1e4,value:r,onChange:v=>i(v||1e3),style:{width:110}})]})]}),e.jsxs("div",{className:y.cellsSection,children:[e.jsx(kn,{type:"secondary",className:y.sectionLabel,children:"Cells"}),e.jsx("div",{className:y.cellsInner,children:t.map((v,C)=>e.jsx(Cs,{cell:v,idx:C,onChange:u=>M(C,u),onRemove:()=>E(C),loading:d,nrBandBw:g,lteBandBw:w,nrRaster:k},C))}),e.jsx(Be,{size:"small",icon:e.jsx(hn,{}),onClick:j,disabled:d||t.length>=6,className:y.addCellBtn,children:"Add Cell"})]}),e.jsx("div",{className:y.runRow,children:e.jsx(Be,{type:"primary",icon:e.jsx(fo,{}),loading:d,onClick:x,danger:!0,children:"Find PIM Interference"})}),d&&e.jsx("div",{className:y.spinWrapper,children:e.jsx(gn,{})}),s&&(()=>{if(s.error)return e.jsxs("div",{className:y.resultWrapper,children:[e.jsx("div",{className:y.resultHeader,children:e.jsx(at,{color:"error",children:"No Matching Combination Found"})}),e.jsxs("div",{className:y.noResultText,children:[s.error," Try increasing ",e.jsx(cn.Link,{onClick:()=>{const h=document.querySelector(".pim-interference-max-attempts");h==null||h.focus()},className:y.noResultLink,children:"Max Attempts"})," and retry."]})]});const{cells:v,has_order3:C,has_order5:u,victims_order3:m,victims_order5:T,attempts:f,pimMode:D}=s,I=D==="order3_5"?"3rd & 5th order PIM interference detected":D==="order5_only"?"5th order PIM interference detected":"3rd order PIM interference detected";return e.jsxs("div",{className:y.resultWrapper,children:[e.jsxs("div",{className:y.resultHeader,children:[e.jsx(at,{color:"success",children:I}),e.jsxs(kn,{type:"secondary",className:y.attemptsText,children:["Attempts: ",f==null?void 0:f.toLocaleString()]})]}),e.jsx("div",{className:y.sectionTitle,children:"Cell Frequency Assignment"}),e.jsx(ks,{cells:v,bandFreq:_}),e.jsx(Ss,{cells:v})]})})()]})}function Ts({inline:t}){const[n,p]=a.useState([{rat:"nr",band:null,bw:null}]),[o,r]=a.useState("order3_5"),[i,d]=a.useState(1e4),[s,x]=a.useState(!1),[g,w]=a.useState(null),[k,_]=a.useState({}),[y,j]=a.useState({}),[E,M]=a.useState({}),[v,C]=a.useState({nr:{},lte:{}});a.useEffect(()=>{Rt.get("/solu/tools/nr/band-bw").then(T=>{T!=null&&T.data&&(_(T.data.nr||{}),j(T.data.lte||{}),M(T.data.nr_raster||{}),C({nr:T.data.nr_freq||{},lte:T.data.lte_freq||{}}))})},[]);const m={cells:n,setCells:p,pimMode:o,setPimMode:r,maxAttempts:i,setMaxAttempts:d,loading:s,result:g,run:async()=>{if(n.find(f=>!f.band||!f.bw))return ve.warning("Please fill in band and bandwidth for all cells");x(!0),w(null);try{const f={cells:n.map((h,$)=>({name:`cell${$+1}`,band:h.band,rat:h.rat||"nr",bw:h.bw,...h.scs?{scs:h.scs}:{},...h.raster?{raster:h.raster}:{}})),pim_mode:o,max_attempts:i},D=await Rt.post("/solu/tools/pim/interference",f),I=D==null?void 0:D.data;w(I!=null&&I.error?{error:I.error}:{...I,pimMode:o})}catch(f){w({error:(f==null?void 0:f.message)||"Request failed"})}finally{x(!1)}},nrBandBw:k,lteBandBw:y,nrRaster:E,bandFreq:v};return e.jsx($s,{...m})}const no=[{key:"nr_arfcn",icon:e.jsx(An,{style:{fontSize:18,color:"#667eea"}}),title:"ARFCN / EARFCN Converter",desc:"Convert between ARFCN/EARFCN and frequency (MHz) for NR FR1 and LTE bands. Based on 3GPP TS 38.104 / TS 36.101.",label:"NR & LTE"},{key:"arfcn_slot",icon:e.jsx(ba,{style:{fontSize:18,color:"#23969a"}}),title:"ARFCN Slots Calculator",desc:"Calculate valid ARFCN/EARFCN slots for a given NR or LTE band and bandwidth. Supports multi-cell placement with adjacent/non-adjacent options.",label:"NR & LTE"},{key:"pim_combination",icon:e.jsx(ba,{style:{fontSize:18,color:"#f59e0b"}}),title:"PIM Free Finder",desc:"Find a PIM-free ARFCN assignment for multi-band cells. Specify band, RAT and bandwidth per cell.",label:"PIM AC"},{key:"pim_interference",icon:e.jsx(fo,{style:{fontSize:18,color:"#e65d6a"}}),title:"PIM Interference Finder",desc:"Find a cell frequency combination that intentionally produces 3rd order, 5th order, or both 3rd & 5th order PIM interference. Useful for PIM testing and validation scenarios.",label:"PIM AC"}],_s={nr_arfcn:860,arfcn_slot:1100,pim_combination:1100,pim_interference:1100},zs={nr_arfcn:e.jsx(ds,{inline:!0}),arfcn_slot:e.jsx(vs,{inline:!0}),pim_combination:e.jsx(us,{inline:!0}),pim_interference:e.jsx(Ts,{inline:!0})};function As({visible:t}){const{t:n}=Ze(),{styles:p}=ss(),[o,r]=a.useState(()=>{try{return JSON.parse(sessionStorage.getItem("tools_tabs")||"[]")}catch{return[]}}),[i,d]=a.useState(()=>sessionStorage.getItem("tools_activeKey")||null),s=u=>{d(u),u?sessionStorage.setItem("tools_activeKey",u):sessionStorage.removeItem("tools_activeKey")},[x,g]=a.useState(!!i),w=a.useRef(!1),[k,_]=a.useState(!1),y=a.useRef(!1);a.useEffect(()=>{t?(_(!1),y.current=!0,requestAnimationFrame(()=>requestAnimationFrame(()=>{y.current=!1,_(!0)}))):_(!1)},[t]),a.useEffect(()=>{w.current&&i&&(w.current=!1,requestAnimationFrame(()=>requestAnimationFrame(()=>g(!0))))},[i]);const j=u=>{r(m=>{const T=m.find(f=>f.key===u.key)?m:[...m,u];return sessionStorage.setItem("tools_tabs",JSON.stringify(T)),T}),g(!1),w.current=!0,s(u.key)},E=u=>{r(m=>{const T=m.filter(f=>f.key!==u);return sessionStorage.setItem("tools_tabs",JSON.stringify(T)),i===u&&(T.length>0?s(T[T.length-1].key):(g(!1),s(null))),T})},[M,v]=a.useState(""),C=no.filter(u=>{if(!M)return!0;const m=M.toLowerCase();return u.title.toLowerCase().includes(m)||u.desc.toLowerCase().includes(m)||u.label.toLowerCase().includes(m)});return e.jsxs("div",{style:{width:"100%",height:"100%",opacity:k?1:0,transform:k?"translateY(0)":"translateY(24px)",transition:k?"opacity 0.5s ease-out, transform 0.5s ease-out":"none"},children:[e.jsxs("div",{style:{display:i?"none":"block"},className:p.toolContainer,children:[e.jsxs("div",{className:"tool-header",children:[n("genAi.tools"),e.jsx("div",{className:p.headerActions,children:e.jsx(it,{prefix:e.jsx(ta,{style:{color:"#888"}}),placeholder:n("genAi.searchTools"),allowClear:!0,value:M,onChange:u=>v(u.target.value),style:{width:200,height:36}})})]}),e.jsx("div",{className:"tool-flex",children:C.map(u=>e.jsxs(na,{hoverable:!0,onClick:()=>j(u),style:{cursor:"pointer"},children:[e.jsx("div",{className:"card-type-label",children:u.label}),e.jsx("div",{style:{marginBottom:12},children:u.icon}),e.jsx("div",{style:{fontWeight:600,fontSize:15,marginBottom:8},children:u.title}),e.jsx("div",{style:{fontSize:13,opacity:.65,lineHeight:1.5},children:u.desc})]},u.key))})]}),e.jsxs("div",{style:{display:"flex",flexDirection:"column",width:"100%",opacity:x?1:0,transform:x?"translateY(0)":"translateY(18px)",transition:"opacity 0.4s ease, transform 0.4s ease",pointerEvents:x?"auto":"none",...!i&&!x?{position:"absolute",visibility:"hidden"}:{}},children:[e.jsxs("div",{className:p.tabBar,children:[e.jsx(Be,{size:"small",type:"text",icon:e.jsx(Zo,{}),onClick:()=>{g(!1),setTimeout(()=>s(null),200)},style:{margin:"4px 6px",color:"#888",flexShrink:0}}),o.map(u=>e.jsxs("div",{className:`${p.tabItem} ${i===u.key?"active":""}`,onClick:()=>s(u.key),children:[u.title,e.jsx(ho,{style:{fontSize:10,marginLeft:2},onClick:m=>{m.stopPropagation(),E(u.key)}})]},u.key))]}),no.map(u=>e.jsx("div",{style:{display:o.find(m=>m.key===u.key)&&i===u.key?"block":"none",maxWidth:_s[u.key],maxHeight:"75vh",overflow:"auto",margin:"16px auto 0",scrollbarWidth:"none",width:"100%"},children:zs[u.key]},u.key))]})]})}const Un=[{key:"ai-palette",label:"AI Palette",accent:"",vars:""},{key:"warm-light",label:"Light Warm Sand",labelCN:"暖沙色",accent:"#b85c20",vars:"--bg-base:linear-gradient(148deg,#fdf6e8 0%,#f9edd6 50%,#f4e2c4 100%);--bg-surface:#fef8ed;--bg-card:#fffdf7;--bg-elevated:#faefd8;--bg-hover:rgba(180,90,30,0.07);--bg-disabled:#ecdcc0;--bg-selected:rgba(180,90,30,0.10);--accent:#b85c20;--accent-dim:rgba(184,92,32,0.13);--accent2:#7a4010;--accent2-dim:rgba(122,64,16,0.13);--accent3:#c47c00;--accent4:#5a7a3a;--accent5:#a0522d;--accent6:#8b6914;--success:#4a7c3a;--success-dim:rgba(74,124,58,0.13);--warning:#c47c00;--warning-dim:rgba(196,124,0,0.13);--danger:#b83020;--danger-dim:rgba(184,48,32,0.13);--info:#3a6a8a;--info-dim:rgba(58,106,138,0.13);--text-on-base:#2c1a08;--text-on-card:#261408;--text-secondary-base:#6b3a18;--text-muted-base:#9a7a58;--text-primary:#2c1a08;--text-secondary:#6b3a18;--text-muted:#9a7a58;--text-disabled:#c8a882;--border-base:rgba(180,90,30,0.16);--border-base-accent:rgba(180,90,30,0.40);--border-card:rgba(180,90,30,0.12);--border-card-accent:rgba(180,90,30,0.32);--border:rgba(180,90,30,0.12);--border-accent:rgba(180,90,30,0.32);--r-sm:6px;--r:10px;--r-lg:16px;--overlay:rgba(30,14,4,0.5);--shadow:0 4px 20px rgba(140,70,20,0.18);--glow:0 0 24px rgba(196,124,0,0.30);",colorDirection:"warm sand tone (暖沙色): light cream/amber background, warm terracotta accents, earthy tones"},{key:"dark-starry",label:"Dark Starry Night",labelCN:"星夜蓝",accent:"#3b9eff",vars:"--bg-base:linear-gradient(148deg,#080e1f 0%,#0b1228 50%,#0e1535 100%);--bg-surface:#0d1530;--bg-card:#111c3a;--bg-elevated:#162040;--bg-hover:rgba(64,148,255,0.08);--bg-disabled:#1a2545;--bg-selected:rgba(59,158,255,0.12);--accent:#3b9eff;--accent-dim:rgba(59,158,255,0.14);--accent2:#a78bfa;--accent2-dim:rgba(167,139,250,0.14);--accent3:#60d0ff;--accent4:#34d399;--accent5:#f472b6;--accent6:#818cf8;--success:#34d399;--success-dim:rgba(52,211,153,0.13);--warning:#fbbf24;--warning-dim:rgba(251,191,36,0.13);--danger:#f87171;--danger-dim:rgba(248,113,113,0.13);--info:#60d0ff;--info-dim:rgba(96,208,255,0.13);--text-on-base:#e8eeff;--text-on-card:#dde6ff;--text-secondary-base:#a0b4d8;--text-muted-base:#5a7099;--text-primary:#e8eeff;--text-secondary:#a0b4d8;--text-muted:#5a7099;--text-disabled:#2e4068;--border-base:rgba(59,158,255,0.14);--border-base-accent:rgba(59,158,255,0.38);--border-card:rgba(59,158,255,0.10);--border-card-accent:rgba(59,158,255,0.30);--border:rgba(59,158,255,0.10);--border-accent:rgba(59,158,255,0.30);--r-sm:6px;--r:10px;--r-lg:16px;--overlay:rgba(4,8,20,0.6);--shadow:0 4px 24px rgba(0,10,40,0.50);--glow:0 0 28px rgba(59,158,255,0.32);",colorDirection:"starry night blue tone (星夜蓝): deep navy/indigo dark background, electric blue accents, soft lavender secondary"}],fa=[{label:"Auto Light",labelCN:"自动浅色",color:"#f5f0e8",prompt:"Surprise me with a creative light theme! Pick any unique color palette you like — be bold and original. The only rule: it must look completely different from the current theme. Light background, your choice of accent colors."},{label:"Auto Dark",labelCN:"自动深色",color:"#1a1a2e",prompt:"Surprise me with a creative dark theme! Pick any unique color palette you like — be bold and original. The only rule: it must look completely different from the current theme. Dark background, your choice of accent colors."},{label:"Light Amber",labelCN:"琥珀色",color:"#d4920b",prompt:"Please change the theme to a Light Amber style: warm amber/honey background, golden accents, soft cream tones (琥珀色暖光风格)"},{label:"Light Rosé",labelCN:"玫瑰金",color:"#e8a0bf",prompt:"Please change the theme to a Light Rosé Gold style: soft blush/rose background, rose-gold accents, warm pink tones (玫瑰金浅色风格)"},{label:"Light Lavender",labelCN:"薰衣草",color:"#a78bfa",prompt:"Please change the theme to a Light Lavender style: soft lavender/lilac background, purple accents, gentle pastel tones (薰衣草浅紫风格)"},{label:"Dark Ocean",labelCN:"深海蓝",color:"#0ea5e9",prompt:"Please change the theme to a Dark Ocean Blue style: deep navy background, cyan/teal accents, cool blue tones (深海蓝暗色风格)"},{label:"Dark Forest",labelCN:"森林绿",color:"#22c55e",prompt:"Please change the theme to a Dark Forest Green style: deep emerald background, lime/mint accents, earthy greens (森林绿暗色风格)"},{label:"Dark Cosmic",labelCN:"星空紫",color:"#a855f7",prompt:"Please change the theme to a Dark Cosmic Purple style: deep violet background, magenta/lavender accents, nebula tones (星空紫暗色风格)"}],za="lumina_ai_palettes",_o="lumina_theme_key",zo="lumina_active_ai_vars";function Bs(){try{return localStorage.getItem(_o)||"ai-palette"}catch{return"ai-palette"}}function Sn(t){try{localStorage.setItem(_o,t)}catch{}}function Ls(){try{return localStorage.getItem(zo)||""}catch{return""}}function ao(t){try{localStorage.setItem(zo,t)}catch{}}function Ao(){try{return JSON.parse(localStorage.getItem(za)||"[]")}catch{return[]}}function oo(t){try{const n=Ao();n.push({vars:t,ts:Date.now()}),localStorage.setItem(za,JSON.stringify(n))}catch{}}function Is(t=5){try{let n=Ao();n.length>t&&(n=n.slice(-t)),localStorage.setItem(za,JSON.stringify(n))}catch{}}const Aa="lumina_saved_palettes";function _n(){try{return JSON.parse(localStorage.getItem(Aa)||"[]")}catch{return[]}}const Bo=8;function Rs(t,n){try{const p=_n();return p.length>=Bo?!1:(p.push({name:t,vars:n,ts:Date.now()}),localStorage.setItem(Aa,JSON.stringify(p)),!0)}catch{return!1}}function Ds(t){try{const n=_n().filter(p=>p.ts!==t);localStorage.setItem(Aa,JSON.stringify(n))}catch{}}function ro(t){const n=t.match(/:root\s*\{([^}]*)\}/s);return n?n[1].trim():""}const Ms=Ln({html:!0,breaks:!0}),Es=ot(({token:t,css:n})=>{var p,o,r,i,d,s,x,g,w,k;return{page:n`
    display: flex;
    flex-direction: column;
    height: 100%;
    box-sizing: border-box;
    overflow: hidden;
    background: ${t.colorBgLayout};
    font-family: ${t.fontFamily};
  `,pageFull:n`
    position: fixed;
    inset: 0;
    z-index: 1000;
    display: flex;
    flex-direction: column;
    box-sizing: border-box;
    overflow: hidden;
    background: ${t.colorBgLayout};
    font-family: ${t.fontFamily};
  `,header:n`
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 0 20px;
    height: 48px;
    border-bottom: 1px solid ${t.colorBorder};
    flex-shrink: 0;
    background: ${t.colorBgContainer};
  `,headerTitle:n`
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 14px;
    font-weight: 600;
    color: ${t.colorText};
    user-select: none;
  `,headerBadge:n`
    font-size: 10px;
    padding: 1px 7px;
    border-radius: 10px;
    background: linear-gradient(90deg, #667eea, #764ba2);
    color: white;
    font-weight: 500;
    letter-spacing: 0.3px;
  `,headerRight:n`
    margin-left: auto;
    display: flex;
    align-items: center;
    gap: 8px;
  `,body:n`
    display: flex;
    flex: 1;
    min-height: 0;
    overflow: hidden;
    position: relative;
  `,resizeHandle:n`
    width: 4px;
    flex-shrink: 0;
    cursor: col-resize;
    background: ${t.colorBorder};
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
  `,chatPanel:n`
    display: flex;
    flex-direction: column;
    overflow: hidden;
    min-width: 25%;
    max-width: 50%;
    min-height: 0;
    height: 100%;
    background: ${t.colorBgLayout};
    & ::selection { background: #6b21a8; color: #ffffff; }
  `,chatPanelHeader:n`
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 0 16px;
    height: 36px;
    border-bottom: 1px solid ${t.colorBorder};
    font-size: 11px;
    color: ${t.colorTextTertiary};
    flex-shrink: 0;
    background: ${t.colorBgContainer};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
  `,chatMessages:n`
    flex: 1;
    overflow-y: auto;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    scrollbar-width: thin;
    scrollbar-color: ${t.colorBorder} transparent;
  `,emptyState:n`
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    flex: 1;
    gap: 12px;
    color: ${t.colorTextQuaternary};
    padding: 32px 16px;
    text-align: center;
  `,emptyIcon:n`
    font-size: 48px;
    opacity: 0.25;
    background: linear-gradient(135deg, #667eea, #764ba2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  `,emptyTitle:n`
    font-size: 14px;
    font-weight: 600;
    color: ${t.colorTextSecondary};
    margin: 0;
  `,emptyDesc:n`
    font-size: 12px;
    color: ${t.colorTextQuaternary};
    margin: 0;
    line-height: 1.6;
  `,userRow:n`
    display: flex;
    justify-content: flex-end;
    gap: 8px;
    align-items: flex-end;
  `,aiRow:n`
    display: flex;
    justify-content: flex-start;
    gap: 8px;
    align-items: flex-start;
  `,avatar:n`
    width: 28px;
    height: 28px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
    flex-shrink: 0;
  `,userAvatar:n`
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
  `,aiAvatar:n`
    background: linear-gradient(135deg, #23969a, #10b981);
    color: white;
  `,userBubble:n`
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: white;
    padding: 9px 14px;
    border-radius: 16px 16px 4px 16px;
    font-size: 13px;
    line-height: 1.5;
    word-break: break-word;
    white-space: pre-wrap;
    box-shadow: 0 2px 8px rgba(102, 126, 234, 0.3);
  `,aiBubble:n`
    background: ${t.colorBgContainer};
    border: 1px solid ${t.colorBorder};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    max-width: 88%;
    font-size: 13px;
    line-height: 1.6;
    word-break: break-word;
    color: ${t.colorText};
    p { margin: 0 0 8px; color: ${t.colorText}; font-size: 13px; }
    p:last-child { margin-bottom: 0; }
    ul, ol { padding-left: 20px; margin: 4px 0 8px; }
    li { color: ${t.colorText}; font-size: 13px; }
    code { background: ${t.colorFillSecondary}; padding: 1px 5px; border-radius: 3px; font-size: 12px; }
    pre { background: ${t.colorFillSecondary}; padding: 10px; border-radius: 6px; overflow-x: auto; margin: 8px 0; }
    pre code { background: none; padding: 0; }
    h1,h2,h3,h4 { color: ${t.colorText}; margin: 12px 0 6px; font-weight: 600; }
    strong { font-weight: 600; }
  `,loadingBubble:n`
    background: ${t.colorBgContainer};
    border: 1px solid ${t.colorBorder};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    font-size: 13px;
    color: ${t.colorTextTertiary};
    display: flex;
    align-items: center;
    gap: 8px;
  `,loadingDots:n`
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
  `,suggestionsWrap:n`
    padding: 12px 16px;
    border-top: 1px solid ${t.colorBorder};
    flex-shrink: 0;
    background: ${t.colorBgContainer};
  `,suggestionsLabel:n`
    font-size: 10px;
    color: ${t.colorTextQuaternary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 8px;
    font-weight: 500;
  `,suggestionsGrid:n`
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 5px;
  `,suggestionBtn:n`
    text-align: left;
    font-size: 12px;
    height: auto;
    padding: 6px 10px;
    border-radius: 8px;
    border: 1px solid ${t.colorBorder} !important;
    background: ${t.colorBgLayout} !important;
    color: ${t.colorTextSecondary} !important;
    white-space: normal;
    line-height: 1.4;
    transition: all 0.2s ease;
    &:hover {
      border-color: #667eea !important;
      color: #667eea !important;
      background: rgba(102,126,234,0.06) !important;
      transform: translateX(2px);
    }
  `,inputArea:n`
    padding: 12px 16px;
    border-top: 1px solid ${t.colorBorder};
    display: flex;
    gap: 8px;
    align-items: flex-end;
    flex-shrink: 0;
    background: ${t.colorBgContainer};
  `,inputBox:n`
    flex: 1;
    .ant-input {
      box-sizing: border-box;
      min-height: 36px;
      max-height: 120px;
      padding: 7px 12px !important;
      border-radius: 10px;
      border: 1px solid ${t.colorBorder} !important;
      background: ${t.colorBgLayout} !important;
      color: ${t.colorText};
      font-family: ${t.fontFamily};
      font-size: 13px;
      resize: none;
      outline: none;
      line-height: 20px;
      transition: border-color 0.2s, box-shadow 0.2s;
      width: 100%;
      display: block;
      &:focus { border-color: #667eea !important; box-shadow: 0 0 0 2px rgba(102,126,234,0.15) !important; }
      &::placeholder { color: ${t.colorTextDescription||t.colorTextSecondary}; }
    }
  `,sendBtn:n`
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
    .anticon { color: ${t.colorText} !important; opacity: 1 !important; }
    .anticon { color: #fff !important; opacity: 1 !important; }
    .ant-btn-icon { display: flex !important; align-items: center !important; justify-content: center !important; }
    &:hover:not(:disabled) {
      transform: translateY(-1px) !important;
      box-shadow: 0 4px 12px rgba(102,126,234,0.4) !important;
    }
    &:disabled { opacity: 0.5 !important; cursor: not-allowed !important; transform: none !important; box-shadow: none !important; }
  `,previewPanel:n`
    display: flex;
    flex-direction: column;
    overflow: hidden;
    min-width: 320px;
    min-height: 0;
    height: 100%;
    background: ${t.colorBgLayout};
    position: relative;
  `,previewHeader:n`
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 0 16px;
    height: 36px;
    border-bottom: 1px solid ${t.colorBorder};
    flex-shrink: 0;
    font-size: 11px;
    color: ${t.colorTextTertiary};
    background: ${t.colorBgContainer};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
    .ant-btn-icon { margin-inline-end: 1px !important; }
    .ant-btn > .anticon + span, .ant-btn > span + .anticon { margin-inline-start: 1px !important; }
    button > span { gap: 1px !important; display: inline-flex !important; align-items: center !important; }
  `,liveDot:n`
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
  `,previewFrame:n`
    border: none;
    width: 100%;
    height: 100%;
    display: block;
  `,previewFrameWrap:n`
    flex: 1;
    min-height: 0;
    position: relative;
    overflow: hidden;
    background: ${t.colorBgLayout};
  `,previewEmpty:n`
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 12px;
    color: ${t.colorTextQuaternary};
    padding: 32px;
    text-align: center;
  `,previewEmptyIcon:n`
    font-size: 52px;
    opacity: 0.15;
  `,codeView:n`
    flex: 1;
    overflow: auto;
    padding: 16px;
    margin: 0;
    font-size: 11.5px;
    font-family: 'JetBrains Mono', 'Fira Code', 'Consolas', monospace;
    line-height: 1.7;
    background: ${t.colorBgLayout};
    color: ${t.colorText};
    white-space: pre;
    scrollbar-width: thin;
  `,pagesStrip:n`
    flex-shrink: 0;
    border-top: 1px solid ${t.colorBorder};
    background: ${t.colorBgContainer};
    padding: 8px 12px;
    display: flex;
    align-items: center;
    gap: 10px;
    overflow-x: auto;
    scrollbar-width: thin;
    scrollbar-color: ${t.colorBorder} transparent;
    min-height: 90px;
  `,pageThumb:n`
    flex-shrink: 0;
    width: 100px;
    height: 70px;
    border-radius: 6px;
    border: 2px solid ${t.colorBorder};
    overflow: hidden;
    cursor: pointer;
    position: relative;
    transition: border-color 0.2s, transform 0.15s;
    background: #fff;
    &:hover { border-color: #667eea; transform: translateY(-2px); }
  `,pageThumbActive:n`
    border-color: #667eea !important;
    box-shadow: 0 0 0 2px rgba(102,126,234,0.35);
  `,pageThumbLabel:n`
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
  `,pageThumbDel:n`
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
  `,pageThumbDelVisible:n`
    opacity: 1 !important;
  `,themePicker:n`
    cursor: pointer !important;
    .ant-select-selector { cursor: pointer !important; }
    .ant-select-selection-item { cursor: pointer !important; }
  `,btnHeaderIcon:n`
    color: ${t.colorText} !important;
    border-radius: 6px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #111827 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnNewPage:n`
    color: ${((o=(p=t.colorBgBase)==null?void 0:p.charCodeAt)==null?void 0:o.call(p,1))<58?"#34d399":"#059669"} !important;
    border-radius: 6px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #047857 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnClear:n`
    color: ${((i=(r=t.colorBgBase)==null?void 0:r.charCodeAt)==null?void 0:i.call(r,1))<58?"#fb923c":"#ea580c"} !important;
    border-radius: 6px !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #c2410c !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnEdit:n`
    color: ${((s=(d=t.colorBgBase)==null?void 0:d.charCodeAt)==null?void 0:s.call(d,1))<58?"#a78bfa":"#7c3aed"} !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #6d28d9 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnEditActive:n`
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
  `,btnDownload:n`
    color: ${((g=(x=t.colorBgBase)==null?void 0:x.charCodeAt)==null?void 0:g.call(x,1))<58?"#e879f9":"#a21caf"} !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #86198f !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,btnUpload:n`
    color: ${((k=(w=t.colorBgBase)==null?void 0:w.charCodeAt)==null?void 0:k.call(w,1))<58?"#38bdf8":"#0369a1"} !important;
    border-radius: 0 !important;
    transition: color 0.18s, background 0.18s, transform 0.15s !important;
    &:hover {
      color: #fff !important;
      background: #075985 !important;
      transform: translateY(-1px);
    }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `}}),Ps=/\x1b\[[0-9;]*m/g,Hs=t=>t.replace(Ps,""),It=t=>{const n=t.replace("#","");if(n.length<6)return!1;const p=parseInt(n.slice(0,2),16),o=parseInt(n.slice(2,4),16),r=parseInt(n.slice(4,6),16);return(p*299+o*587+r*114)/1e3>128},Fs=t=>{var n;return t&&t.startsWith("linear-gradient")?((n=t.match(/#[0-9a-fA-F]{6}/))==null?void 0:n[0])||"#0a0a1a":t},qs=t=>It(Fs(t))?"#374151":"#d1d5db",io=/:root\s*\{[^}]*\}/s;function so(t,n,p){var Le;if(!n)return t;let o=p,r=null;p&&p.includes("~~")&&([o,r]=p.split("~~"));const i=`:root{${n}${o?`--bg-base:${o};--bg-surface:${o};`:""}${r?`--bg-card:${r};`:""}}`;let d=io.test(t)?t.replace(io,i):t.replace(/<style/,`<style>
${i}
</style>
<style`);const s=ue=>{var ce;return((ce=(n.match(new RegExp(`${ue}:([^;]+)`))||[])[1])==null?void 0:ce.trim())||""},x=o||s("--bg-base")||"#0a0a1a",g=s("--bg-surface")||"#111827",w=r||s("--bg-card")||"#1a2235",k=It(w)?"#e2e8f0":s("--bg-elevated")||"#1f2937",_=s("--accent")||"#4ecdc4",y=s("--accent2")||"#a29bfe",j=s("--success")||"#6bcf7f",E=s("--warning")||"#ffd93d",M=s("--danger")||"#ff6b6b",v=s("--info")||"#60a5fa",C=s("--text-primary")||"#f1f5f9",u=s("--text-secondary")||"#94a3b8",m=s("--text-muted")||"#475569",T=s("--border")||"#1f2937";(()=>{const ue=w.replace("#","");if(ue.length<6)return 0;const ce=parseInt(ue.slice(0,2),16),G=parseInt(ue.slice(2,4),16),ee=parseInt(ue.slice(4,6),16);return(ce*299+G*587+ee*114)/1e3})();let f,D,I;It(w)?(I="#374151",f="#6b7280",D="#9ca3af"):(I="#d1d5db",f="#9ca3af",D="#6b7280");const h=x.startsWith("linear-gradient")?((Le=x.match(/#[0-9a-fA-F]{6}/))==null?void 0:Le[0])||"#0a0a1a":x,$=qs(h),z=It(h)?"#6b7280":"#9ca3af",b=It(h)?"#9ca3af":"#6b7280",O=It(h)?"rgba(0,0,0,0.15)":"rgba(255,255,255,0.12)",J=`rgba(${parseInt(_.slice(1,3)||"4e",16)},${parseInt(_.slice(3,5)||"cd",16)},${parseInt(_.slice(5,7)||"c4",16)},0.45)`,Z=It(w)?"rgba(0,0,0,0.12)":"rgba(255,255,255,0.10)",ie=`rgba(${parseInt(_.slice(1,3)||"4e",16)},${parseInt(_.slice(3,5)||"cd",16)},${parseInt(_.slice(5,7)||"c4",16)},0.35)`,se={"#4ecdc4":_,"#4ECDC4":_,"#a29bfe":y,"#A29BFE":y,"#6bcf7f":j,"#6BCF7F":j,"#ffd93d":E,"#FFD93D":E,"#ff6b6b":M,"#FF6B6B":M,"#60a5fa":v,"#60A5FA":v,"#f1f5f9":I,"#94a3b8":f,"#475569":D,"#0a0a1a":h,"#0A0A1A":h,"#111827":g,"#1a2235":w,"#1A2235":w,"#1f2937":k,"#1F2937":k,"#4472C4":_,"#4472c4":_,"#ED7D31":y,"#ed7d31":y,"#70AD47":j,"#70ad47":j,"#FFC000":E,"#ffc000":E,"#C00000":M,"#c00000":M,"#5B9BD5":v,"#5b9bd5":v,"#262626":C,"#333333":C,"#333":C,"#000000":C,"#000":C,"#1a1a1a":C,"#222222":C,"#222":C,"#444444":u,"#444":u,"#555555":u,"#555":u,"#595959":u,"#666666":m,"#666":m,"#777777":m,"#777":m,"#808080":m,"#ffffff":h,"#fff":h,"#FFFFFF":h,"#f2f2f2":g,"#f9f9f9":k,"#eeeeee":k,"#eee":k,"#D9D9D9":T,"#d9d9d9":T},N=[_,y,j,E,M,v];["#878787","#976cf4","#23969a","#e65d6a","#333333","#b98327","#8087ad","#e75fa0","#3E0da9","#9b3213","#5b85d0","#4d0c2b","#d82177","#0c3b35","#7695b0","#74132a","#3e4461","#cf4219","#5b4013","#bd1f44"].forEach((ue,ce)=>{const G=N[ce%N.length];se[ue]=G,se[ue.toUpperCase()]=G,se[ue.toLowerCase()]=G});const P=[[`const COLORS = [
  '#878787','#976cf4','#23969a','#e65d6a','#333333',
  '#b98327','#8087ad','#e75fa0','#3E0da9','#9b3213',
  '#5b85d0','#4d0c2b','#d82177','#0c3b35','#7695b0',
  '#74132a','#3e4461','#cf4219','#5b4013','#bd1f44'
]`,`const COLORS=['${_}','${y}','${j}','${E}','${M}','${v}','${_}','${y}','${j}','${E}','${M}','${v}','${_}','${y}','${j}','${E}','${M}','${v}','${_}','${y}']`],["const COLORS=['#878787','#976cf4','#23969a','#e65d6a','#333333','#b98327','#8087ad','#e75fa0','#3E0da9','#9b3213','#5b85d0','#4d0c2b','#d82177','#0c3b35','#7695b0','#74132a','#3e4461','#cf4219','#5b4013','#bd1f44']",`const COLORS=['${_}','${y}','${j}','${E}','${M}','${v}','${_}','${y}','${j}','${E}','${M}','${v}','${_}','${y}','${j}','${E}','${M}','${v}','${_}','${y}']`],["'var(--accent)':'#4472C4'",`'var(--accent)':'${_}'`],["'var(--accent2)':'#ED7D31'",`'var(--accent2)':'${y}'`],["'var(--success)':'#70AD47'",`'var(--success)':'${j}'`],["'var(--warning)':'#FFC000'",`'var(--warning)':'${E}'`],["'var(--danger)':'#C00000'",`'var(--danger)':'${M}'`],["'var(--info)':'#5B9BD5'",`'var(--info)':'${v}'`],["'var(--accent)':'#4ecdc4'",`'var(--accent)':'${_}'`],["'var(--accent2)':'#a29bfe'",`'var(--accent2)':'${y}'`],["'var(--success)':'#6bcf7f'",`'var(--success)':'${j}'`],["'var(--warning)':'#ffd93d'",`'var(--warning)':'${E}'`],["'var(--danger)':'#ff6b6b'",`'var(--danger)':'${M}'`],["'var(--info)':'#60a5fa'",`'var(--info)':'${v}'`],["const UP = '#70AD47'",`const UP = '${j}'`],["const DN = '#C00000'",`const DN = '${M}'`],["const UP = '#6bcf7f'",`const UP = '${j}'`],["const DN = '#ff6b6b'",`const DN = '${M}'`],["BAR_COLOR = '#4472C4'",`BAR_COLOR = '${_}'`],["LINE_COLOR = '#FFC000'",`LINE_COLOR = '${E}'`],["LINE80 = '#C00000'",`LINE80 = '${M}'`],["BAR_COLOR = '#4ecdc4'",`BAR_COLOR = '${_}'`],["LINE_COLOR = '#ffd93d'",`LINE_COLOR = '${E}'`],["LINE80 = '#ff6b6b'",`LINE80 = '${M}'`],["{from:0,to:50,color:'#C00000'}",`{from:0,to:50,color:'${M}'}`],["{from:50,to:75,color:'#FFC000'}",`{from:50,to:75,color:'${E}'}`],["{from:75,to:100,color:'#70AD47'}",`{from:75,to:100,color:'${j}'}`],["{from:0,to:3,color:'#70AD47'}",`{from:0,to:3,color:'${j}'}`],["{from:3,to:6,color:'#FFC000'}",`{from:3,to:6,color:'${E}'}`],["{from:6,to:10,color:'#C00000'}",`{from:6,to:10,color:'${M}'}`],["ACCENT_HEX = '#4472C4'",`ACCENT_HEX = '${_}'`],["ACCENT = '#4472C4'",`ACCENT = '${_}'`],["ACCENT_HEX = '#4ecdc4'",`ACCENT_HEX = '${_}'`],["ACCENT = '#4ecdc4'",`ACCENT = '${_}'`]];for(const[ue,ce]of P)d=d.split(ue).join(ce);const Q=`<script id="theme-remap">(function(){
  const remap=${JSON.stringify(se)};
  const bgBaseVal=${JSON.stringify(x)};
  const bgCardVal=${JSON.stringify(w)};
  const bgSurfaceVal=${JSON.stringify(g)};
  const textOnBaseVal=${JSON.stringify($)};
  const textOnCardVal=${JSON.stringify(I)};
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
    const axisColorVal=${JSON.stringify(f)};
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
      if(s.background&&(s.background===${JSON.stringify("#ffffff")}||s.background===${JSON.stringify("white")}||s.background===${JSON.stringify("#fff")}))s.background=${JSON.stringify(w)};
      if(s.backgroundColor&&(s.backgroundColor===${JSON.stringify("#ffffff")}||s.backgroundColor===${JSON.stringify("white")}))s.backgroundColor=${JSON.stringify(w)};
      if(!s.color||s.color===${JSON.stringify("#000")}||s.color===${JSON.stringify("#000000")}||s.color===${JSON.stringify("black")})s.color=${JSON.stringify(I)};
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run);
  else run();
  setTimeout(run,100);
  setTimeout(run,500);
  const tooltipSel2='[class*="tooltip"],[class*="tip"],[id*="tip"],[id*="tooltip"]';
  function patchTooltipEl(el){
    const s=el.style;
    if(s.background===${JSON.stringify("#ffffff")}||s.background===${JSON.stringify("white")}||s.background===${JSON.stringify("#fff")})s.background=${JSON.stringify(w)};
    if(s.backgroundColor===${JSON.stringify("#ffffff")}||s.backgroundColor===${JSON.stringify("white")})s.backgroundColor=${JSON.stringify(w)};
    if(!s.color||s.color===${JSON.stringify("#000")}||s.color===${JSON.stringify("#000000")}||s.color===${JSON.stringify("black")})s.color=${JSON.stringify(I)};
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
})()<\/script>`,oe=`<style id="theme-override">
:root{
  --text-primary:${$};--text-on-base:${$};--text-on-card:${I};
  --text-secondary-base:${z};--text-muted-base:${b};
  --text-secondary:${z};--text-muted:${b};
  --bg-elevated:${k};--bg-hover:${It(w)?"rgba(0,0,0,0.04)":"rgba(255,255,255,0.04)"};
  --border-base:${O};--border-base-accent:${J};
  --border-card:${Z};--border-card-accent:${ie};
  --border:${Z};--border-accent:${ie};
}
body,html{background:${x} !important;color:${$} !important;}
*{color:inherit;scrollbar-width:thin;scrollbar-color:${It(h)?"rgba(0,0,0,0.15)":"rgba(255,255,255,0.12)"} transparent;}
::-webkit-scrollbar{width:3px;height:3px;}
::-webkit-scrollbar-thumb{background:${It(h)?"rgba(0,0,0,0.15)":"rgba(255,255,255,0.12)"};border-radius:3px;}
::-webkit-scrollbar-track{background:transparent;}
.card ::-webkit-scrollbar-thumb,[class*="card"] ::-webkit-scrollbar-thumb{background:${It(w)?"rgba(0,0,0,0.15)":"rgba(255,255,255,0.12)"};}
.card,[class*="card"]{scrollbar-color:${It(w)?"rgba(0,0,0,0.15)":"rgba(255,255,255,0.12)"} transparent;}
body{color:${$} !important;}
p,span,div,li,td,th,h1,h2,h3,h4,h5,h6,label,a:not([style*="color"]){color:inherit;}
.card,.chart-card,.kpi-card,.panel,.tile,[class*="card"],[class*="chart"],[class*="panel"],[class*="kpi"],[class*="tile"]{color:${I} !important;border-color:${Z};overflow:auto;}
.card *,.chart-card *,.kpi-card *,.panel *,.tile *,[class*="card"] *,[class*="chart"] *,[class*="panel"] *,[class*="kpi"] *,[class*="tile"] *{color:${I};}
.card .gauge-val,.card [class*="val"],[class*="card"] .gauge-val,[class*="card"] [class*="val"]{color:${I} !important;}
svg text{fill:${z};}
svg text[font-weight="700"],svg text[font-weight="bold"],svg text[class*="title"],svg text[class*="value"],svg text[class*="label"]{fill:${$};}
[class*="card"] svg text[font-weight="700"],[class*="card"] svg text[font-weight="bold"],[class*="chart"] svg text[font-weight="700"],[class*="chart"] svg text[font-weight="bold"]{fill:${I} !important;}
[class*="card"] svg text,[class*="chart"] svg text,[class*="panel"] svg text{fill:${f};}
.tooltip,.tip,.chart-tooltip,.echarts-tooltip,[class*="tooltip"],[class*="tip-"],[id*="tip"],[id*="tooltip"]{background:${w} !important;color:${I} !important;border-color:${T} !important;box-shadow:0 4px 16px rgba(0,0,0,0.4) !important;}
.tooltip b,.tip b,.chart-tooltip b,[class*="tooltip"] b{color:inherit !important;}
@keyframes __fadeUp{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:translateY(0)}}
@keyframes __fadeIn{from{opacity:0}to{opacity:1}}
@keyframes __scaleIn{from{opacity:0;transform:scale(0.92)}to{opacity:1;transform:scale(1)}}
@keyframes __slideLeft{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:translateX(0)}}
body>*:not(script):not(style){animation:__fadeIn 0.4s ease both;}
.card,.chart-wrap,.section,.panel,.tile,.node,.bubble,.bar,.ring,.slice,.wave{animation:__fadeUp 0.5s ease both;}
svg{animation:__scaleIn 0.5s ease both;}
</style>`;return d=d.replace("</head>",oe+Q+"</head>"),d}const Os=`<script id="html-edit-listener">(function(){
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
})()<\/script>`,Ws=[{emoji:"📊",label:"Sales Dashboard",desc:"Multi-chart analytics with filters and drill-down",prompt:"HTML: executive sales dashboard with a grouped bar chart comparing 6 months of revenue across 3 regions, 4 KPI cards (total revenue, YoY growth %, avg deal size, conversion rate) each with sparkline trends and delta indicators, a sortable top-10 products table, and a toggle to switch between monthly/quarterly views. Dark theme, animated transitions."},{emoji:"📋",label:"Sprint Board",desc:"Kanban with burndown chart and team workload",prompt:"HTML: sprint management board with a 4-column kanban (Backlog, In Progress, Review, Done) containing 12 task cards with priority badges, assignee avatars and story point labels, a burndown line chart comparing ideal vs actual story points over a 2-week sprint, a team workload horizontal bar chart showing capacity vs assigned points for 5 members, and a summary row with total points completed, remaining, and sprint velocity. Dark theme with drag-style card hover effects and animations."}];function Vs({visible:t}){const{styles:n,cx:p}=Es(),o=Ca(),{eid:r}=Mt(),{t:i}=Ze(),[d,s]=a.useState([]),[x,g]=a.useState(""),[w,k]=a.useState(!1),[_,y]=a.useState(0);a.useEffect(()=>{if(!w){y(0);return}y(0);const l=setInterval(()=>y(c=>c+1),1e3);return()=>clearInterval(l)},[w]);const[j,E]=a.useState("claude-sonnet-4.6"),[M,v]=a.useState(""),[C,u]=a.useState(""),m=a.useRef(""),T=a.useRef({id:null,html:""}),f=l=>{m.current=l,u(l)},[D,I]=a.useState(()=>Bs()),[h,$]=a.useState(""),[z,b]=a.useState(()=>Ls()),[O,J]=a.useState(()=>_n()),[Z,ie]=a.useState(""),[se,N]=a.useState(!1),[B,P]=a.useState(!1),[Q,oe]=a.useState(!1),[Le,ue]=a.useState(0),[ce,G]=a.useState(!1),[ee,le]=a.useState(()=>localStorage.getItem("lumina_sid")||null),[de,we]=a.useState([]),[me,be]=a.useState(()=>{try{const l=localStorage.getItem("lumina_pages");return l?JSON.parse(l).map(A=>({...A,html:A.html||""})):[]}catch(l){return console.error("[Lumina] failed to load pages:",l),[]}}),[ae,je]=a.useState(null),[L,K]=a.useState(!0),[Y,fe]=a.useState(null),[De,Re]=a.useState(null),[ye,$e]=a.useState(!1),[Ae,Oe]=a.useState(null),[Ue,Xe]=a.useState(null),Qe=a.useRef(null),[nt,dt]=a.useState(0),[He,Ke]=a.useState(null),[ft,_t]=a.useState(""),pt=a.useRef(null),st=a.useRef(null);a.useEffect(()=>{try{me.length>0&&localStorage.setItem("lumina_pages",JSON.stringify(me.map(({id:l,title:c,raw:A})=>({id:l,title:c,raw:A||""}))))}catch{}},[me]),a.useEffect(()=>{ee?localStorage.setItem("lumina_sid",ee):localStorage.removeItem("lumina_sid")},[ee]),a.useEffect(()=>{if(me.length===0)return;const l=lt();be(c=>c.map(A=>A.html?A:{...A,html:A.raw?so(A.raw,l,""):""}))},[]),a.useEffect(()=>{var V;const l=m.current||"",c=De&&((V=me.find(W=>W.id===De))==null?void 0:V.raw)||"",A=de.map(W=>W.question+W.answer).join(""),q=x.length+l.length+c.length+A.length;dt(q?Math.ceil(q/4):0)},[x,De,ae,de.length]),a.useEffect(()=>{var c,A;if(!C)return;const l=lt();v(Ge(C,l,Z,ce)),ce||((A=(c=pt.current)==null?void 0:c.contentWindow)==null||A.postMessage({type:"html-edit-cancel"},"*"),Ke(null))},[ce]),a.useEffect(()=>{const l=c=>{!c.data||c.data.type!=="html-edit-select"||(Ke(c.data),_t(c.data.text))};return window.addEventListener("message",l),()=>window.removeEventListener("message",l)},[]);const zt=()=>{var l,c;if(!(!He||!pt.current)){(l=pt.current.contentWindow)==null||l.postMessage({type:"html-edit-apply",path:He.path,text:ft},"*");try{const q=new DOMParser().parseFromString(m.current,"text/html"),V=q.body.querySelector(He.path);if(V){V.innerText=ft;const W=new XMLSerializer,xe=(((c=m.current.match(/^<!DOCTYPE[^>]*>/i))==null?void 0:c[0])||"<!DOCTYPE html>")+`
`+q.documentElement.outerHTML;m.current=xe,u(xe);const pe=lt(),ke=Ge(xe,pe,Z,!0);v(ke),ue(S=>S+1),ae&&be(S=>S.map(H=>H.id===ae?{...H,raw:xe,html:Ge(xe,pe,Z,ce)}:H))}else console.warn("[HtmlStudio] applyEdit: element not found for path:",He.path)}catch(A){console.error("[HtmlStudio] applyEdit error:",A)}Ke(null)}},bt=()=>{var l,c;(c=(l=pt.current)==null?void 0:l.contentWindow)==null||c.postMessage({type:"html-edit-cancel"},"*"),Ke(null)},Ge=a.useCallback((l,c,A,q)=>{const V=so(l,c,A);return q?V.replace("</head>",Os+"</head>"):V},[]);a.useCallback((l,c,A)=>Ge(l,c,A,ce),[ce,Ge]);const lt=a.useCallback((l=D)=>{if(l==="ai-palette")return z;if(l.startsWith("saved:")){const c=parseInt(l.split(":")[1],10),A=O.find(q=>q.ts===c);return A?A.vars:z}return(Un.find(c=>c.key===l)||Un[0]).vars},[D,z,O]),Ye=(l,c)=>{c.preventDefault(),navigator.clipboard.writeText(l)},kt=[...Un.map(l=>{if(!l.vars)return{value:l.key,label:e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:5},children:[e.jsx("span",{style:{fontSize:13},children:"🎨"}),e.jsxs("span",{style:{fontSize:11,opacity:.7},children:[l.label,h?` · ${h}`:""]}),z&&e.jsx("span",{style:{marginLeft:"auto",fontSize:11,cursor:"pointer",opacity:.5},onClick:pe=>{pe.stopPropagation();const ke=_e=>{var re;return((re=(z.match(new RegExp(`${_e}:([^;]+)`))||[])[1])==null?void 0:re.trim())||""},S=ke("--bg-card")||ke("--bg-surface")||"#1a1a2e";ke("--accent");const H=(S.match(/#[0-9a-fA-F]{6}/)||["#1a1a2e"])[0],F=parseInt(H.slice(1,3),16),U=parseInt(H.slice(3,5),16),X=parseInt(H.slice(5,7),16),he=(F*299+U*587+X*114)/1e3>128?"Light":"Dark",Te=(()=>{const _e=Math.min(F,U,X),re=Math.max(F,U,X);if(re===_e)return 0;let ze;return re===F?ze=(U-X)/(re-_e):re===U?ze=2+(X-F)/(re-_e):ze=4+(F-U)/(re-_e),ze*=60,ze<0?ze+360:ze})(),Se=Te<15?"Crimson":Te<35?"Amber":Te<55?"Gold":Te<80?"Lime":Te<150?"Emerald":Te<190?"Teal":Te<230?"Azure":Te<270?"Indigo":Te<310?"Violet":Te<340?"Rose":"Crimson",Ne=`${he} ${Se}`;let Ee=Ne;tt.confirm({title:"Save Palette",content:e.jsx(it,{defaultValue:Ne,placeholder:"Palette name",onChange:_e=>{Ee=_e.target.value}}),okText:"Save",onOk:()=>{Ee.trim()&&(Rs(Ee.trim(),z)?J(_n()):ve.warning(`最多收藏 ${Bo} 个主题`))}})},children:"⭐"})]})};const c=pe=>{var ke;return((ke=(l.vars.match(new RegExp(`${pe}:([^;]+)`))||[])[1])==null?void 0:ke.trim())||""},A=[l.accent,c("--accent2"),c("--success"),c("--warning"),c("--danger"),c("--info")],q=c("--bg-base")||"#0a0a1a",V=c("--bg-card")||"#1a2235",W=c("--text-on-base")||c("--text-primary")||"#f1f5f9",ge=c("--text-on-card")||"#d1d5db",xe=c("--border")||"#1f2937";return{value:l.key,label:e.jsx(Ce,{title:l.labelCN?`${l.label} / ${l.labelCN}`:l.label,mouseEnterDelay:3,placement:"right",children:e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:5},children:[e.jsx("span",{style:{display:"flex",gap:2,flexShrink:0},children:A.map((pe,ke)=>e.jsx("span",{style:{width:10,height:10,borderRadius:2,background:pe,display:"inline-block",flexShrink:0,cursor:"pointer"},onContextMenu:S=>Ye(pe,S)},ke))}),e.jsx("span",{style:{width:1,height:12,background:"rgba(128,128,128,0.3)",flexShrink:0}}),e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:2,flexShrink:0},children:[e.jsx("span",{style:{width:14,height:10,borderRadius:2,background:q,display:"inline-block",border:"1px solid rgba(128,128,128,0.3)",cursor:"pointer"},onContextMenu:pe=>Ye(q,pe)}),e.jsx("span",{style:{width:6,height:6,borderRadius:1,background:xe,display:"inline-block",cursor:"pointer"},onContextMenu:pe=>Ye(xe,pe)}),e.jsx("span",{style:{width:6,height:6,borderRadius:1,background:W,display:"inline-block",cursor:"pointer"},onContextMenu:pe=>Ye(W,pe)})]}),e.jsx("span",{style:{width:1,height:12,background:"rgba(128,128,128,0.3)",flexShrink:0}}),e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:2,flexShrink:0},children:[e.jsx("span",{style:{width:14,height:10,borderRadius:2,background:V,display:"inline-block",border:"1px solid rgba(128,128,128,0.3)",cursor:"pointer"},onContextMenu:pe=>Ye(V,pe)}),e.jsx("span",{style:{width:6,height:6,borderRadius:1,background:ge,display:"inline-block",cursor:"pointer"},onContextMenu:pe=>Ye(ge,pe)})]}),e.jsx("span",{style:{fontSize:11,opacity:.7,marginLeft:2},children:l.label})]})})}}),{value:"_dir_title",label:e.jsxs("span",{style:{display:"flex",flexDirection:"column",gap:4,margin:"-4px 0"},children:[e.jsx("span",{style:{width:"100%",height:1,background:o.colorBorderSecondary}}),e.jsx("span",{style:{fontSize:11,fontWeight:600,letterSpacing:.5,color:o.colorTextSecondary},children:"Ask AI for a new palette"})]}),disabled:!0},...[fa.slice(0,2),...Array.from({length:Math.ceil((fa.length-2)/3)},(c,A)=>fa.slice(2+A*3,2+A*3+3))].map((c,A)=>({value:`ai-row:${A}`,disabled:!0,label:e.jsx("span",{style:{display:"flex",gap:4,margin:"-4px 0"},children:c.map((q,V)=>e.jsx(Ce,{title:`${q.label} / ${q.labelCN}`,mouseEnterDelay:3,children:e.jsxs("span",{onClick:W=>{W.stopPropagation(),w||(g(q.prompt),$(q.label),D!=="ai-palette"&&!D.startsWith("saved:")&&(I("ai-palette"),Sn("ai-palette")))},style:{flex:1,cursor:"pointer",padding:"3px 6px",borderRadius:6,fontSize:10,display:"flex",alignItems:"center",justifyContent:"center",gap:4,background:o.colorFillQuaternary,border:`1px solid ${o.colorBorderSecondary}`,whiteSpace:"nowrap",color:o.colorTextSecondary},onMouseEnter:W=>{W.currentTarget.style.background="rgba(102,126,234,0.15)",W.currentTarget.style.borderColor="rgba(102,126,234,0.3)"},onMouseLeave:W=>{W.currentTarget.style.background=o.colorFillQuaternary,W.currentTarget.style.borderColor=o.colorBorderSecondary},children:[e.jsx("span",{style:{width:14,height:8,borderRadius:2,background:q.color,display:"inline-block",border:"1px solid rgba(128,128,128,0.2)",flexShrink:0,cursor:"pointer"},onContextMenu:W=>Ye(q.color,W)}),q.label]})},V))})})),...O.length?[{value:"_saved_title",label:e.jsxs("span",{style:{display:"flex",flexDirection:"column",gap:4,margin:"-4px 0"},children:[e.jsx("span",{style:{width:"100%",height:1,background:o.colorBorderSecondary}}),e.jsx("span",{style:{fontSize:11,fontWeight:600,letterSpacing:.5,color:o.colorTextSecondary},children:"Saved palettes"})]}),disabled:!0},...O.map(l=>{const c=pe=>{var ke;return((ke=(l.vars.match(new RegExp(`${pe}:([^;]+)`))||[])[1])==null?void 0:ke.trim())||""},A=[c("--accent")||"#888",c("--accent2")||"#666",c("--success")||"#6bcf7f",c("--warning")||"#ffd93d",c("--danger")||"#ff6b6b",c("--info")||"#60a5fa"],q=c("--bg-base")||"#0a0a1a",V=c("--bg-card")||"#1a2235",W=c("--text-on-base")||c("--text-primary")||"#f1f5f9",ge=c("--text-on-card")||"#d1d5db",xe=c("--border")||"#1f2937";return{value:`saved:${l.ts}`,label:e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:5},children:[e.jsx("span",{style:{display:"flex",gap:2,flexShrink:0},children:A.map((pe,ke)=>e.jsx("span",{style:{width:10,height:10,borderRadius:2,background:pe,display:"inline-block",flexShrink:0,cursor:"pointer"},onContextMenu:S=>Ye(pe,S)},ke))}),e.jsx("span",{style:{width:1,height:12,background:"rgba(128,128,128,0.3)",flexShrink:0}}),e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:2,flexShrink:0},children:[e.jsx("span",{style:{width:14,height:10,borderRadius:2,background:q,display:"inline-block",border:"1px solid rgba(128,128,128,0.3)",cursor:"pointer"},onContextMenu:pe=>Ye(q,pe)}),e.jsx("span",{style:{width:6,height:6,borderRadius:1,background:xe,display:"inline-block",cursor:"pointer"},onContextMenu:pe=>Ye(xe,pe)}),e.jsx("span",{style:{width:6,height:6,borderRadius:1,background:W,display:"inline-block",cursor:"pointer"},onContextMenu:pe=>Ye(W,pe)})]}),e.jsx("span",{style:{width:1,height:12,background:"rgba(128,128,128,0.3)",flexShrink:0}}),e.jsxs("span",{style:{display:"flex",alignItems:"center",gap:2,flexShrink:0},children:[e.jsx("span",{style:{width:14,height:10,borderRadius:2,background:V,display:"inline-block",border:"1px solid rgba(128,128,128,0.3)",cursor:"pointer"},onContextMenu:pe=>Ye(V,pe)}),e.jsx("span",{style:{width:6,height:6,borderRadius:1,background:ge,display:"inline-block",cursor:"pointer"},onContextMenu:pe=>Ye(ge,pe)})]}),e.jsxs("span",{style:{fontSize:11,opacity:.7,marginLeft:2},children:["⭐ ",l.name]}),e.jsx("span",{className:"saved-pal-delete",style:{fontSize:9,opacity:.35,marginLeft:"auto",cursor:"pointer"},onClick:pe=>{pe.stopPropagation(),tt.confirm({title:"Delete palette",content:`Remove "${l.name}"?`,okText:"Delete",okType:"danger",onOk:()=>{Ds(l.ts),J(_n())}})},children:"✕"})]})}})]:[]],ne=a.useRef(0),Me=a.useRef(null),We=a.useRef(null),qe=a.useRef(ee);a.useEffect(()=>{qe.current=ee},[ee]);const[Je,mt]=a.useState(38),ct=a.useRef(!1),ut=a.useRef(null),wt=a.useRef(null),yt=a.useRef(null),jt=a.useRef(0);a.useEffect(()=>{var l;(l=wt.current)==null||l.scrollIntoView({behavior:"smooth"})},[d]),a.useEffect(()=>{t&&yt.current&&(yt.current.scrollTop=jt.current)},[t]);const St=a.useCallback(()=>{ct.current=!0,document.body.style.cursor="col-resize",document.body.style.userSelect="none";const l=document.createElement("div");l.id="__resize-mask__",l.style.cssText="position:fixed;inset:0;z-index:9999;cursor:col-resize;",document.body.appendChild(l)},[]);a.useEffect(()=>{const l=A=>{if(!ct.current||!ut.current)return;const q=ut.current.getBoundingClientRect(),V=(A.clientX-q.left)/q.width*100;mt(Math.min(Math.max(V,25),50))},c=()=>{var A;ct.current=!1,document.body.style.cursor="",document.body.style.userSelect="",(A=document.getElementById("__resize-mask__"))==null||A.remove()};return window.addEventListener("mousemove",l),window.addEventListener("mouseup",c),()=>{window.removeEventListener("mousemove",l),window.removeEventListener("mouseup",c)}},[]);const At=/\n?⚙️\s*`([A-Za-z]+)\s+(\d+)\.html`(?:\s*×(\d+))?\n?/g,vt=/\n?⚙️\s*`([^`]+?)`(?:\s*×(\d+))?\n?/g,Fe=/\n?<!-- TOOL:(tool_call|tool_call_update):(.+?)(?:\s*×(\d+))? -->\n?/g,Nt=l=>{let c=Hs(l);c=c.replace("#HTML_FILE_READY","").trim(),c=c.replace(Fe,(S,H,F,U)=>{if(H==="tool_call"){const X=U?` ×${U}`:"";return`
⚙️ \`${F}\`${X}
`}return""});const A=[];let q=0;const V={};let W;for(;(W=At.exec(c))!==null;){W.index>q&&A.push(c.slice(q,W.index));const S=W[1]+"_"+W[2],H=W[3]?parseInt(W[3]):1,F=me.find(Te=>String(Te.id)===W[2]),U=(F==null?void 0:F.title)||"page",X=me.findIndex(Te=>String(Te.id)===W[2]),te=W[1],he={Creating:"📄",Reading:"📖",Writing:"✍️",Editing:"✏️"};if(!V[S]||H>=V[S]){V[S]=H;const Te=A.findIndex(Se=>typeof Se=="object"&&Se._key===S);Te>=0&&A.splice(Te,1),A.push({action:te,name:U,icon:he[te]||"⚙️",index:X>=0?X+1:null,count:H,_key:S})}q=W.index+W[0].length}q<c.length&&A.push(c.slice(q));const ge=[],xe={};A.forEach(S=>{if(typeof S!="string"){ge.push(S);return}let H=0,F;for(vt.lastIndex=0;(F=vt.exec(S))!==null;){F.index>H&&ge.push(S.slice(H,F.index));const U=F[1],X=F[2]?parseInt(F[2]):1;if(!xe[U]||X>=xe[U]){xe[U]=X;const te=ge.findIndex(he=>typeof he=="object"&&he._key===U);te>=0&&ge.splice(te,1),ge.push({action:U,name:"",icon:"⚙️",index:null,generic:!0,count:X,_key:U})}H=F.index+F[0].length}H<S.length&&ge.push(S.slice(H))});const pe=ge.filter(S=>typeof S=="string").join("").trim(),ke=ge.filter(S=>typeof S=="object");return{textOnly:pe,tools:ke}},en=a.useCallback(async l=>{try{const c=await fetch(`/solu/tools/vizcraft/file?page_id=${l}&t=${Date.now()}`);if(!c.ok)return;const A=await c.json();if(!A.html)return;let q=lt();const V=A.html,W=ro(V);W&&(q=W,b(W),ao(W),oo(W),D!=="ai-palette"&&(I("ai-palette"),Sn("ai-palette")));const ge=Number(l)||l;f(V),T.current={id:String(l),html:V},v(Ge(V,q,Z,ce)),ue(xe=>xe+1),be(xe=>{const ke=xe.find(S=>S.id===ge)?xe.map(S=>S.id===ge?{...S,html:Ge(V,q,Z,ce),raw:V}:S):[...xe,{id:ge,title:Pt(V)||`Page ${++ne.current}`,html:Ge(V,q,Z,ce),raw:V}];return(D==="ai-palette"||D.startsWith("saved:"))&&q?ke.map(S=>S.id===ge?S:{...S,html:Ge(S.raw||S.html,q,Z,ce)}):ke}),je(ge)}catch(c){console.warn("fetchHtmlFile failed:",c)}},[D,z,Z,ce,Ge]),tn=async l=>{if(!l.trim()||w)return;const c=Ae?me.find(q=>q.id===Ae):null;Oe(null),g("");const A=De?me.find(q=>q.id===De):null;Re(null),$e(!1),We.current=null,k(!0),s(q=>[...q,{role:"user",content:c?`✏️ Editing "${c.title}": ${l}`:l,ref:A?{title:A.title,id:A.id}:null},{role:"ai",content:"",loading:!0}]);try{let q=qe.current;if(!q){const Ne=await Cn({eid:r});Ne.code===200&&(q=Ne.data,le(q),qe.current=q)}const V=ae||Date.now();We.current=String(V);const W=m.current||"",ge=String(V);(T.current.id!==ge||T.current.html!==W)&&(await fetch("/solu/tools/vizcraft/file",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({page_id:ge,html:W})}),T.current={id:ge,html:W});const xe=`/tmp/lumina_studio/${V}.html`,pe=m.current||"",ke=me.find(Ne=>Ne.id===V),S=(ke==null?void 0:ke.title)||"",H=De?me.find(Ne=>Ne.id===De):null,F=H?`
Reference page title: ${H.title||""}
Reference HTML:
${H.raw||H.html}
`:"",U=Un.find(Ne=>Ne.key===D),X=U!=null&&U.colorDirection?`
Color direction: ${U.colorDirection}`:"",te=/theme|palette|color|style|light|dark|amber|cyan|lavender|ocean|forest|cosmic|rosé|rose/i.test(l)?`
IMPORTANT: When changing theme, you MUST update ALL :root CSS variables together as a complete set — ALL backgrounds (--bg-base, --bg-surface, --bg-card, --bg-elevated, --bg-hover), ALL text colors (--text-on-base, --text-on-card, --text-primary, --text-secondary, --text-muted, --text-secondary-base, --text-muted-base), ALL border colors (--border-base, --border-card, --border), and ALL accent colors. Every variable must harmonize. Do NOT only change --bg-base while leaving --bg-card/--bg-surface unchanged. Light themes need light backgrounds + dark text; dark themes need dark backgrounds + light text.`:"",he=pe?`HTML file: ${xe}${S?`
Page title: ${S}`:""}${X}${te}${F}
Current HTML:
${pe}

User request: ${l}`:`HTML file: ${xe}${X}${te}${F}
User request: ${l}`,Te=[...de,{question:he,answer:"",status:1,id:""}];let Se="";await Er("vizcraft",{eid:r,sessionId:q,chatHistory:Te,llm:j,agent:"@vizcraft"},(Ne,Ee)=>{Se=Ee,s(_e=>{const re=[..._e];return re[re.length-1]={role:"ai",content:Ee,loading:!1},re})}),await en(String(V)),we(Ne=>[...Ne,{question:he,answer:Se,status:1,id:""}])}catch(q){s(V=>{const W=[...V];return W[W.length-1]={role:"ai",content:`Error: ${q.message}`,loading:!1},W})}finally{k(!1)}},Et=()=>{s([]),v(""),f(""),le(null),we([]),oe(!1),je(null)},Yt=()=>{const l=Date.now();ne.current+=1;const c=`Page ${ne.current}`;be(A=>[...A,{id:l,title:c,html:"",raw:""}]),je(l),f(""),v(""),le(null),qe.current=null,s([]),we([]),oe(!1),G(!1),Ke(null),Oe(null)},Pt=l=>{const c=W=>W.replace(/<[^>]+>/g,"").replace(/[\u{1F300}-\u{1FFFF}\u{2600}-\u{26FF}\u{2700}-\u{27BF}]/gu,"").trim(),A=l.match(/<title[^>]*>([\s\S]*?)<\/title>/i);if(A){const W=c(A[1]);if(W&&W.toLowerCase()!=="untitled"&&W.length>1)return W}const q=l.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);if(q){const W=c(q[1]);if(W&&W.length>1)return W}const V=l.match(/<h2[^>]*>([\s\S]*?)<\/h2>/i);if(V){const W=c(V[1]);if(W&&W.length>1)return W}return null},Wt=l=>{M&&ae&&be(c=>c.map(A=>A.id===ae?{...A,html:M,raw:C}:A)),v(l.html),f(l.raw||l.html),je(l.id),oe(!1)},Xt=(l,c)=>{l.stopPropagation();const A=me.find(q=>q.id===c);tt.confirm({title:i("genAi.lumina.deletePage"),content:i("genAi.lumina.deletePageConfirm",{title:(A==null?void 0:A.title)||i("genAi.lumina.thisPage")}),okText:i("genAi.delete"),okButtonProps:{danger:!0},onOk:()=>{Ae===c&&Oe(null),De===c&&Re(null),be(q=>{const V=q.filter(W=>W.id!==c);if(ae===c){const W=V[V.length-1];W?(v(W.html),f(W.raw||W.html),je(W.id)):(v(""),f(""),je(null))}return V})}})},Kt=l=>{var q;const c=(q=l.target.files)==null?void 0:q[0];if(!c)return;const A=new FileReader;A.onload=V=>{try{const ge=V.target.result.match(/const PAGES = (\[\s*\{[\s\S]*?\}\s*\]);/);if(!ge){alert(i("genAi.lumina.invalidFile"));return}const xe=JSON.parse(ge[1]);if(!Array.isArray(xe)||xe.length===0){alert(i("genAi.lumina.noPagesFound"));return}const pe=xe[0].html.replace(/<script id="html-edit-listener">[\s\S]*?<\/script>/,""),ke=ro(pe);ke&&(b(ke),ao(ke),oo(ke),I("ai-palette"),Sn("ai-palette"));const S=xe.map((H,F)=>{ne.current+=1;const U=H.html.replace(/<script id="html-edit-listener">[\s\S]*?<\/script>/,"");return{id:Date.now()+F,title:H.title||`Page ${ne.current}`,raw:U,html:Ge(U,ke||"",Z,!1)}});if(me.length>0){const H=tt.confirm({title:i("genAi.lumina.importPages"),content:i("genAi.lumina.importMergePrompt"),okText:i("genAi.lumina.replace"),okButtonProps:{danger:!0},cancelText:i("genAi.cancel"),footer:(F,{OkBtn:U,CancelBtn:X})=>e.jsxs(e.Fragment,{children:[e.jsx(X,{}),e.jsx(Be,{onClick:()=>{be(he=>[...he,...S]);const te=S[S.length-1];v(te.html),f(te.raw),je(te.id),H.destroy()},children:i("genAi.lumina.merge")}),e.jsx(U,{})]}),onOk:()=>{be(S);const F=S[S.length-1];v(F.html),f(F.raw),je(F.id)}})}else{be(S);const H=S[S.length-1];v(H.html),f(H.raw),je(H.id)}}catch(W){alert(i("genAi.lumina.parseFailed",{error:W.message}))}},A.readAsText(c),l.target.value=""},ht=()=>{if(me.length===0)return;const l=me[0]&&me[0].title||"vizcraft-demo";let c=l;tt.confirm({title:"Download Demo",content:e.jsx(it,{defaultValue:l,placeholder:"File name",onChange:A=>{c=A.target.value},addonAfter:".html"}),okText:"Download",onOk:()=>{const A=(c.trim()||l).replace(/\.html$/i,""),q=JSON.stringify(me.map(pe=>({title:pe.title,html:pe.html.replace(/<script id="html-edit-listener">[\s\S]*?<\/script>/,"")}))).replace(/<\/script>/gi,"<\\/script>"),V=`<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>${A}</title>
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
const PAGES = ${q};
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
    document.getElementById('fs-btn').textContent='✖ Exit Fullscreen';
  } else {
    document.exitFullscreen();
    document.body.classList.remove('fullscreen');
    document.getElementById('fs-btn').textContent='⛶ Fullscreen';
  }
}
document.addEventListener('fullscreenchange',()=>{
  if(!document.fullscreenElement){
    document.body.classList.remove('fullscreen');
    document.getElementById('fs-btn').textContent='⛶ Fullscreen';
  }
});
document.addEventListener('keydown',handleKey);
function handleKey(e){
  if(e.key==='ArrowLeft')go(-1);
  if(e.key==='ArrowRight')go(1);
  if(e.key==='F11'||e.key==='f'){e.preventDefault();toggleFullscreen();}
  if(e.key==='Escape'&&document.body.classList.contains('fullscreen')){
    document.body.classList.remove('fullscreen');
    document.getElementById('fs-btn').textContent='⛶ Fullscreen';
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
</html>`,W=new Blob([V],{type:"text/html"}),ge=URL.createObjectURL(W),xe=document.createElement("a");xe.href=ge,xe.download=A+".html",xe.click(),URL.revokeObjectURL(ge)}})},Jt=se?"0%":`${Je}%`,Qt=se?"100%":`${100-Je}%`;return e.jsxs("div",{className:B?n.pageFull:n.page,children:[e.jsx("style",{children:`.ant-select-selection-item .saved-pal-delete{display:none}.lumina-theme-dropdown .rc-virtual-list-holder{scrollbar-width:thin;scrollbar-color:${o.colorBorder} transparent}.lumina-theme-dropdown .rc-virtual-list-holder::-webkit-scrollbar{width:3px}.lumina-theme-dropdown .rc-virtual-list-holder::-webkit-scrollbar-thumb{background:${o.colorBorder};border-radius:3px}.lumina-theme-dropdown .rc-virtual-list-holder::-webkit-scrollbar-track{background:transparent}`}),e.jsxs("div",{className:n.header,children:[e.jsxs("div",{className:n.headerTitle,children:[e.jsx("span",{children:i("genAi.lumina.title")}),e.jsx("span",{className:n.headerBadge,children:"AI"})]}),e.jsx(Ct,{type:"vertical",style:{height:20,margin:"0 4px"}}),e.jsx("span",{style:{fontSize:11,color:o.colorTextQuaternary},children:d.length>0?i("genAi.lumina.turnCount",{count:Math.ceil(d.length/2)}):i("genAi.lumina.newSession")}),e.jsxs("div",{className:n.headerRight,children:[e.jsx(Ie,{value:j,onChange:E,size:"small",style:{width:160},options:wo,variant:"borderless"}),e.jsx(Ct,{type:"vertical",style:{height:16,margin:"0 2px"}}),e.jsx(Ie,{value:D,size:"small",style:{width:280},variant:"borderless",popupMatchSelectWidth:!1,listHeight:400,classNames:{popup:{root:"lumina-theme-dropdown"}},onChange:l=>{if(l.startsWith("saved:")){const A=parseInt(l.split(":")[1],10),q=O.find(V=>V.ts===A);if(q){I(l),Sn(l);const V=q.vars;be(W=>{const ge=W.map(xe=>({...xe,html:Ge(xe.raw||xe.html,V,Z,ce)}));if(C)v(Ge(C,V,Z,ce));else if(ae){const xe=ge.find(pe=>pe.id===ae);xe&&v(xe.html)}return ge})}return}I(l),Sn(l);const c=lt(l);be(A=>{const q=A.map(V=>({...V,html:Ge(V.raw||V.html,c,Z,ce)}));if(C)v(Ge(C,c,Z,ce));else if(ae){const V=q.find(W=>W.id===ae);V&&v(V.html)}return q})},options:kt}),e.jsx(Be,{size:"small",type:"text",className:n.btnHeaderIcon,icon:e.jsx(er,{}),onClick:()=>N(l=>!l)}),e.jsx(Be,{size:"small",type:"text",className:n.btnHeaderIcon,icon:B?e.jsx(tr,{}):e.jsx(nr,{}),onClick:()=>P(l=>!l)})]})]}),e.jsxs("div",{className:n.body,ref:ut,children:[!se&&e.jsxs("div",{className:n.chatPanel,style:{width:Jt},children:[e.jsxs("div",{className:n.chatPanelHeader,children:[e.jsx("span",{children:i("genAi.lumina.conversation")}),nt>0&&(()=>{const l=vo(j),c=(nt/l*100).toFixed(1),A=c>80?"#ff6b6b":c>50?"#ffd93d":"#8b949e";return e.jsxs("span",{style:{marginLeft:"auto",fontSize:10,color:A,opacity:.9},children:["~",nt>1e3?`${(nt/1e3).toFixed(1)}k`:nt," / ",l>1e3?`${(l/1e3).toFixed(0)}k`:l," (",c,"%)"]})})()]}),e.jsxs("div",{className:n.chatMessages,ref:yt,onScroll:()=>{var l;jt.current=((l=yt.current)==null?void 0:l.scrollTop)||0},children:[d.length===0?e.jsxs("div",{className:n.emptyState,children:[e.jsx(va,{className:n.emptyIcon}),e.jsx("p",{className:n.emptyTitle,children:i("genAi.lumina.startCreating")}),e.jsx("p",{className:n.emptyDesc,children:i("genAi.lumina.startCreatingDesc")})]}):d.map((l,c)=>{if(l.role==="user")return e.jsxs("div",{className:n.userRow,children:[e.jsxs("div",{style:{display:"flex",flexDirection:"column",alignItems:"flex-end",gap:4,maxWidth:"82%"},children:[l.ref&&e.jsxs("span",{style:{fontSize:10,color:"#a5b4fc",background:"rgba(102,126,234,0.1)",padding:"2px 8px",borderRadius:6},children:["📎 ref: ",l.ref.title," ",e.jsxs("span",{style:{opacity:.5},children:["#",String(l.ref.id).slice(-4)]})]}),e.jsx("div",{className:n.userBubble,children:l.content})]}),e.jsx("div",{className:p(n.avatar,n.userAvatar),children:e.jsx(bo,{})})]},c);if(l.loading)return e.jsxs("div",{className:n.aiRow,children:[e.jsx("div",{className:p(n.avatar,n.aiAvatar),children:e.jsx(Qn,{})}),e.jsxs("div",{className:n.loadingBubble,children:[e.jsxs("div",{className:n.loadingDots,children:[e.jsx("span",{}),e.jsx("span",{}),e.jsx("span",{})]}),e.jsx("span",{children:"Generating..."}),e.jsxs("span",{style:{fontSize:11,opacity:.5,marginLeft:4},children:[_,"s"]})]})]},c);const{textOnly:A,tools:q}=Nt(l.content),V=w&&c===d.length-1;return e.jsxs("div",{className:n.aiRow,children:[e.jsx("div",{className:p(n.avatar,n.aiAvatar),children:e.jsx(Qn,{})}),e.jsxs("div",{style:{display:"flex",flexDirection:"column",gap:8,maxWidth:"88%"},children:[q.length>0&&e.jsx("div",{style:{display:"flex",flexWrap:"wrap",gap:6},children:q.map((W,ge)=>e.jsxs("span",{style:{display:"inline-flex",alignItems:"center",gap:5,background:W.generic?"rgba(148,163,184,0.1)":W.action==="Creating"?"rgba(78,205,196,0.1)":"rgba(162,155,254,0.1)",border:`1px solid ${W.generic?"rgba(148,163,184,0.2)":W.action==="Creating"?"rgba(78,205,196,0.25)":"rgba(162,155,254,0.25)"}`,borderRadius:8,padding:"4px 10px",fontSize:12,color:W.generic?"#94a3b8":W.action==="Creating"?"#4ecdc4":"#a29bfe"},children:[e.jsx("span",{children:W.icon}),e.jsx("span",{style:{opacity:.7},children:W.action}),W.name&&e.jsx("span",{style:{fontWeight:600},children:W.name}),W.index!=null&&e.jsxs("span",{style:{opacity:.45,fontSize:11},children:["#",W.index]}),!W.generic&&e.jsx("span",{style:{opacity:.45,fontSize:11},children:"(page)"}),W.count>1&&e.jsxs("span",{style:{fontWeight:700,fontSize:11,opacity:.85},children:["×",W.count]})]},ge))}),A&&e.jsx("div",{className:n.aiBubble,dangerouslySetInnerHTML:{__html:Ms.render(A.replace(/\n(?!\n)/g,`

`))}}),V&&e.jsxs("div",{className:n.loadingBubble,children:[e.jsxs("div",{className:n.loadingDots,children:[e.jsx("span",{}),e.jsx("span",{}),e.jsx("span",{})]}),e.jsx("span",{children:"Working..."}),e.jsxs("span",{style:{fontSize:11,opacity:.5,marginLeft:4},children:[_,"s"]})]})]})]},c)}),e.jsx("div",{ref:wt})]}),d.length===0&&e.jsxs("div",{className:n.suggestionsWrap,children:[e.jsx("div",{className:n.suggestionsLabel,children:"Quick start"}),e.jsx("div",{className:n.suggestionsGrid,children:Ws.map((l,c)=>e.jsxs(Be,{className:n.suggestionBtn,onClick:()=>tn(l.prompt),children:[e.jsx("span",{style:{fontSize:16},children:l.emoji}),e.jsxs("span",{style:{display:"flex",flexDirection:"column",gap:1},children:[e.jsx("span",{style:{fontWeight:600,fontSize:12},children:l.label}),e.jsx("span",{style:{fontSize:10,opacity:.65},children:l.desc})]})]},c))})]}),Ae&&(()=>{const l=me.find(c=>c.id===Ae);return l?e.jsxs("div",{style:{padding:"6px 16px",background:"rgba(102,126,234,0.12)",borderTop:"1px solid rgba(102,126,234,0.25)",display:"flex",alignItems:"center",gap:8,fontSize:12,color:"#a5b4fc",flexShrink:0},children:[e.jsx("span",{style:{fontSize:13},children:"✏️"}),e.jsxs("span",{style:{flex:1},children:[i("genAi.lumina.editing")," ",e.jsx("b",{children:l.title})]}),e.jsx("span",{style:{cursor:"pointer",opacity:.6,fontSize:14},onClick:()=>Oe(null),children:"✕"})]}):null})(),e.jsxs("div",{className:n.inputArea,children:[e.jsxs("div",{className:n.inputBox,style:{display:"flex",flexDirection:"column",gap:0},children:[De&&(()=>{const l=me.find(c=>c.id===De);return l?e.jsxs("div",{style:{display:"flex",alignItems:"center",gap:6,padding:"4px 10px",background:"rgba(102,126,234,0.12)",border:"1px solid rgba(102,126,234,0.25)",borderRadius:"8px 8px 0 0",fontSize:11,color:"#a5b4fc"},children:[e.jsxs("span",{children:["📎 ",l.title," ",e.jsxs("span",{style:{opacity:.5,fontSize:10},children:["#",String(l.id)]})]}),e.jsx("span",{style:{cursor:"pointer",opacity:.6,marginLeft:"auto"},onClick:()=>Re(null),children:"✕"})]}):null})(),e.jsxs("div",{style:{position:"relative"},children:[e.jsx(it.TextArea,{value:x,onChange:l=>{const c=l.target.value;g(c),c.endsWith("@")&&me.length>0?$e(!0):$e(!1)},onKeyDown:l=>{l.key==="Enter"&&!l.shiftKey&&!ye&&(l.preventDefault(),tn(x)),l.key==="Escape"&&ye&&$e(!1)},onBlur:()=>{setTimeout(()=>{$e(!1),g(l=>l.endsWith("@")?l.slice(0,-1):l)},150)},placeholder:i("genAi.lumina.refPlaceholder"),autoSize:{minRows:1,maxRows:5},disabled:w}),ye&&e.jsx("div",{style:{position:"absolute",bottom:"100%",left:0,right:0,marginBottom:4,background:o.colorBgElevated,border:`1px solid ${o.colorBorder}`,borderRadius:8,boxShadow:"0 4px 16px rgba(0,0,0,0.5)",zIndex:100,overflow:"hidden"},children:me.map(l=>e.jsxs("div",{onClick:()=>{Re(l.id),g(c=>c.slice(0,-1)),$e(!1)},style:{padding:"7px 12px",cursor:"pointer",fontSize:12,color:o.colorText,display:"flex",alignItems:"center",gap:8},onMouseEnter:c=>c.currentTarget.style.background=o.colorFillSecondary,onMouseLeave:c=>c.currentTarget.style.background="",children:[e.jsx("span",{style:{opacity:.5},children:"📄"}),e.jsx("span",{children:l.title||`Page ${l.id}`}),e.jsxs("span",{style:{opacity:.4,fontSize:10,marginLeft:"auto"},children:["#",String(l.id).slice(-4)]})]},l.id))})]})]}),e.jsx(Be,{className:n.sendBtn,icon:e.jsxs("svg",{width:"16",height:"16",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:"2.5",style:{color:"#fff",transform:"rotate(-45deg)",display:"block"},children:[e.jsx("line",{x1:"22",y1:"2",x2:"11",y2:"13"}),e.jsx("polygon",{points:"22 2 15 22 11 13 2 9 22 2"})]}),onClick:()=>tn(x),loading:w,disabled:!x.trim()})]})]}),!se&&e.jsx("div",{className:n.resizeHandle,onMouseDown:St}),e.jsxs("div",{className:n.previewPanel,style:{width:Qt,flex:se?1:void 0},children:[e.jsxs("div",{className:n.previewHeader,children:[e.jsx("span",{children:i("genAi.lumina.livePreview")}),M&&e.jsxs(e.Fragment,{children:[e.jsx("div",{className:n.liveDot}),e.jsx("span",{style:{color:"#52c41a"},children:i("genAi.lumina.live")}),e.jsx(Ct,{type:"vertical",style:{height:16,margin:"0 2px"}}),e.jsx(Be,{size:"small",type:"text",icon:e.jsx(hn,{}),onClick:Yt,className:n.btnNewPage,title:i("genAi.lumina.newPage"),children:i("genAi.lumina.newPage")}),e.jsx(Ct,{type:"vertical",style:{height:16,margin:"0 2px"}}),e.jsx(Be,{size:"small",type:"text",icon:e.jsx(ar,{}),onClick:Et,className:n.btnClear,title:i("genAi.lumina.clearConversation"),children:i("genAi.lumina.clear")})]}),e.jsxs("div",{style:{marginLeft:"auto",display:"flex",alignItems:"center",background:"rgba(255,255,255,0.04)",border:`1px solid ${o.colorBorder}`,borderRadius:6,overflow:"hidden"},children:[M&&e.jsx(Be,{size:"small",type:"text",icon:e.jsx(xo,{}),disabled:w,onClick:()=>G(l=>{const c=!l;if(!c&&M)if(ae)be(A=>A.map(q=>q.id===ae?{...q,html:M}:q));else{ne.current+=1;const A=Date.now(),q=Pt(M)||`Page ${ne.current}`;be(V=>[...V,{id:A,title:q,html:M,raw:C}]),je(A)}return c}),className:ce?n.btnEditActive:n.btnEdit,children:i(ce?"genAi.lumina.disableEdit":"genAi.edit")}),me.length>0&&e.jsx(Be,{size:"small",type:"text",icon:e.jsx(or,{}),onClick:ht,className:n.btnDownload,style:{borderLeft:`1px solid ${o.colorBorder}`},children:i("genAi.lumina.download")}),e.jsx(Be,{size:"small",type:"text",icon:e.jsx(rr,{}),onClick:()=>{var l;return(l=Me.current)==null?void 0:l.click()},className:n.btnUpload,style:{borderLeft:`1px solid ${o.colorBorder}`},children:i("genAi.lumina.upload")})]}),e.jsx("input",{ref:Me,type:"file",accept:".html",style:{display:"none"},onChange:Kt})]}),M?Q?e.jsx("pre",{className:n.codeView,children:M}):e.jsxs("div",{className:n.previewFrameWrap,children:[e.jsx("iframe",{ref:pt,className:n.previewFrame,title:"preview",sandbox:"allow-scripts allow-same-origin",srcDoc:M},Le),He&&e.jsx("div",{style:{position:"fixed",top:0,left:0,right:0,bottom:0,zIndex:9998,background:"rgba(0,0,0,0.3)"},children:e.jsxs("div",{style:{position:"fixed",top:"50%",left:"50%",transform:"translate(-50%,-50%)",zIndex:9999,background:"whitesmoke",border:"1px solid rgba(102,126,234,0.5)",borderRadius:8,boxShadow:"0 8px 24px rgba(0,0,0,0.5)",padding:"10px 12px",width:420,display:"flex",flexDirection:"column",gap:8},onClick:l=>l.stopPropagation(),children:[e.jsx("div",{style:{fontSize:10,color:"#475569",textTransform:"uppercase",letterSpacing:"0.5px"},children:i("genAi.lumina.editTag",{tag:He.tag})}),e.jsx(it.TextArea,{value:ft,onChange:l=>_t(l.target.value),onKeyDown:l=>{l.key==="Enter"&&!l.shiftKey&&(l.preventDefault(),zt()),l.key==="Escape"&&bt()},autoSize:{minRows:4,maxRows:10},autoFocus:!0,style:{fontSize:13,borderColor:"rgba(102,126,234,0.5)",background:"white",color:"#1e293b",borderRadius:6}}),e.jsxs("div",{style:{display:"flex",gap:6,justifyContent:"flex-end"},children:[e.jsx(Be,{size:"small",onClick:bt,style:{fontSize:12,color:"#ef4444",borderColor:"#fca5a5",background:"rgba(239,68,68,0.06)"},children:i("genAi.cancel")}),e.jsx(Be,{size:"small",type:"primary",onClick:zt,style:{fontSize:12,background:"#10b981",borderColor:"#10b981",color:"#fff",fontWeight:600},children:i("genAi.lumina.apply")})]})]})})]}):e.jsxs("div",{className:n.previewEmpty,children:[e.jsx(va,{className:n.previewEmptyIcon}),e.jsx("p",{style:{margin:0,fontSize:13,fontWeight:500,color:o.colorTextTertiary},children:i("genAi.lumina.noPreviewYet")}),e.jsx("p",{style:{margin:0,fontSize:12,color:o.colorTextQuaternary,lineHeight:1.6,whiteSpace:"pre-line"},children:i("genAi.lumina.noPreviewDesc")})]}),me.length>0&&!L&&e.jsx(Be,{size:"small",type:"text",icon:e.jsx(ir,{}),onClick:()=>K(!0),title:i("genAi.lumina.showPages"),style:{position:"absolute",bottom:8,right:8,color:"#0891b2",zIndex:10,background:"rgba(255,255,255,0.85)",borderRadius:6,boxShadow:"0 1px 4px rgba(0,0,0,0.15)"}}),me.length>0&&L&&e.jsxs("div",{style:{display:"flex",flexDirection:"column"},children:[(()=>{const l=me.find(c=>c.id===ae);return l?e.jsxs("div",{style:{padding:"3px 10px",fontSize:11,color:"#667eea",fontWeight:600,display:"flex",alignItems:"center",gap:6,cursor:"default"},children:[e.jsx("span",{style:{opacity:.5},children:"📄"}),Ue===l.id?e.jsx("input",{ref:Qe,defaultValue:l.title,autoFocus:!0,onBlur:c=>{const A=c.target.value.trim();A&&A!==l.title&&be(q=>q.map(V=>V.id===l.id?{...V,title:A}:V)),Xe(null)},onKeyDown:c=>{c.key==="Enter"&&c.target.blur()},style:{background:"rgba(102,126,234,0.12)",border:"none",borderBottom:"2px solid #667eea",outline:"none",color:"#667eea",fontWeight:600,fontSize:11,padding:"1px 6px",borderRadius:4,flex:1,minWidth:0}}):e.jsx("span",{children:l.title}),e.jsxs("span",{style:{opacity:.35,fontSize:10,flexShrink:0},children:["#",String(l.id)]}),e.jsx("span",{style:{cursor:"pointer",fontSize:12,marginLeft:4,...Ue===l.id?{background:"rgba(107,207,127,0.2)",padding:"0 4px",borderRadius:4,opacity:1}:{opacity:.5}},title:Ue===l.id?i("genAi.save"):i("genAi.lumina.rename"),onClick:()=>{var c;if(Ue===l.id){const A=(c=Qe.current)==null?void 0:c.value.trim();A&&A!==l.title&&be(q=>q.map(V=>V.id===l.id?{...V,title:A}:V)),Xe(null)}else Xe(l.id)},children:Ue===l.id?"✓":"✏️"})]}):null})(),e.jsxs("div",{className:n.pagesStrip,style:{position:"relative"},children:[e.jsx(Be,{size:"small",type:"text",icon:e.jsx(sr,{}),onClick:()=>K(!1),title:i("genAi.lumina.hidePages"),style:{position:"absolute",top:4,right:6,color:"#0891b2",zIndex:1}}),e.jsx(Be,{size:"small",type:"text",icon:e.jsx(Ut,{}),onClick:()=>{tt.confirm({title:i("genAi.lumina.clearAllPages"),content:i("genAi.lumina.clearAllPagesConfirm"),okText:i("genAi.lumina.clear"),okButtonProps:{danger:!0},onOk:()=>{be([]),localStorage.removeItem("lumina_pages"),je(null),v(""),f(""),s([]),we([]),le(null),oe(!1),Oe(null),Re(null),Is(5)}})},title:i("genAi.lumina.clearAllPages"),style:{position:"absolute",top:4,right:28,color:"#ef4444",zIndex:1}}),me.map(l=>e.jsxs("div",{className:p(n.pageThumb,ae===l.id&&n.pageThumbActive),onClick:()=>Wt(l),onMouseEnter:()=>fe(l.id),onMouseLeave:()=>fe(null),draggable:!0,onDragStart:()=>{st.current=l.id},onDragOver:c=>c.preventDefault(),onDrop:()=>{!st.current||st.current===l.id||(be(c=>{const A=[...c],q=A.findIndex(ge=>ge.id===st.current),V=A.findIndex(ge=>ge.id===l.id);if(q<0||V<0)return c;const[W]=A.splice(q,1);return A.splice(V,0,W),A}),st.current=null)},title:l.title,children:[e.jsx("iframe",{srcDoc:l.html,sandbox:"allow-scripts",style:{width:"400%",height:"400%",transform:"scale(0.25)",transformOrigin:"0 0",border:"none",pointerEvents:"none"},title:l.title}),e.jsx("div",{className:n.pageThumbLabel,children:e.jsxs("span",{style:{opacity:.5,fontSize:9},children:["#",String(l.id).slice(-4)]})}),e.jsx("div",{className:p(n.pageThumbDel,Y===l.id&&n.pageThumbDelVisible),onClick:c=>{c.stopPropagation(),Re(l.id)},style:{right:20,background:De===l.id?"rgba(78,205,196,0.95)":"rgba(78,205,196,0.7)"},title:i("genAi.lumina.referenceInChat"),children:"@"}),e.jsx("div",{className:p(n.pageThumbDel,Y===l.id&&n.pageThumbDelVisible),onClick:c=>Xt(c,l.id),children:"✕"})]},l.id))]})]})]})]})]})}const Us=ot(({token:t,css:n})=>({page:n`
    display: flex;
    flex-direction: column;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: ${t.colorBgLayout};
    font-family: ${t.fontFamily};
  `,header:n`
    height: 48px;
    background: ${t.colorBgContainer};
    border-bottom: 1px solid ${t.colorBorder};
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 20px;
    flex-shrink: 0;
  `,headerLeft:n`
    display: flex;
    align-items: center;
    gap: 12px;
  `,headerTitle:n`
    font-size: 13px;
    font-weight: 600;
    color: ${t.colorText};
  `,headerBadge:n`
    font-size: 10px;
    padding: 1px 7px;
    border-radius: 10px;
    background: linear-gradient(90deg, #667eea, #764ba2);
    color: #fff;
    font-weight: 500;
    letter-spacing: 0.3px;
  `,headerRight:n`
    display: flex;
    align-items: center;
    gap: 6px;
  `,iconBtn:n`
    height: 32px;
    padding: 0 10px;
    gap: 4px;
    border-radius: 10px;
    border: none;
    background: transparent;
    color: ${t.colorTextSecondary};
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: all 0.2s;
    font-size: 12px;
    &:hover {
      background: ${t.colorFillSecondary};
      color: ${t.colorText};
    }
  `,main:n`
    display: flex;
    flex: 1;
    overflow: hidden;
  `,chatPanel:n`
    width: 420px;
    min-width: 30%;
    max-width: 50%;
    display: flex;
    flex-direction: column;
    background: ${t.colorBgLayout};
    flex-shrink: 0;
  `,panelHeader:n`
    height: 36px;
    padding: 0 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid ${t.colorBorder};
    background: ${t.colorBgContainer};
    font-size: 11px;
    font-weight: 500;
    color: ${t.colorTextDescription||t.colorTextSecondary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    flex-shrink: 0;
  `,panelHeaderLeft:n`
    display: flex;
    align-items: center;
    gap: 6px;
  `,liveDot:n`
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #52c41a;
    box-shadow: 0 0 6px rgba(82,196,26,0.6);
    animation: pulse 2s infinite;
    @keyframes pulse { 0%,100%{opacity:1} 50%{opacity:0.4} }
  `,messages:n`
    flex: 1;
    overflow-y: auto;
    padding: 16px;
    display: flex;
    flex-direction: column;
    gap: 12px;
    scrollbar-width: thin;
    scrollbar-color: ${t.colorBorder} transparent;
  `,msgRow:n`
    display: flex;
    gap: 8px;
    animation: fadeUp 0.25s ease;
    @keyframes fadeUp { from{opacity:0;transform:translateY(8px)} to{opacity:1;transform:translateY(0)} }
  `,msgRowUser:n`
    justify-content: flex-end;
    align-items: flex-end;
  `,msgRowAi:n`
    justify-content: flex-start;
    align-items: flex-start;
  `,avatar:n`
    width: 28px;
    height: 28px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 12px;
    flex-shrink: 0;
    color: #fff;
  `,userAvatar:n`
    background: linear-gradient(135deg, #667eea, #764ba2);
  `,aiAvatar:n`
    background: linear-gradient(135deg, #23969a, #10b981);
  `,bubble:n`
    font-size: 13px;
    line-height: 1.6;
    word-break: break-word;
    max-width: 85%;
  `,userBubble:n`
    background: ${t.colorBgContainer};
    color: ${t.colorText};
    padding: 9px 14px;
    border-radius: 20px 20px 4px 20px;
    border: 1.5px solid ${t.colorBorder};
    white-space: pre-wrap;
  `,aiBubble:n`
    background: ${t.colorBgLayout};
    border: 1px solid ${t.colorBorder};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    color: ${t.colorText};
    p { margin: 0 0 8px; &:last-child { margin: 0; } }
    pre {
      background: ${t.colorFillQuaternary};
      border: 1px solid ${t.colorBorder};
      border-radius: 0 0 6px 6px;
      padding: 10px 12px;
      margin: 0;
      overflow-x: auto;
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px;
      position: relative;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .code-block {
      margin: 8px 0;
      border-radius: 6px;
      overflow: hidden;
      border: 1px solid ${t.colorBorder};
    }
    .code-block pre { border: none; border-radius: 0; }
    .code-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 4px 12px;
      background: ${t.colorFill};
      font-size: 11px;
      font-weight: 600;
      color: ${t.colorTextSecondary};
      font-family: 'JetBrains Mono', monospace;
    }
    .copy-code-btn {
      padding: 4px;
      border-radius: 6px;
      border: none;
      background: transparent;
      color: ${t.colorTextSecondary};
      cursor: pointer;
      transition: all 0.2s;
      display: flex;
      align-items: center;
      justify-content: center;
      &:hover { color: ${t.colorPrimary}; }
      svg { pointer-events: none; }
    }
    code {
      font-family: 'JetBrains Mono', monospace;
      font-size: 12px;
      background: ${t.colorFillSecondary};
      padding: 1px 5px;
      border-radius: 3px;
    }
    pre code { background: none; padding: 0; }
    strong { font-weight: 600; }
  `,loadingBubble:n`
    background: ${t.colorBgLayout};
    padding: 10px 14px;
    border-radius: 16px 16px 16px 4px;
    display: flex;
    align-items: center;
    gap: 4px;
    span {
      width: 6px; height: 6px; border-radius: 50%;
      background: ${t.colorPrimary};
      animation: bounce 1.2s infinite;
      &:nth-child(2) { animation-delay: 0.2s; }
      &:nth-child(3) { animation-delay: 0.4s; }
    }
    @keyframes bounce { 0%,80%,100%{transform:scale(0.6);opacity:0.4} 40%{transform:scale(1);opacity:1} }
  `,inputArea:n`
    padding: 12px 16px;
    border-top: 1px solid ${t.colorBorder};
    flex-shrink: 0;
    background: ${t.colorBgContainer};
    display: flex;
    gap: 8px;
    align-items: flex-end;
  `,inputBox:n`
    flex: 1;
    textarea {
      box-sizing: border-box;
      min-height: 36px;
      max-height: 120px;
      padding: 7px 12px;
      border-radius: 10px;
      border: 1px solid ${t.colorBorder};
      background: ${t.colorBgLayout};
      color: ${t.colorText};
      font-family: ${t.fontFamily};
      font-size: 13px;
      resize: none;
      outline: none;
      line-height: 20px;
      transition: border-color 0.2s, box-shadow 0.2s;
      width: 100%;
      display: block;
      &:focus { border-color: #667eea; box-shadow: 0 0 0 2px rgba(102,126,234,0.15); }
      &::placeholder { color: ${t.colorTextDescription||t.colorTextSecondary}; }
    }
  `,fullEditor:n`
    flex: 1;
    width: 100%;
    padding: 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 13px;
    line-height: 1.7;
    background: ${t.colorBgLayout};
    color: ${t.colorText};
    border: none;
    outline: none;
    resize: none;
    tab-size: 2;
    overflow-y: auto;
    scrollbar-width: thin;
    scrollbar-color: ${t.colorBorder} transparent;
    &::-webkit-scrollbar { width: 4px; }
    &::-webkit-scrollbar-thumb { background: ${t.colorBorder}; border-radius: 2px; }
    &::-webkit-scrollbar-track { background: transparent; }
  `,sendBtn:n`
    width: 44px;
    height: 36px;
    border-radius: 10px;
    border: none;
    background: linear-gradient(135deg, #667eea, #764ba2);
    color: #fff;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.2s, box-shadow 0.2s;
    flex-shrink: 0;
    &:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(102,126,234,0.4); }
    &:disabled { opacity: 0.5; cursor: not-allowed; transform: none; box-shadow: none; }
  `,resizeHandle:n`
    width: 4px;
    flex-shrink: 0;
    cursor: col-resize;
    background: ${t.colorBorder};
    transition: background 0.2s;
    &:hover, &.active { background: ${t.colorPrimary}; }
  `,previewPanel:n`
    flex: 1;
    display: flex;
    flex-direction: column;
    background: ${t.colorBgLayout};
    overflow: hidden;
    min-width: 0;
  `,previewToolbar:n`
    height: 36px;
    padding: 0 16px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    border-bottom: 1px solid ${t.colorBorder};
    background: ${t.colorBgContainer};
    flex-shrink: 0;
    font-size: 11px;
    color: ${t.colorTextDescription||t.colorTextSecondary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
  `,toolbarLeft:n`
    display: flex;
    align-items: center;
    gap: 8px;
  `,toolbarRight:n`
    display: flex;
    align-items: center;
  `,toolbarBtnGroup:n`
    display: flex;
    align-items: center;
    background: rgba(255,255,255,0.04);
    border: 1px solid ${t.colorBorder};
    border-radius: 6px;
  `,smBtn:n`
    font-size: 12px;
    padding: 0 10px;
    height: 24px;
    border-radius: 0;
    border: none;
    box-shadow: -1px 0 0 ${t.colorBorder};
    background: transparent;
    cursor: pointer;
    transition: color 0.18s, background 0.18s, transform 0.15s;
    display: flex;
    align-items: center;
    gap: 4px;
    font-weight: 500;
    &:first-child { box-shadow: none; border-radius: 6px 0 0 6px; }
    &:last-child { border-radius: 0 6px 6px 0; }
    &:hover { color: #fff !important; transform: translateY(-1px); }
    &:active { transform: translateY(0) scale(0.96) !important; }
  `,renderBtn:n`color: #a78bfa; &:hover { background: #6d28d9; }`,copyBtn:n`color: #38bdf8; &:hover { background: #075985; }`,downloadBtn:n`color: #e879f9; &:hover { background: #86198f; }`,diagramView:n`
    flex: 1;
    display: flex;
    align-items: flex-start;
    justify-content: center;
    overflow: auto;
    padding: 20px;
    background: #ffffff;
    position: relative;
    img { border-radius: 6px; margin: auto; max-width: 100%; height: auto; }
    scrollbar-width: thin;
    scrollbar-color: ${t.colorBorder} transparent;
    &::-webkit-scrollbar { width: 4px; height: 4px; }
    &::-webkit-scrollbar-thumb { background: ${t.colorBorder}; border-radius: 2px; }
    &::-webkit-scrollbar-track { background: transparent; }
  `,emptyState:n`
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    color: ${t.colorTextDescription||t.colorTextSecondary};
    text-align: center;
    padding: 32px;
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    p { opacity: 0.3; }
  `,emptyIcon:n`
    font-size: 48px;
    opacity: 0.2;
    background: linear-gradient(135deg, ${t.colorPrimary}, ${t.colorPrimaryBg||t.colorPrimary});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  `,codeTabBar:n`
    height: 32px;
    display: flex;
    align-items: center;
    border-top: 1px solid ${t.colorBorder};
    background: ${t.colorBgContainer};
    flex-shrink: 0;
    padding: 0 12px;
    font-size: 11px;
    color: ${t.colorTextDescription||t.colorTextSecondary};
    text-transform: uppercase;
    letter-spacing: 0.5px;
    font-weight: 500;
    gap: 6px;
  `,codeTabToggle:n`
    margin-left: auto;
    cursor: pointer;
    color: ${t.colorTextSecondary};
    padding: 2px 6px;
    border-radius: 4px;
    font-size: 12px;
    border: none;
    background: transparent;
    display: flex;
    align-items: center;
    &:hover { color: ${t.colorText}; background: ${t.colorFillSecondary}; }
  `,codeContainer:n`
    overflow: hidden;
    transition: height 0.25s ease;
    border-top: 1px solid ${t.colorBorder};
    background: ${t.colorBgLayout};
    &.collapsed { height: 0 !important; border-top: none; }
  `,codeTextarea:n`
    width: 100%;
    height: 100%;
    padding: 12px 16px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
    background: ${t.colorBgLayout};
    color: ${t.colorText};
    border: none;
    outline: none;
    resize: none;
    line-height: 1.7;
    tab-size: 2;
  `,statusBar:n`
    height: 24px;
    padding: 0 16px;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 10px;
    color: ${t.colorTextDescription||t.colorTextSecondary};
    border-top: 1px solid ${t.colorBorder};
    background: ${t.colorBgContainer};
    flex-shrink: 0;
    letter-spacing: 0.3px;
  `,statusDot:n`
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: ${t.colorTextDescription||t.colorTextSecondary};
    &.ok { background: #52c41a; }
    &.err { background: #ff4d4f; }
  `,copyCodeBtn:n`
    position: absolute;
    top: 6px;
    right: 6px;
    font-size: 10px;
    padding: 2px 7px;
    border-radius: 4px;
    border: 1px solid ${t.colorBorder};
    background: ${t.colorBgContainer};
    color: ${t.colorTextSecondary};
    cursor: pointer;
    opacity: 0;
    transition: opacity 0.15s;
  `,useCodeBtn:n`
    display: inline-flex;
    align-items: center;
    gap: 4px;
    margin-top: 6px;
    font-size: 11px;
    padding: 4px 10px;
    border-radius: 6px;
    border: none;
    background: linear-gradient(135deg, ${t.colorPrimary}, ${t.colorPrimaryBg||t.colorPrimary});
    color: #fff;
    cursor: pointer;
    transition: all 0.2s;
    font-weight: 500;
    &:hover { transform: translateY(-1px); box-shadow: 0 3px 10px rgba(0,188,212,0.4); }
  `})),Lo=t=>{const n="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_",p=o=>{let r="";for(let i=0;i<o.length;i+=3){const d=o[i],s=o[i+1]??0,x=o[i+2]??0;r+=n[d>>2],r+=n[(d&3)<<4|s>>4],r+=n[(s&15)<<2|x>>6],r+=n[x&63]}return r};try{const o=new TextEncoder().encode(t),r=Gs(o);return p(r)}catch{return null}};function Gs(t){const n=[];let p=0;for(;p<t.length;){const o=Math.min(65535,t.length-p),r=p+o>=t.length?1:0;n.push(r),n.push(o&255,o>>8&255),n.push(~o&255,~o>>8&255);for(let i=0;i<o;i++)n.push(t[p+i]);p+=o}return new Uint8Array(n)}const Ys=t=>{const n=Lo(t);return n?`https://www.plantuml.com/plantuml/png/${n}`:null};function Xs(t,n){t=t.trimStart();const p=[];return t=t.replace(/```(\w*)\n?([\s\S]*?)```/g,(o,r,i)=>{const d=i.replace(/</g,"&lt;").replace(/>/g,"&gt;"),s=r?r.toUpperCase():"CODE";return p.push(`<div class="code-block"><div class="code-header"><span>${s}</span><button class="copy-code-btn" data-action="copy"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg></button></div><pre><code>${d}</code></pre></div>`),`\0BLOCK${p.length-1}\0`}),t=t.replace(/`([^`]+)`/g,"<code>$1</code>").replace(/\*\*(.+?)\*\*/g,"<strong>$1</strong>").replace(/\n{2,}/g,"<br><br>").replace(/\n/g,"<br>"),t=t.replace(/\x00BLOCK(\d+)\x00/g,(o,r)=>p[r]),t}function Ks({visible:t}){const{styles:n,cx:p}=Us(),{eid:o}=Mt(),{t:r}=Ze();if((o==null?void 0:o.toLowerCase())!=="eeeeeee")return e.jsxs("div",{style:{display:"flex",justifyContent:"center",alignItems:"center",height:"100%",width:"100%",flexDirection:"column",gap:16},children:[e.jsx("span",{style:{color:"#f85149",fontSize:18,fontWeight:500},children:"⛔ Permission Denied"}),e.jsx("span",{style:{color:"#8b949e",fontSize:14},children:"Your account does not have access to this feature."})]});const[i,d]=a.useState(()=>{try{return JSON.parse(localStorage.getItem("plantuml_messages"))||[]}catch{return[]}}),[s,x]=a.useState(()=>{try{return JSON.parse(localStorage.getItem("plantuml_chatHistory"))||[]}catch{return[]}}),[g,w]=a.useState(""),[k,_]=a.useState(!1),[y,j]=a.useState(()=>localStorage.getItem("plantuml_code")||""),[E,M]=a.useState(()=>localStorage.getItem("plantuml_diagramUrl")||null),[v,C]=a.useState({text:r("genAi.plantumlPage.ready"),type:""}),[u,m]=a.useState(!1),[T,f]=a.useState(!1),[D,I]=a.useState(!1),[h,$]=a.useState(420),[z,b]=a.useState(!1),[O,J]=a.useState("claude-sonnet-4.6"),Z=a.useRef(null),ie=a.useRef(null),se=a.useRef(null),N=a.useRef(null);a.useRef(null);const B=a.useCallback(()=>{Z.current&&(Z.current.scrollTop=Z.current.scrollHeight)},[]);a.useEffect(()=>{try{localStorage.setItem("plantuml_messages",JSON.stringify(i))}catch{}},[i]),a.useEffect(()=>{try{localStorage.setItem("plantuml_chatHistory",JSON.stringify(s))}catch{}},[s]),a.useEffect(()=>{try{localStorage.setItem("plantuml_code",y)}catch{}},[y]),a.useEffect(()=>{try{localStorage.setItem("plantuml_diagramUrl",E||"")}catch{}},[E]),a.useEffect(()=>{let G=!1;const ee=se.current;if(!ee)return;const le=me=>{G=!0,ee.classList.add("active"),document.body.style.cursor="col-resize",document.body.style.userSelect="none",me.preventDefault()},de=me=>{var ae;if(!G)return;const be=Math.min(Math.max(me.clientX-(((ae=N.current)==null?void 0:ae.getBoundingClientRect().left)||0),window.innerWidth*.3),window.innerWidth*.5);$(be)},we=()=>{G&&(G=!1,ee.classList.remove("active"),document.body.style.cursor="",document.body.style.userSelect="")};return ee.addEventListener("mousedown",le),document.addEventListener("mousemove",de),document.addEventListener("mouseup",we),()=>{ee.removeEventListener("mousedown",le),document.removeEventListener("mousemove",de),document.removeEventListener("mouseup",we)}},[]);const P=a.useCallback(G=>{const ee=(G||y).trim();if(!ee)return;C({text:r("genAi.plantumlPage.rendering"),type:""});const le=Ys(ee);if(!le){C({text:r("genAi.plantumlPage.encodeFail"),type:"err"});return}const de=new Image;de.onload=()=>{M(le),C({text:r("genAi.plantumlPage.renderOk"),type:"ok"})},de.onerror=()=>C({text:r("genAi.plantumlPage.renderFail"),type:"err"}),de.src=le},[y,r]),Q=a.useCallback(async()=>{const G=g.trim();if(!G||k)return;w(""),_(!0);const ee={role:"user",content:G},le={role:"ai",content:"",loading:!0};d(de=>[...de,ee,le]),x(de=>[...de,{role:"user",content:G,question:G,status:1}]);try{const de=[...s,{role:"user",content:G,question:G,status:1}],we=await fetch("/solu/stream/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({eid:o||"plantuml-web",agent:"@plantuml",chatHistory:de.slice(-20),sessionId:null,llm:O})});if(!we.ok)throw new Error(`HTTP ${we.status}`);const me=we.body.getReader(),be=new TextDecoder;let ae="";for(;;){const{done:je,value:L}=await me.read();if(je)break;ae+=be.decode(L,{stream:!0}),d(K=>{const Y=[...K];return Y[Y.length-1]={role:"ai",content:ae,loading:!1},Y})}if(x(je=>[...je,{role:"assistant",content:ae,answer:ae,status:1}]),!ae.trim()||/TIMEOUT/.test(ae)&&!/@startuml/.test(ae))d(je=>{const L=[...je];return L[L.length-1]={role:"ai",content:`⏱️ ${ce("timeout")}`,loading:!1},L});else{const je=ae.match(/@start\w+[\s\S]*?@end\w+/);if(je){let L=je[0];j(L),P(L);let K=[...s,{role:"assistant",content:ae,answer:ae,status:1}];for(let Y=0;Y<5;Y++)try{const fe=Lo(L),Re=await(await fetch(`https://www.plantuml.com/plantuml/txt/${fe}`)).text();if(!Re||!(/Syntax Error/i.test(Re)||/\[From string \(line/i.test(Re)||/Error/i.test(Re)))break;const ye=`The PlantUML code has a syntax error (attempt ${Y+1}). Validation output:
${Re}

Code:
\`\`\`
${L}
\`\`\`

Please fix the syntax error and output corrected PlantUML code.`;K=[...K,{role:"user",content:ye,question:ye,status:1}],d(Xe=>[...Xe,{role:"ai",content:"",loading:!0}]);const $e=await fetch("/solu/stream/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({eid:o||"plantuml-web",agent:"@plantuml",chatHistory:K.slice(-20),sessionId:null,llm:O})});if(!$e.ok)break;const Ae=$e.body.getReader();let Oe="";for(;;){const{done:Xe,value:Qe}=await Ae.read();if(Xe)break;Oe+=be.decode(Qe,{stream:!0}),d(nt=>{const dt=[...nt];return dt[dt.length-1]={role:"ai",content:Oe,loading:!1},dt})}K=[...K,{role:"assistant",content:Oe,answer:Oe,status:1}],x(K);const Ue=Oe.match(/@start\w+[\s\S]*?@end\w+/);if(!Ue)break;L=Ue[0],j(L),P(L)}catch{break}}}}catch(de){d(we=>{const me=[...we];return me[me.length-1]={role:"ai",content:`❌ ${r("genAi.plantumlPage.reqFail")}: ${de.message}`,loading:!1},me})}finally{_(!1)}},[g,k,s,o,r,P]);a.useEffect(()=>{B()},[i,B]);const oe=G=>{w(G.target.value);const ee=G.target;ee.style.height="auto",ee.style.height=Math.max(Math.min(ee.scrollHeight,120),40)+"px"};a.useEffect(()=>{if(!/@start\w+/.test(y))return;const G=setTimeout(()=>P(y),200);return()=>clearTimeout(G)},[y]);const Le=G=>{var le;const ee=G.target.closest("[data-action]");if(ee&&ee.dataset.action==="copy"){const de=ee.closest(".code-block"),we=(le=de==null?void 0:de.querySelector("code"))==null?void 0:le.textContent;we&&(navigator.clipboard.writeText(we),ee.innerHTML='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#52c41a" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>',setTimeout(()=>{ee.innerHTML='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 01-2-2V4a2 2 0 012-2h9a2 2 0 012 2v1"/></svg>'},1500))}},ue=()=>{tt.confirm({title:ce("clearChat"),content:ce("clearConfirm"),okText:ce("clearBtn"),okButtonProps:{danger:!0},onOk:()=>{d([]),x([]),j(""),M(null)}})},ce=G=>r(`genAi.plantumlPage.${G}`);return e.jsxs("div",{className:n.page,style:{display:t?"flex":"none"},children:[e.jsxs("div",{className:n.header,children:[e.jsxs("div",{className:n.headerLeft,children:[e.jsx("span",{className:n.headerTitle,children:"PlantUML Studio"}),e.jsx("span",{className:n.headerBadge,children:"AI"})]}),e.jsxs("div",{className:n.headerRight,children:[e.jsx(Ie,{value:O,onChange:J,size:"small",style:{width:160},options:wo,variant:"borderless"}),e.jsxs("button",{className:n.iconBtn,onClick:ue,title:ce("clearChat"),children:[e.jsx(Ut,{style:{fontSize:14}})," ",ce("clearBtn")]})]})]}),e.jsxs("div",{className:n.main,children:[e.jsxs("div",{className:n.chatPanel,ref:N,style:{width:h},children:[e.jsxs("div",{className:n.panelHeader,children:[e.jsxs("div",{className:n.panelHeaderLeft,children:[e.jsx("span",{className:n.liveDot}),e.jsx("span",{children:ce(z?"code":"conversation")})]}),e.jsx("button",{className:n.iconBtn,onClick:()=>b(!z),title:ce(z?"conversation":"code"),style:{width:26,height:26,borderRadius:6,border:"none"},children:z?e.jsx(ka,{style:{fontSize:12}}):e.jsx(va,{style:{fontSize:12}})})]}),z?e.jsx("textarea",{className:n.fullEditor,value:y,onChange:G=>j(G.target.value),spellCheck:!1,placeholder:`@startuml
...
@enduml`}):e.jsxs(e.Fragment,{children:[e.jsx("div",{className:n.messages,ref:Z,onClick:Le,children:i.map((G,ee)=>e.jsxs("div",{className:p(n.msgRow,G.role==="user"?n.msgRowUser:n.msgRowAi),children:[G.role==="ai"&&e.jsx("div",{className:p(n.avatar,n.aiAvatar),children:e.jsx(Qn,{style:{fontSize:14}})}),G.loading?e.jsxs("div",{className:n.loadingBubble,children:[e.jsx("span",{}),e.jsx("span",{}),e.jsx("span",{})]}):e.jsx("div",{className:p(n.bubble,G.role==="user"?n.userBubble:n.aiBubble),dangerouslySetInnerHTML:G.role==="ai"?{__html:Xs(G.content)}:void 0,children:G.role==="user"?G.content:void 0}),G.role==="user"&&e.jsx("div",{className:p(n.avatar,n.userAvatar),children:e.jsx(bo,{style:{fontSize:14}})})]},ee))}),e.jsxs("div",{className:n.inputArea,children:[e.jsx("div",{className:n.inputBox,children:e.jsx("textarea",{ref:ie,rows:1,value:g,onChange:oe,onKeyDown:G=>{G.key==="Enter"&&!G.shiftKey&&(G.preventDefault(),Q())},placeholder:ce("inputPlaceholder"),disabled:k})}),e.jsx("button",{className:n.sendBtn,onClick:Q,disabled:k||!g.trim(),title:ce("send"),children:e.jsxs("svg",{width:"16",height:"16",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:"2.5",style:{transform:"rotate(-45deg)"},children:[e.jsx("line",{x1:"22",y1:"2",x2:"11",y2:"13"}),e.jsx("polygon",{points:"22 2 15 22 11 13 2 9 22 2"})]})})]})]})]}),e.jsx("div",{className:n.resizeHandle,ref:se}),e.jsxs("div",{className:n.previewPanel,children:[e.jsxs("div",{className:n.previewToolbar,children:[e.jsxs("div",{className:n.toolbarLeft,children:[e.jsxs("svg",{width:"14",height:"14",viewBox:"0 0 24 24",fill:"none",stroke:"currentColor",strokeWidth:"2",children:[e.jsx("rect",{x:"3",y:"3",width:"18",height:"18",rx:"2"}),e.jsx("path",{d:"M3 9h18M9 21V9"})]}),e.jsx("span",{children:ce("preview")})]}),e.jsx("div",{className:n.toolbarRight,children:e.jsxs("div",{className:n.toolbarBtnGroup,children:[e.jsx("button",{className:p(n.smBtn,n.renderBtn),onClick:()=>{P(),m(!0),setTimeout(()=>m(!1),1e3)},children:e.jsxs("span",{style:{position:"relative"},children:[e.jsx("span",{style:u?{visibility:"hidden"}:void 0,children:ce("renderBtn")}),u&&e.jsx("span",{style:{position:"absolute",inset:0,display:"flex",alignItems:"center",justifyContent:"center"},children:"✓"})]})}),e.jsx("button",{className:p(n.smBtn,n.copyBtn),onClick:async()=>{if(E){f(!0),setTimeout(()=>f(!1),1e3);try{const ee=await(await fetch(E)).blob();await navigator.clipboard.write([new ClipboardItem({"image/png":ee})])}catch(G){console.error("Copy failed:",G)}}},children:e.jsxs("span",{style:{position:"relative"},children:[e.jsx("span",{style:T?{visibility:"hidden"}:void 0,children:ce("copyCode")}),T&&e.jsx("span",{style:{position:"absolute",inset:0,display:"flex",alignItems:"center",justifyContent:"center"},children:"✓"})]})}),e.jsx("button",{className:p(n.smBtn,n.downloadBtn),onClick:()=>{if(!E)return;let G="diagram",ee="png";tt.confirm({title:ce("download"),content:e.jsxs("div",{style:{display:"flex",gap:8},children:[e.jsx(it,{defaultValue:G,placeholder:"File name",onChange:le=>{G=le.target.value},style:{flex:1}}),e.jsx(Ie,{defaultValue:"png",options:[{value:"svg",label:"SVG"},{value:"png",label:"PNG"},{value:"txt",label:"TXT"}],onChange:le=>{ee=le},style:{width:80}})]}),okText:ce("download"),onOk:async()=>{const le=E.replace("/png/",`/${ee}/`),we=await(await fetch(le)).blob(),me=URL.createObjectURL(we),be=document.createElement("a");be.href=me,be.download=`${G.trim()||"diagram"}.${ee}`,be.click(),URL.revokeObjectURL(me)}})},children:ce("download")})]})})]}),e.jsx("div",{className:n.diagramView,children:E?e.jsx("img",{src:E,alt:"PlantUML Diagram"}):e.jsxs("div",{className:n.emptyState,children:[e.jsx("div",{className:n.emptyIcon,children:"⬡"}),e.jsx("p",{dangerouslySetInnerHTML:{__html:ce("emptyDesc")}})]})})]})]})]})}const{Header:Js,Sider:Qs,Content:Zs}=Gn,{useToken:el}=Dt,lo=()=>e.jsxs("div",{style:{display:"flex",justifyContent:"center",alignItems:"center",height:"100vh",flex:1,flexDirection:"column",gap:16,paddingBottom:"20vh"},children:[e.jsx("span",{style:{color:"#f85149",fontSize:18,fontWeight:500},children:"⛔ Permission Denied"}),e.jsx("span",{style:{color:"#8b949e",fontSize:14},children:"Your account does not have access to this page. Please contact admin."})]});function il(){const t=el(),{styles:n,cx:p}=qr(t),{t:o,i18n:r}=Ze(),i=Bn(),d=ja(),[s,x]=Or(),{pathname:g,search:w}=lr();s($n),xn(yo),xn(Yn);const{username:k,eid:_,group:y}=Mt(),[j,E]=a.useState(!1),{clear:M,drop:v,getCachingNodes:C}=Kn.useAliveController(),[u,m]=a.useState(0),T=a.useRef(null),f=a.useRef(null),[D,I]=a.useState([]),[h,$]=a.useState(null),[z,b]=a.useState("light"),O=a.useMemo(()=>{const Y=["#d87df6","#4ECDC4","#4571d1","#FFA07A","#98D8C8","#C7B3E5"];return Y[Math.floor(Math.random()*Y.length)]},[]),J=Y=>{if(!Y)return"";const fe=Y.trim().split(/\s+/);return fe.length>=2?(fe[0][0]+fe[fe.length-1][0]).toUpperCase():Y.substring(0,2).toUpperCase()},Z=Y=>{m(Y)},ie=(Y,fe)=>{m(0),Y=="record"?setTimeout(()=>{T.current.handleJumpFromRecords(fe)},10):Y=="agent"?setTimeout(()=>{T.current.chooseAgent(fe)},10):Y=="prompt"?setTimeout(()=>{T.current.choosePrompt(fe)},10):Y=="navigator"&&setTimeout(()=>{T.current.addConversation()},10)};a.useEffect(()=>{se(),_&&N()},[_]);const se=()=>{y==="Solu-Group1"?Pr().then(Y=>{Y.code===200&&I(Y.data)}):Hr().then(Y=>{Y.code===200&&I(Y.data)})},N=()=>{Fr({eid:_}).then(Y=>{Y.code===200&&$(Y.data)})},B=a.useCallback(()=>{i($a()),M(),d("/login")},[i,M,d]);a.useEffect(()=>{if(!Nn.get($n)){B();return}return()=>{v("search"),v("chatRecords"),v("agents"),v("staticCharts")}},[B,v]);const[P,Q]=a.useState(!1),[oe,Le]=a.useState(!1),ue=a.useRef(null),ce=a.useRef(null),[G,ee]=a.useState(!1),le=a.useRef(null),[de,we]=a.useState(!1),me=a.useRef(null),[be,ae]=a.useState(0),[je,L]=a.useState([]),K=()=>{xr().then(Y=>{Y!=null&&Y.data&&(L(Y.data),ae(Y.data.length))})};return a.useEffect(()=>{K()},[]),a.useEffect(()=>{if(u===10&&f.current){const Y=f.current;Y.style.animation="none",Y.offsetHeight,Y.style.animation="pageSlideOnly 0.35s ease"}},[u]),e.jsx(Kn.AliveScope,{children:e.jsxs("div",{className:p(n.overallLayout,"overallLayoutId"),children:[e.jsxs(Gn,{style:{boxSizing:"border-box"},className:p(n.antLayout,"antLayoutId"),children:[e.jsx(Gn,{children:e.jsxs(Js,{className:p(n.header,"headerId"),children:[e.jsx("div",{className:p(n.headerLeft,"headerLeftId"),onClick:()=>d("/"),children:e.jsx("div",{children:"eSoluGen"})}),e.jsx("div",{className:p(n.headerRight,"headerRightId"),children:e.jsxs("div",{className:n.headerRightContainer,children:[e.jsx("div",{className:n.headerIconBtn,onClick:()=>{window.open(window.location.origin+"/#/app/docs","_blank")},title:"Docs",children:e.jsx("i",{className:"icon icon-manual",style:{fontSize:"17px"}})}),e.jsxs("div",{className:n.headerIconBtn,onClick:Y=>{Y.stopPropagation(),we(!de)},children:[e.jsx("i",{className:"icon icon-notification",style:{fontSize:"17px",transform:be>0?"rotate(45deg)":"none",transition:"transform 0.3s ease"}}),be>0&&e.jsx("span",{className:n.notifBadge})]}),e.jsx("div",{className:n.headerIconBtn,onClick:()=>window.open(window.location.origin+"/#/app/home","_blank"),title:"Ericsson",children:e.jsx("i",{className:"icon icon-econ",style:{fontSize:"17px",color:"inherit"}})}),e.jsx("div",{className:n.userAvatar,style:{backgroundColor:O},onClick:()=>ee(!G),children:J(k)})]})})]})}),e.jsx(Gn,{className:"layoutContentId",children:e.jsxs(Zs,{className:p(n.content,"contentId"),style:{position:"relative"},children:[!oe&&e.jsx("div",{style:{position:"absolute",left:0,top:0,width:"6px",height:"100%",zIndex:100,cursor:"pointer",background:"linear-gradient(to right, rgba(255,50,50,0.4), transparent)",animation:"siderPulse 2s ease-in-out infinite"},onMouseEnter:()=>{Le(!0),Q(!1)},children:e.jsx("style",{children:`
                    @keyframes siderPulse {
                      0%, 100% { opacity: 0.3; }
                      50% { opacity: 1; }
                    }
                  `})}),e.jsx(Qs,{ref:ue,collapsible:!0,collapsedWidth:j==!0&&P==!0?300:oe?50:0,width:j==!0&&P==!1?300:oe?180:0,collapsed:P,onCollapse:Y=>{Q(Y)},style:{overflow:"hidden"},className:p(n.leftPanel,"leftPanelId"),children:j==!0?e.jsx(ca,{in:j,timeout:1500,classNames:n.panelTransition,unmountOnExit:!0,nodeRef:ce,children:e.jsx("div",{ref:ce,className:p(n.settingPanel,"settingPanelId"),children:e.jsx(Co,{onClose:Y=>E(Y),showPanel:j})})}):e.jsx(oi,{activeIndex:u,onNavChange:Z,onHandleJump:ie,collapsed:P,onOpenSysPanel:E,onToggleCollapse:()=>Le(!1)})}),e.jsxs("div",{className:"rightContent",children:[e.jsx("div",{style:{display:u===0?"contents":"none",paddingLeft:"4vw",flex:1,minWidth:0},children:e.jsx(fi,{ref:T,agents:D,prompts:h,collapsed:P,showSystemPanel:j,siderVisible:oe,onNavigateToTools:()=>m(8)})}),u===2&&e.jsx("div",{style:{paddingLeft:"4vw",flex:1,minWidth:0},children:e.jsx(vi,{onHandleJump:ie})}),u===3&&e.jsx("div",{style:{paddingLeft:"4vw",flex:1,minWidth:0},children:e.jsx(Ci,{onHandleJump:ie,agents:D})}),u===6&&e.jsx("div",{style:{paddingLeft:"4vw",flex:1,minWidth:0},children:e.jsx(Ni,{prompts:h,onRefresh:N,onHandleJump:ie})}),u===4&&(["Solu-Group0","Solu-Group101"].includes(y)?e.jsx("div",{style:{paddingLeft:"4vw",flex:1,minWidth:0},children:e.jsx(Ui,{})}):e.jsx(lo,{})),u===5&&(y==="Solu-Group101"?e.jsx("div",{style:{paddingLeft:"4vw",flex:1,minWidth:0,overflowY:"auto",height:"100%"},children:e.jsx(is,{})}):e.jsx(lo,{})),e.jsx("div",{style:{display:u===8?"flex":"none",flex:1,minWidth:0},children:e.jsx(As,{visible:u===8})}),e.jsx("div",{style:{display:u===7?"flex":"none",flex:1,minWidth:0,height:"100%",flexDirection:"column"},children:e.jsx(wr,{visible:u===7})}),e.jsx("div",{style:{display:u===9?"flex":"none",flex:1,minWidth:0,height:"100%",flexDirection:"column",animation:u===9?"pageSlideIn 0.4s ease backwards":"none"},children:e.jsx(Vs,{visible:u===9})}),e.jsx("div",{ref:f,style:{display:u===10?"flex":"none",flex:1,minWidth:0,height:"100%",overflow:"hidden"},children:e.jsx(Ks,{visible:u===10})})]})]})})]}),G&&e.jsx("div",{style:{position:"fixed",top:0,left:0,right:0,bottom:0,backgroundColor:"rgba(0, 0, 0, 0.45)",zIndex:999},onClick:()=>ee(!1)}),e.jsx(ca,{in:G,timeout:300,classNames:n.rightPanelTransition,unmountOnExit:!0,nodeRef:le,children:e.jsx("div",{ref:le,className:p(n.rightPanel,"rightPanelId"),children:e.jsx(Qr,{onClose:Y=>ee(Y),showPanel:G})})}),de&&e.jsx("div",{style:{position:"fixed",top:0,left:0,right:0,bottom:0,backgroundColor:"rgba(0, 0, 0, 0.45)",zIndex:999},onClick:()=>we(!1)}),e.jsx(ca,{in:de,timeout:300,classNames:n.rightPanelTransition,unmountOnExit:!0,nodeRef:me,children:e.jsx("div",{ref:me,className:p(n.rightPanel,"notificationPanelId"),children:e.jsx(ti,{notifications:je})})})]})})}export{il as default};
