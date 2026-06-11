import{y as ge,u as ae,z as fe,h as be,r as x,j as e,F as v,A as O,B as re,G as oe,H as Ie,J as W,a as ce,l as Ae,K as _e,S as de,L as ze,t as we,M as Be,O as Re}from"./vendor-PZX2tW2U.js";import{u as Fe,D as $e}from"./docsComponent-774bwmeO.js";import{g as V,s as z,l as Ve,T as De,a as he,r as ee,b as Oe,c as ke,d as Pe,e as pe,L as me,f as Le,h as Me}from"./index-Bw2v1sdw.js";import{g as Ee,a as Ge,b as ue}from"./bai-DMGpYjii.js";function ye(){var t="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=";this.encode=function(s){var r="",n,a,c,h,f,l,j,b=0;for(s=o(s);b<s.length;)n=s.charCodeAt(b++),a=s.charCodeAt(b++),c=s.charCodeAt(b++),h=n>>2,f=(n&3)<<4|a>>4,l=(a&15)<<2|c>>6,j=c&63,isNaN(a)?l=j=64:isNaN(c)&&(j=64),r=r+t.charAt(h)+t.charAt(f)+t.charAt(l)+t.charAt(j);return r},this.decode=function(s){var r="",n,a,c,h,f,l,j,b=0;for(s=s.replace(/[^A-Za-z0-9+/=]/g,"");b<s.length;)h=t.indexOf(s.charAt(b++)),f=t.indexOf(s.charAt(b++)),l=t.indexOf(s.charAt(b++)),j=t.indexOf(s.charAt(b++)),n=h<<2|f>>4,a=(f&15)<<4|l>>2,c=(l&3)<<6|j,r=r+String.fromCharCode(n),l!=64&&(r=r+String.fromCharCode(a)),j!=64&&(r=r+String.fromCharCode(c));return r=i(r),r};var o=function(s){s=s.replace(/\r\n/g,`
`);for(var r="",n=0;n<s.length;n++){var a=s.charCodeAt(n);a<128?r+=String.fromCharCode(a):a>127&&a<2048?(r+=String.fromCharCode(a>>6|192),r+=String.fromCharCode(a&63|128)):(r+=String.fromCharCode(a>>12|224),r+=String.fromCharCode(a>>6&63|128),r+=String.fromCharCode(a&63|128))}return r},i=function(s){for(var r="",n=0,a,c,h=0;n<s.length;)a=s.charCodeAt(n),a<128?(r+=String.fromCharCode(a),n++):a>191&&a<224?(h=s.charCodeAt(n+1),r+=String.fromCharCode((a&31)<<6|h&63),n+=2):(h=s.charCodeAt(n+1),c=s.charCodeAt(n+2),r+=String.fromCharCode((a&15)<<12|(h&63)<<6|c&63),n+=3);return r}}const se=ge(({token:t})=>({loginTitle:{textAlign:"center",marginBottom:"8px","& .product":{fontFamily:"Broadway",fontSize:"24px",fontWeight:"bold",background:t.homeAccentGradient,WebkitBackgroundClip:"text",WebkitTextFillColor:"transparent",backgroundClip:"text"},"&::after":{content:'""',display:"block",width:"60%",height:"1px",margin:"16px auto 16px",background:`linear-gradient(to right, transparent, ${t.colorPrimary}, transparent)`}},formContainer:{maxWidth:"500px !important",width:"100%"},submitButton:{height:"40px",marginTop:"10px",display:"flex",alignItems:"center",justifyContent:"center",gap:"8px",position:"relative",overflow:"hidden",transition:"transform 0.2s ease, box-shadow 0.2s ease, background 0.3s ease","&:hover":{transform:"translateY(-1px)",boxShadow:"0 4px 14px rgba(32, 178, 170, 0.25)"},"&:active":{transform:"translateY(0) scale(0.98)",boxShadow:"none"}},checkbox:{"&.ant-checkbox-wrapper":{display:"flex",alignItems:"center",color:`${t.colorText} !important`},"& .ant-checkbox":{top:"auto"},"& .ant-checkbox-inner":{backgroundColor:t.colorBgContainer,borderColor:t.colorBorder},"& .ant-checkbox-checked .ant-checkbox-inner":{backgroundColor:t.colorPrimary,borderColor:t.colorPrimary},"& .ant-checkbox-label":{color:`${t.colorText} !important`,paddingLeft:"8px"}},backButton:{height:"40px",marginTop:"10px",display:"flex",alignItems:"center",justifyContent:"center",gap:"8px",backgroundColor:t.colorBgContainer,borderColor:t.colorBorder,color:t.colorText,"&:hover":{backgroundColor:t.colorBgTextHover,borderColor:t.colorPrimary}},flexContainer:{display:"flex",justifyContent:"space-between",alignItems:"center"},inputField:{"& .ant-input":{backgroundColor:t.colorBgContainer,borderColor:t.colorBorder,color:t.colorText,caretColor:t.colorText,transition:"border-color 0.3s ease, box-shadow 0.3s ease"},"& .ant-input::placeholder":{color:t.colorTextPlaceholder},"& .ant-input:focus, & .ant-input-focused":{borderColor:"#20B2AA",boxShadow:"0 0 0 3px rgba(32, 178, 170, 0.15), 0 0 12px rgba(32, 178, 170, 0.1)"},"&.ant-input-affix-wrapper":{transition:"border-color 0.3s ease, box-shadow 0.3s ease"},"&.ant-input-affix-wrapper-focused, &.ant-input-affix-wrapper:focus":{borderColor:"#20B2AA",boxShadow:"0 0 0 3px rgba(32, 178, 170, 0.15), 0 0 12px rgba(32, 178, 170, 0.1)"}},selectField:{"& .ant-select-selector":{backgroundColor:t.colorBgContainer,borderColor:t.colorBorder,color:t.colorText,height:"40px",display:"flex",alignItems:"center"},"& .ant-select-selection-item":{fontSize:"14px"},"& .ant-select-selection-placeholder":{color:t.colorTextPlaceholder,fontSize:"14px"}}}));function He({styles:t,loginForm:o,setErrorMsg:i,setLoading:s,onSwitchToRegister:r,onSwitchToSSO:n}){const{t:a}=ae(),c=fe(),h=be(),f=new ye,{styles:l}=se();x.useEffect(()=>{const d=V("_op_isRemember")==="true";o.setFieldsValue({username:V("_op_username")||null,password:d&&f.decode(decodeURIComponent(V("_op_password")||""))||"",remember:d}),z("_temp_isRemember",d),d||o.resetFields(["password"])},[]);const j=d=>{try{h(Oe(d)),z("userInfo",JSON.stringify(d)),z("loginTime",Date.now());const g=Ae.cloneDeep(d);ce.set("userInfo",JSON.stringify(g),{expires:new Date(Date.now()+he)})}catch(g){console.error("Fail to read user information!"),console.error(g)}},b=(d,g,w,N)=>{let I=V("_temp_isRemember")=="true";z("_op_isRemember",I),I?(z("_op_username",d),z("_op_eid",w),z("_op_password",f.encode(g))):(ee("_op_username"),ee("_op_eid"),ee("_op_password"))},p=d=>{z("_temp_isRemember",d.target.checked)},C=[{required:!0,message:"Please input your eid!",whitespace:!0},{min:7,message:"eid must be exactly 7 characters"},{max:7,message:"eid must be exactly 7 characters"},{validator:(d,g,w)=>{if(!g)return w();if(/[A-Z]/.test(g))return w(new Error("eid must contain only lowercase letters"));w()}}],m=()=>i([""]),R=async()=>{const d=o.getFieldValue("username"),g=o.getFieldValue("password");if(!d||!g){i(["Username or Password wrong, Please check!"]);return}try{i([""]),s(!0);const w=await Ve({username:d,password:f.encode(g)});if(w&&w.code===200){const{status:N,eid:I,solu_group:y,user_name:L}=w.data;if(N===0)i(["Registration information has been submitted! The eSoluGen team will approve and please try later."]),s(!1);else{b(d,g,I,y);const k=w.data.token||"eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJlYXBhbm9oIiwiYXV0aG9yaXRpZXMiOiJbXSIsImV4cCI6MTc0ODQ1MzQxNH0.EXkuIMyf_jyxLz_0-0QRU2QSFceEDRkANATbGfHKJJbNXSnj4s5kqdhPNiiNRk3C-BILc6nY2pjetFM1dcD6mQ";ce.set(De,k,{expires:new Date(Date.now()+he)}),j({...w.data,username:L}),window.dispatchEvent(new Event("xterm-restore")),c("/",{replace:!0})}}else i(["Login failed, Please check your credentials or register firstly."]),s(!1)}catch(w){i(["Login Failed! "+w]),s(!1)}};return e.jsxs(e.Fragment,{children:[e.jsxs("div",{className:l.loginTitle,children:[e.jsx("div",{className:"product",style:{marginBottom:"12px"},children:e.jsx("i",{className:"icon icon-econ",style:{fontSize:"32px"}})}),e.jsx("div",{className:"product",style:{fontSize:"20px"},children:"eSoluGen Authetication"})]}),e.jsxs(v,{name:"login",initialValues:{remember:!0},className:l.formContainer,onChange:m,form:o,children:[e.jsx(v.Item,{name:"username",rules:C,style:{marginBottom:"8px"},children:e.jsx(O,{prefix:e.jsx(re,{}),placeholder:"Username",autoComplete:"username",className:l.inputField})}),e.jsx(v.Item,{name:"password",rules:[{required:!0,message:"Please input your password!"}],style:{marginBottom:"8px"},children:e.jsx(O,{prefix:e.jsx(oe,{}),type:"password",autoComplete:"new-password",placeholder:"Password",className:l.inputField})}),e.jsx(v.Item,{name:"remember",valuePropName:"checked",style:{marginBottom:"0"},children:e.jsx(Ie,{className:l.checkbox,onChange:d=>p(d),children:a("login.rememberMe")})}),e.jsxs(v.Item,{children:[e.jsxs(W,{block:!0,type:"default",htmlType:"submit",onClick:()=>R(),className:l.submitButton,children:[e.jsxs("svg",{version:"1.1",role:"img","aria-labelledby":"login",xmlns:"http://www.w3.org/2000/svg",width:"18",height:"18",viewBox:"0 0 32 32",children:[e.jsx("title",{id:"login",children:"login"}),e.jsx("path",{d:"M30 4v24h-6v-2h4v-20h-4v-2h6zM14 6l10 10-10 10-1.4-1.4 7.6-7.6h-18.2v-2h18.2l-7.6-7.6 1.4-1.4z",fill:"#4CAF50"})]}),a("login.login")]}),e.jsxs("div",{style:{marginTop:"10px",fontSize:"12px",color:"#888",lineHeight:"1.5",textAlign:"center"},children:[e.jsx("div",{style:{fontWeight:"bold"},children:"Note"}),e.jsxs("div",{children:["This login is for users with dedicated account access. Regular users please"," ",e.jsx("a",{onClick:()=>{n&&n()},style:{cursor:"pointer"},children:"sign in with Microsoft"}),"."]}),e.jsxs("div",{children:["To become a dedicated user, you can"," ",e.jsx("a",{onClick:()=>{r&&r()},style:{cursor:"pointer"},children:"register now"}),", but this login method is not recommended."]})]})]})]})]})}function Ue({styles:t,registerForm:o,setErrorMsg:i,setLoading:s,onSwitchToLogin:r}){const{t:n}=ae(),a=new ye,{styles:c}=se(),f=[{required:!0,message:"Please input your eid!",whitespace:!0},{min:7,message:"eid must be exactly 7 characters"},{max:7,message:"eid must be exactly 7 characters"},{validator:(T,C,m)=>{if(!C)return m();if(/[A-Z]/.test(C))return m(new Error("eid must contain only lowercase letters"));m()}}],j=[{required:!0,message:"Please input your password!",whitespace:!0},{max:20,message:"Password must be less than 20 characters"},{validator:(T,C,m)=>{if(!C)return m();const R=/\d/.test(C),d=/[a-zA-Z]/.test(C),g=/[!@#$%^&*(),.?":{}|<>]/.test(C);if(!(C.length>=8))return m(new Error("Password must be at least 8 characters"));if(!R)return m(new Error("Password must contain at least one number"));if(!d)return m(new Error("Password must contain at least one letter"));if(!g)return m(new Error("Password must contain at least one special character"));m()}}],b=()=>i([""]),p=async()=>{try{await o.validateFields()}catch{i(["Please fix the validation errors above"]);return}const T=o.getFieldValue("eid"),C=o.getFieldValue("email"),m=o.getFieldValue("user_name"),R=o.getFieldValue("solu_group"),d=a.encode(o.getFieldValue("password"));try{const w=[{valid:/^[a-z]{7}$/.test(T),message:" EID must be exactly 7 letters (a-z) "},{valid:C.toLowerCase().endsWith("@ericsson.com"),message:" Email must end with @ericsson.com "},{valid:m.length>=3&&m.length<=15,message:" Username must be 3-15 characters "},{valid:!!R,message:" Agent Group cannot be empty "}].filter(I=>!I.valid).map(I=>I.message);if(w.length>0)return i(w),!1;i([""]),s(!0);const N=await ke({eid:T,user_name:m,email:C,solu_group:R,password:d});if(N&&N.code===200){const{eid:I,email:y,user_name:L,status:k,solu_group:J}=N.data;T===I&&C===y&&m===L&&J===R?k===0?i(["Registration information has been submitted! The eSoluGen team will review and please login for try."]):k===1&&i(["Your account information has been updated and please login for try."]):i(["Registration information submitted failed, Please contact eSoluGen team!"])}else i(["Registration failed, Please contact eSoluGen team!"])}catch(g){i([`Registration failed: ${g}`])}finally{setTimeout(()=>s(!1),1e3)}};return e.jsxs(e.Fragment,{children:[e.jsx("div",{className:c.loginTitle,children:e.jsx("div",{className:"product",children:"eSoluGen Registration"})}),e.jsxs(v,{name:"register",className:c.formContainer,onChange:b,form:o,scrollToFirstError:!0,children:[e.jsx(v.Item,{name:"eid",rules:f,children:e.jsx(O,{prefix:e.jsx(re,{}),placeholder:"Signum",className:c.inputField})}),e.jsx(v.Item,{name:"password",rules:j,hasFeedback:!0,children:e.jsx(O.Password,{prefix:e.jsx(oe,{}),placeholder:"Password",className:c.inputField})}),e.jsx(v.Item,{name:"confirm",dependencies:["password"],hasFeedback:!0,rules:[...j,({getFieldValue:T})=>({validator(C,m){return!m||T("password")===m?Promise.resolve():Promise.reject(new Error("The new password that you entered do not match!"))}})],children:e.jsx(O.Password,{prefix:e.jsx(oe,{}),placeholder:"Confirm Password",className:c.inputField})}),e.jsx(v.Item,{name:"user_name",rules:[{required:!0,message:"Please enter your name!"},{min:3,message:"Name must be at least 2 characters"},{max:15,message:"Name cannot exceed 15 characters"}],children:e.jsx(O,{prefix:e.jsx(re,{}),placeholder:"Name",className:c.inputField})}),e.jsx(v.Item,{name:"email",rules:[{type:"email",message:"The input is not valid E-mail!"},{required:!0,message:"Please input your E-mail!"},{pattern:/^[a-zA-Z0-9._%+-]+@(ericsson\.com)$/,message:"Email must be from @ericsson.com domain!"}],children:e.jsx(O,{prefix:e.jsx(_e,{}),placeholder:"E-mail",className:c.inputField})}),e.jsx(v.Item,{name:"solu_group",rules:[{required:!0,message:"Please input the agent-group you want to use!"}],children:e.jsx(de,{prefix:e.jsx(ze,{}),size:"large",placeholder:"Agent Group",className:c.selectField,children:e.jsx(de.Option,{value:"Solu-Group1",children:"Group-1(Consumer)"},1)})}),e.jsx(v.Item,{children:e.jsxs(W,{block:!0,type:"default",htmlType:"submit",onClick:()=>p(),style:{height:"40px",marginTop:"10px",display:"flex",alignItems:"center",justifyContent:"center",gap:"8px"},children:[e.jsxs("svg",{xmlns:"http://www.w3.org/2000/svg",role:"img","aria-labelledby":"request-access",width:"18",height:"18",viewBox:"0 0 32 32",children:[e.jsx("title",{id:"request-access",children:"request access"}),e.jsx("path",{d:"m5.302 28.7 2.656-2.656H19.04l8.762-8.768a.884.884 0 0 0 .294-.659l-.002-.054v.002-.017a.981.981 0 0 0-.292-.699.995.995 0 0 0-.712-.298h-.008a.995.995 0 0 0-.712.298l-4.38 4.38c.079.222.124.479.124.745v.015-.001a3.044 3.044 0 0 1-3.027 3.03h-7.081V22h7.08l.06.002a1 1 0 0 0 .196-1.981l-.006-.001a.484.484 0 0 0-.207-.046l-.045.002h.002H8.972a1.23 1.23 0 0 0-.554.171l.006-.003-.292.3-1.858 1.894L4.212 24.4l-1.434-1.434 4.088-4.088.212-.2a2.865 2.865 0 0 1 1.901-.716h.039-.002 10.132c.649 0 1.246.226 1.715.604l-.005-.004 4.082-4.09a3.142 3.142 0 0 1 2.148-.884h.002a3.05 3.05 0 0 1 2.15.884c.53.558.855 1.315.855 2.147s-.326 1.589-.857 2.148l.001-.001-9.312 9.31H8.803l-2.062 2.07zM5.994 8v-.02a4 4 0 0 1 7.872-1.008l.006.028H24v5h-2V9h-2v3h-2V9h-4.126a4.008 4.008 0 0 1-3.878 3.02 4 4 0 0 1-4-4v-.021V8zm2.07 0a1.938 1.938 0 1 0 1.938-1.938H10c-1.07 0-1.938.868-1.938 1.938v.002z",fill:"#2196F3"})]}),n("login.register")]})}),e.jsx(v.Item,{children:e.jsxs(W,{block:!0,type:"default",onClick:()=>{i([""]),r&&r()},style:{height:"40px",marginTop:"10px",display:"flex",alignItems:"center",justifyContent:"center",gap:"8px"},children:[e.jsxs("svg",{version:"1.1",role:"img","aria-labelledby":"login",xmlns:"http://www.w3.org/2000/svg",width:"18",height:"18",viewBox:"0 0 32 32",children:[e.jsx("title",{id:"login",children:"login"}),e.jsx("path",{d:"M30 4v24h-6v-2h4v-20h-4v-2h6zM14 6l10 10-10 10-1.4-1.4 7.6-7.6h-18.2v-2h18.2l-7.6-7.6 1.4-1.4z",fill:"#4CAF50"})]}),"Back to Login"]})})]})]})}function Ze({styles:t,setErrorMsg:o,onSwitchToLogin:i}){const{styles:s}=se();x.useEffect(()=>{const n=sessionStorage.getItem("sso_error");if(n){let a="";switch(n){case"sso_verification_failed":a="SSO verification failed. Please try again.";break;case"sso_verification_error":a="SSO verification error. Please try again.";break;default:a="SSO login failed: "+n}o([a]),sessionStorage.removeItem("sso_error")}},[o]);const r=async()=>{try{o([""]);const n=await Pe();n&&n.code===200?window.location.href=n.data.login_url:o(["Failed to get SSO login URL"])}catch(n){o(["SSO Login Failed! "+n])}};return e.jsxs(e.Fragment,{children:[e.jsxs("div",{className:s.loginTitle,children:[e.jsx("div",{className:"product",style:{marginBottom:"12px"},children:e.jsx("i",{className:"icon icon-econ",style:{fontSize:"32px"}})}),e.jsx("div",{className:"product",style:{fontSize:"18px"},children:"eSoluGen SSO Authentication"})]}),e.jsxs("div",{className:s.formContainer,children:[e.jsx("div",{style:{textAlign:"center",marginBottom:"24px",opacity:.7,fontSize:"13px",color:"#666"},children:"Secure enterprise sign-in powered by Microsoft Azure AD"}),e.jsxs(W,{block:!0,type:"default",onClick:r,className:s.submitButton,children:[e.jsxs("svg",{width:"18",height:"18",viewBox:"0 0 23 23",fill:"none",xmlns:"http://www.w3.org/2000/svg",children:[e.jsx("path",{d:"M21.5 11.5h-9v-9h9v9z",fill:"#f25022"}),e.jsx("path",{d:"M10.5 11.5h-9v-9h9v9z",fill:"#00a4ef"}),e.jsx("path",{d:"M10.5 22.5h-9v-9h9v9z",fill:"#ffb900"}),e.jsx("path",{d:"M21.5 22.5h-9v-9h9v9z",fill:"#7fba00"})]}),"SIGN IN WITH MICROSOFT"]}),e.jsxs("div",{style:{marginTop:"20px",fontSize:"11px",color:"#999",lineHeight:"1.6",textAlign:"center"},children:[e.jsx("div",{children:"🔒 Enterprise SSO provides secure, seamless access"}),e.jsx("div",{children:"using your corporate Microsoft account."})]})]})]})}const Ye=ge(({token:t,css:o})=>({container:o`
            display: flex;
            flex-direction: column;
            height: calc(100vh - 46px);
            background: transparent;
            padding: 48px 40px 24px;
            box-sizing: border-box;
            overflow-y: auto;
            position: relative;
            z-index: 1;
            scrollbar-width: thin;
            scrollbar-color: ${t.colorBorder} transparent;
            &::-webkit-scrollbar { width: 4px; }
            &::-webkit-scrollbar-track { background: transparent; }
            &::-webkit-scrollbar-thumb { background: ${t.colorBorder}; border-radius: 4px; }
        `,content:o`
            text-align: center;
            max-width: 820px;
            margin: 0 auto;
            width: 100%;
            position: relative;
            z-index: 1;
            animation: welcomeFadeIn 0.6s ease-out;
            @keyframes welcomeFadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to   { opacity: 1; transform: translateY(0); }
            }
        `,badge:o`
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 5px 14px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            background: ${t.homeAccentColor}15;
            border: 1px solid ${t.homeAccentColor}40;
            color: ${t.homeAccentColor};
            margin-bottom: 20px;
        `,title:o`
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 2px;
            margin-bottom: 14px;
            user-select: none;
        `,titleLine1:o`
            font-size: 28px;
            font-weight: 300;
            letter-spacing: -0.5px;
            font-family: 'Inter', 'Space Grotesk', sans-serif;
            color: ${t.colorTextSecondary};
        `,titleLine2:o`
            font-size: 36px;
            font-weight: 800;
            letter-spacing: -1.5px;
            font-family: 'Inter', 'Space Grotesk', sans-serif;
            color: ${t.pageHeaderTitleColor};
            line-height: 1.1;
        `,subtitle:o`
            font-size: 14px;
            font-family: 'Inter', sans-serif;
            color: ${t.colorTextSecondary};
            margin-bottom: 32px;
            line-height: 1.7;
            letter-spacing: 0.01em;
            max-width: 480px;
            margin-left: auto;
            margin-right: auto;
        `,statsRow:o`
            display: flex;
            justify-content: center;
            gap: 8px;
            margin-bottom: 32px;
            flex-wrap: wrap;
        `,statItem:o`
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 10px 18px;
            border-radius: 12px;
            background: ${t.colorBgContainer};
            border: 1px solid ${t.colorBorder};
            transition: all 0.2s ease;
            text-align: left;
            &:hover {
                border-color: ${t.homeAccentColor}60;
                background: ${t.homeAccentColor}08;
                transform: translateY(-2px);
                box-shadow: 0 4px 12px ${t.homeAccentColor}18;
            }
        `,statIcon:o`
            font-size: 20px;
            line-height: 1;
        `,statValue:o`
            font-size: 13px;
            font-weight: 700;
            color: ${t.colorText};
            line-height: 1.3;
        `,statLabel:o`
            font-size: 11px;
            color: ${t.colorTextSecondary};
            line-height: 1.2;
        `,sectionDivider:o`
            width: 100%;
            height: 1px;
            background: linear-gradient(90deg, transparent, ${t.colorBorder}, transparent);
            margin: 24px 0;
        `,features:o`
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin-bottom: 8px;
        `,featureCard:o`
            padding: 16px;
            background: ${t.colorBgContainer};
            border-radius: 12px;
            border: 1px solid ${t.colorBorder};
            display: flex;
            align-items: flex-start;
            gap: 12px;
            animation: welcomeFadeIn 0.5s ease-out both;
            transition: border-color 0.2s, box-shadow 0.2s;
            &:hover {
                border-color: ${t.homeAccentColor}50;
                box-shadow: 0 4px 16px ${t.homeAccentColor}12;
            }
        `,featureIconWrap:o`
            font-size: 20px;
            width: 36px;
            height: 36px;
            border-radius: 8px;
            background: ${t.homeAccentColor}12;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        `,featureTitle:o`
            font-size: 13px;
            font-weight: 700;
            color: ${t.colorText};
            margin: 0 0 4px;
            font-family: 'Inter', sans-serif;
        `,featureDesc:o`
            font-size: 11px;
            color: ${t.colorTextSecondary};
            line-height: 1.6;
            margin: 0;
            font-family: 'Inter', sans-serif;
        `,grid:o`
            display: flex;
            justify-content: center;
            gap: 16px;
            flex-wrap: wrap;
        `,card:o`
            padding: 24px;
            background: ${t.colorBgContainer};
            border-radius: 16px;
            border: 1px solid ${t.colorBorder};
            text-align: left;
            box-sizing: border-box;
            width: 360px;
            display: flex;
            flex-direction: column;
            gap: 16px;
            position: relative;
            overflow: hidden;
            transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
            box-shadow: 0 2px 12px ${t.homeAccentColor}0a;

            &::before {
                content: '';
                position: absolute;
                top: 0; left: 0; right: 0;
                height: 2px;
                background: linear-gradient(90deg, ${t.homeAccentColor}, ${t.homeAccentColor}60);
            }

            &:hover {
                border-color: ${t.homeAccentColor}50;
                box-shadow: 0 12px 32px ${t.homeAccentColor}20;
            }
        `,cardHeader:o`
            display: flex;
            align-items: center;
            gap: 14px;
        `,cardIcon:o`
            font-size: 32px;
            line-height: 1;
            flex-shrink: 0;
        `,cardTitle:o`
            color: ${t.colorText};
            margin: 0 0 3px;
            font-size: 16px;
            font-weight: 700;
            font-family: 'Inter', sans-serif;
        `,cardText:o`
            color: ${t.colorTextSecondary};
            margin: 0;
            font-size: 12px;
            line-height: 1.5;
            font-family: 'Inter', sans-serif;
        `,urlContainer:o`
            display: flex;
            align-items: center;
            gap: 8px;
            border-radius: 10px;
            border: 1px solid ${t.colorBorder};
            padding: 10px 12px;
            background: ${t.colorBgLayout};
        `,urlContent:o`
            overflow-x: auto;
            flex: 1;
            scrollbar-width: none;
            &::-webkit-scrollbar { display: none; }
        `,urlCode:o`
            white-space: nowrap;
            font-family: monospace;
            font-size: 11px;
            color: ${t.colorTextSecondary};
        `,btnGroup:o`
            flex-shrink: 0;
            display: flex;
            gap: 6px;
            align-items: center;
        `,iconBtn:o`
            display: flex;
            height: 30px;
            width: 30px;
            align-items: center;
            justify-content: center;
            border-radius: 8px;
            border: none;
            background: ${t.colorBgContainer};
            color: ${t.colorTextSecondary};
            cursor: pointer;
            transition: all 0.2s;
            &:hover {
                background: ${t.homeAccentColor}15;
                border-color: ${t.homeAccentColor}50;
                color: ${t.homeAccentColor};
            }
        `,primaryBtn:o`
            height: 30px;
            padding: 0 14px;
            border-radius: 8px;
            border: none;
            background: ${t.homeBtnBg};
            color: ${t.homeBtnTextColor};
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
            span { color: ${t.homeBtnTextColor}; -webkit-text-fill-color: ${t.homeBtnTextColor}; }
            &:hover { opacity: 0.88; transform: translateY(-1px); }
        `,loginButton:o`
            width: 100%;
            height: 42px;
            border-radius: 10px;
            border: none;
            background: ${t.homeBtnBg};
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.2s;
            span { color: ${t.homeBtnTextColor}; -webkit-text-fill-color: ${t.homeBtnTextColor}; }
            &:hover { opacity: 0.88; transform: translateY(-1px); box-shadow: 0 4px 14px ${t.homeAccentColor}40; }
        `})),{useToken:We}=we,te="https://ericsson.sharepoint.com/sites/PEG2AISite/SitePages/SoluGen.aspx?xsdata=MDV8MDJ8fGQ5ODk3OTM2MWUzNjRhMGM2M2UxMDhkZGQ0YzAzZDdhfDkyZTg0Y2ViZmJmZDQ3YWJiZTUyMDgwYzZiODc5NTNmfDB8MHw2Mzg5MDA2NDQyODY3MTg5NDV8VW5rbm93bnxWR1ZoYlhOVFpXTjFjbWwwZVZObGNuWnBZMlY4ZXlKRFFTSTZJbFJsWVcxelgwRlVVRk5sY25acFkyVmZVMUJQVEU5R0lpd2lWaUk2SWpBdU1DNHdNREF3SWl3aVVDSTZJbGRwYmpNeUlpd2lRVTRpT2lKUGRHaGxjaUlzSWxkVUlqb3hNWDA9fDF8TDJOb1lYUnpMekU1T21WbU56RTJOell5WWpKaU56UTVZalU0T0RVNU5HVm1aamc0Tm1ObVl6azNRSFJvY21WaFpDNTJNaTl0WlhOellXZGxjeTh4TnpVME5EWTNOakkzTmpBNXxlZTY4ZTM0NmE3Y2M0YTJiNjNlMTA4ZGRkNGMwM2Q3YXwyM2Y4NWU1ZTAxYzU0YjIxYjJkZDQ4ZWE4ZmVlNTljNw%3D%3D&sdata=NUQ3eTZ5dnM4bkgxaFkvMUU0aTBObGplL1k0OXpBZy91R2VURHhxQXRHVT0%3D&ovuser=92e84ceb-fbfd-47ab-be52-080c6b87953f%2Cskyler.ma%40ericsson.com&OR=Teams-HL&CT=1754467742904&clickparams=eyJBcHBOYW1lIjoiVGVhbXMtRGVza3RvcCIsIkFwcFZlcnNpb24iOiI0OS8yNTA3MDMxODgwOSIsIkhhc0ZlZGVyYXRlZFVzZXIiOmZhbHNlfQ%3D%3D",Je="https://teams.microsoft.com/l/channel/19%3Aeee9e52c88524567bc93ebb3ed4d4bd9%40thread.tacv2/AI-Community%20Kiro%20CLI%20Agents%20Users?groupId=47a2e146-1483-4999-807d-52b33c7f3fa2&tenantId=92e84ceb-fbfd-47ab-be52-080c6b87953f",Xe=[{icon:"🤖",label:"AI Agents",value:null},{icon:"⚡",label:"Model APIs",value:"EricAI · KiroCLI"},{icon:"💬",label:"Support Channel",value:"Teams",link:Je},{icon:"📚",label:"Docs",value:"View Docs",nav:!0}];function Ke({styles:t,onClose:o,onDocs:i}){const s=We(),{styles:r}=Ye(),[n,a]=x.useState(!1),[c,h]=x.useState("...");x.useEffect(()=>{Ee().then(p=>{(p==null?void 0:p.code)===200&&h(p.data)}).catch(()=>{})},[]);const f=Xe.map(p=>p.label==="AI Agents"?{...p,value:String(c)}:p),l=async()=>{try{await navigator.clipboard.writeText(te),a(!0),setTimeout(()=>a(!1),2e3)}catch(p){console.error("Failed to copy: ",p)}},j=()=>{o&&o()},b=()=>{window.open(te,"_blank")};return e.jsxs("div",{className:r.container,children:[e.jsx("div",{style:{position:"absolute",top:"20px",left:"20px",zIndex:2},children:e.jsx("i",{className:"icon icon-econ",style:{fontSize:"28px",background:s.token.headerLogoGradient,WebkitBackgroundClip:"text",WebkitTextFillColor:"transparent"}})}),e.jsxs("div",{className:r.content,children:[e.jsx("div",{className:r.badge,children:"✦ Agentic AI Platform"}),e.jsxs("h1",{className:r.title,children:[e.jsx("span",{className:r.titleLine1,children:"Solution Generation"}),e.jsx("span",{className:r.titleLine2,children:"Agentic AI"})]}),e.jsx("p",{className:r.subtitle,children:"Your AI-powered solution generation platform for telecom engineering"}),e.jsx("div",{className:r.statsRow,children:f.map((p,T)=>e.jsxs("div",{className:r.statItem,onClick:p.link?()=>window.open(p.link,"_blank"):p.nav?i:void 0,style:{cursor:p.link||p.nav?"pointer":"default"},children:[e.jsx("span",{className:r.statIcon,children:p.icon}),e.jsxs("div",{children:[e.jsx("div",{className:r.statValue,children:p.value}),e.jsx("div",{className:r.statLabel,children:p.label})]})]},T))}),e.jsx("div",{className:r.sectionDivider}),e.jsxs("div",{className:r.grid,children:[e.jsxs("div",{className:r.card,children:[e.jsxs("div",{className:r.cardHeader,children:[e.jsx("span",{className:r.cardIcon,children:"🏛️"}),e.jsxs("div",{children:[e.jsx("h3",{className:r.cardTitle,children:"eSoluGen Hub"}),e.jsx("p",{className:r.cardText,children:"Watch demo & explore resources"})]})]}),e.jsxs("div",{className:r.urlContainer,children:[e.jsx("div",{className:r.urlContent,children:e.jsx("code",{className:r.urlCode,children:te})}),e.jsxs("div",{className:r.btnGroup,children:[e.jsx("button",{className:r.iconBtn,onClick:l,title:"Copy",children:n?e.jsx("svg",{width:"16",height:"16",viewBox:"0 0 24 24",fill:"none",children:e.jsx("path",{d:"M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41L9 16.17z",fill:"currentColor"})}):e.jsxs("svg",{width:"16",height:"16",viewBox:"0 0 21 21",fill:"none",children:[e.jsx("path",{d:"M7.96875 3.75C7.96875 2.50736 8.97611 1.5 10.2188 1.5H17.25C18.4926 1.5 19.5 2.50736 19.5 3.75V10.7812C19.5 12.0239 18.4926 13.0312 17.25 13.0312H13.7344V14.5312H17.25C19.3211 14.5312 21 12.8523 21 10.7812V3.75C21 1.67893 19.3211 0 17.25 0H10.2188C8.14768 2.90759e-07 6.46875 1.67893 6.46875 3.75V7.26562H7.96875V3.75Z",fill:"currentColor"}),e.jsx("path",{d:"M1.5 10.2188C1.5 8.97611 2.50736 7.96875 3.75 7.96875H10.7812C12.0239 7.96875 13.0312 8.97611 13.0312 10.2188V17.25C13.0312 18.4926 12.0239 19.5 10.7812 19.5H3.75C2.50736 19.5 1.5 18.4926 1.5 17.25V10.2188ZM0 17.25C1.41957e-07 19.3211 1.67893 21 3.75 21H10.7812C12.8523 21 14.5312 19.3211 14.5312 17.25V10.2188C14.5312 8.14768 12.8523 6.46875 10.7812 6.46875H3.75C1.67893 6.46875 3.69946e-08 8.14768 0 10.2188V17.25Z",fill:"currentColor"})]})}),e.jsx("button",{className:r.primaryBtn,onClick:b,children:e.jsx("span",{children:"Go →"})})]})]})]}),e.jsxs("div",{className:r.card,children:[e.jsxs("div",{className:r.cardHeader,children:[e.jsx("span",{className:r.cardIcon,children:"🚀"}),e.jsxs("div",{children:[e.jsx("h3",{className:r.cardTitle,children:"Get Started"}),e.jsx("p",{className:r.cardText,children:"Sign in to access your workspace"})]})]}),e.jsx("button",{className:r.loginButton,onClick:j,children:e.jsx("span",{children:"Sign In →"})})]})]})]})]})}const{Header:Qe}=Re,{useToken:qe}=we,xe="DARK_VARIANT_KEY";function st(){const{t,i18n:o}=ae(),i=fe(),s=Be(),r=be(),n=V(pe)||"dark";V("DARK_VARIANT_KEY");const a=V(me)||"en-EN",[c,h]=x.useState(!1),[f,l]=x.useState(!0),[j,b]=x.useState(!1),[p,T]=x.useState(!1),[C,m]=x.useState("idle"),[R,d]=x.useState("login"),g=()=>f?"sso":c?"register":"login",w=()=>{const u={transition:"all 0.3s cubic-bezier(0.68, -0.55, 0.265, 1.55)",width:"100%",willChange:"transform, opacity"};switch(C){case"exit":return{...u,opacity:0,transform:"translateY(-12px) scale(0.97)"};case"enter":return{...u,opacity:0,transform:"translateY(12px) scale(0.97)"};default:return{...u,opacity:1,transform:"translateY(0) scale(1)"}}},N=u=>{m("exit"),b(!0),setTimeout(()=>{u(),d(g()),m("enter"),setTimeout(()=>{m("idle"),b(!1)},250)},250)},I=qe(),{styles:y}=Fe(I),[L]=v.useForm(),[k]=v.useForm(),[J,B]=x.useState([""]),[et,D]=x.useState(!1),[M,ne]=x.useState(new Map),[G,X]=x.useState(!1),A=s.pathname.split("/").pop()||"home",[K,ve]=x.useState(A),[ie,F]=x.useState("idle");x.useEffect(()=>{if(K!==A){F("exit"),D(!0);const u=setTimeout(()=>{ve(A),F("enter");const H=setTimeout(()=>{F("idle"),D(!1)},150);return()=>clearTimeout(H)},150);return()=>clearTimeout(u)}},[A,K]);const Ce=x.useCallback(()=>{z(pe,n);const u=V(xe);!u&&u!=="0"&&z(xe,"0"),document.body.className=n,r(Le(n)),z(me,a),o.changeLanguage(a),r(Me(a))},[r,o,n,a]),je=x.useCallback(async()=>{if(G||M.size>0)return;const u=sessionStorage.getItem("docs_cache"),H=sessionStorage.getItem("docs_cache_timestamp"),Ne=6*60*60*1e3;if(u&&H&&Date.now()-parseInt(H)<Ne)try{const $=JSON.parse(u),U=new Map($);ne(U),X(!0);return}catch($){console.error("Failed to parse cached docs:",$)}X(!0);try{const $=await Ge();if($.code===200){const U=$.data,Z=new Map,le=U.filter(S=>S.name==="Introduction"||S.name==="Getting Started"||S.name==="README"),Q=U.filter(S=>!le.includes(S));for(const S of le)try{const P=await ue({file:S.path});if(P.code===200){let _=P.data;_=_.replace(/^---[\s\S]*?---\n?/,""),_=_.replace(/\\n/g,`
`),Z.set(S.path,_)}}catch(P){console.error(`Failed to preload priority file ${S.path}:`,P)}const q=3;for(let S=0;S<Q.length;S+=q){const P=Q.slice(S,S+q);await Promise.all(P.map(async _=>{try{const Y=await ue({file:_.path});if(Y.code===200){let E=Y.data;E=E.replace(/^---[\s\S]*?---\n?/,""),E=E.replace(/\\n/g,`
`),Z.set(_.path,E)}}catch(Y){console.error(`Failed to preload ${_.path}:`,Y)}})),S+q<Q.length&&await new Promise(_=>setTimeout(_,20))}sessionStorage.setItem("docs_cache",JSON.stringify([...Z])),sessionStorage.setItem("docs_cache_timestamp",Date.now().toString()),ne(Z)}}catch($){console.error("Failed to preload docs:",$),X(!1)}},[G,M.size]);x.useEffect(()=>{Ce()},[]),x.useEffect(()=>{sessionStorage.getItem("sso_error")&&(l(!0),h(!1))},[]),x.useEffect(()=>{if(!G&&M.size===0){const u=setTimeout(()=>{je()},200);return()=>clearTimeout(u)}},[G,M.size]);const Se=()=>{const u={transition:"all 0.25s cubic-bezier(0.25, 0.46, 0.45, 0.94)",width:"100%",height:"100%",willChange:"transform, opacity, filter"};switch(ie){case"exit":return{...u,opacity:0,transform:"translateX(-40px) scale(0.96)",filter:"blur(3px)"};case"enter":return{...u,opacity:0,transform:"translateX(40px) scale(0.96)",filter:"blur(3px)"};default:return{...u,opacity:1,transform:"translateX(0) scale(1)",filter:"blur(0px)"}}},Te=()=>{const u=ie==="enter"?A:K;return u==="docs"?e.jsx($e,{styles:y,docsCache:M}):u==="login"?e.jsx("div",{style:{display:"flex",justifyContent:"center",alignItems:"center",paddingBottom:"80px",height:"100%"},children:e.jsxs("div",{style:{width:"350px",position:"relative"},children:[e.jsx("div",{style:w(),children:f?e.jsx(Ze,{styles:y,setErrorMsg:B,onSwitchToLogin:()=>{N(()=>{l(!1),h(!1),B([""])})}}):c?e.jsx(Ue,{styles:y,registerForm:k,setErrorMsg:B,setLoading:T,onSwitchToLogin:()=>{N(()=>{h(!1),l(!1),B([""])})}}):e.jsx(He,{styles:y,loginForm:L,setErrorMsg:B,setLoading:T,onSwitchToRegister:()=>{N(()=>{h(!0),l(!1),B([""])})},onSwitchToSSO:()=>{N(()=>{l(!0),h(!1),B([""])})}})}),e.jsx(v.Item,{style:{textAlign:"center"},children:e.jsx(v.ErrorList,{errors:J,className:"warning",style:{color:"#ff7875"}})})]})}):e.jsx(Ke,{styles:y,onClose:()=>{F("exit"),D(!0),setTimeout(()=>i("/app/login"),150)},onDocs:()=>{F("exit"),D(!0),setTimeout(()=>i("/app/docs"),150)}})};return e.jsxs("div",{className:y.aiBg,children:[e.jsxs(Qe,{className:y.header,children:[e.jsx("div",{className:y.headerLeft,children:e.jsx("div",{children:"eSoluGen"})}),e.jsxs("div",{className:y.headerCenter,children:[e.jsx("div",{className:`${y.cliButton} ${A==="home"?"active":""}`,onClick:()=>{A!=="home"&&(F("exit"),D(!0),setTimeout(()=>i("/app/home"),150))},style:{userSelect:"none"},children:"HOME"}),e.jsx("div",{className:`${y.cliButton} ${A==="docs"?"active":""}`,onClick:()=>{A!=="docs"&&(F("exit"),D(!0),setTimeout(()=>i("/app/docs"),150))},style:{userSelect:"none"},children:"DOCS"})]}),e.jsx("div",{className:y.headerRight,children:e.jsx("div",{className:y.headerRightContainer,children:e.jsx("div",{className:y.userAvatar,onClick:()=>{A==="login"?N(()=>{f?(l(!1),h(!1)):(l(!0),h(!1)),B([""])}):(F("exit"),D(!0),h(!1),l(!0),setTimeout(()=>i("/app/login"),150),B([""]))},style:{backgroundColor:"#28a745",cursor:"pointer",userSelect:"none"},children:A==="login"?f?"Sign in":"SSO Login":"Sign in"})})})]}),e.jsxs("div",{style:{position:"relative",height:"calc(100vh - 46px)",overflow:"hidden"},children:[e.jsx("div",{style:Se(),children:Te()}),e.jsxs("div",{style:{position:"absolute",bottom:"16px",left:0,right:0,textAlign:"center",fontSize:"10px",color:"#999",lineHeight:"1.6",zIndex:1},children:[e.jsx("div",{children:"© Ericsson AB 2025-2026 - All Rights Reserved."}),e.jsx("div",{children:"No part of this software may be reproduced in any form without the written permission of the copyright holder."})]})]})]})}export{st as default};
