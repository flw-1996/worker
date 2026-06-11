import { Button } from "antd";
import { getAzureSSOUrl } from "@/servers/api";
import { useEffect } from "react";
import { useLoginStyles } from "./style.jsx";

export default function LoginSSOPanel({ styles, setErrorMsg, onSwitchToLogin }) {
  const { styles: loginStyles } = useLoginStyles();

  useEffect(() => {
    const ssoError = sessionStorage.getItem('sso_error');
    if (ssoError) {
      let errorMessage = "";
      switch (ssoError) {
        case 'sso_verification_failed':
          errorMessage = "SSO verification failed. Please try again.";
          break;
        case 'sso_verification_error':
          errorMessage = "SSO verification error. Please try again.";
          break;
        default:
          errorMessage = "SSO login failed: " + ssoError;
      }
      setErrorMsg([errorMessage]);
      sessionStorage.removeItem('sso_error');
    }
  }, [setErrorMsg]);

  const handleSSOLogin = async () => {
    try {
      setErrorMsg([""]);
      const response = await getAzureSSOUrl();
      if (response && response.code === 200) {
        window.location.href = response.data.login_url;
      } else {
        setErrorMsg(["Failed to get SSO login URL"]);
      }
    } catch (err) {
      setErrorMsg(["SSO Login Failed! " + err]);
    }
  };

  return (
    <>
      <div className={loginStyles.loginTitle}>
        <div className="product" style={{ marginBottom: '12px' }}><i className="icon icon-econ" style={{ fontSize: '32px' }} /></div>
        <div className="product" style={{ fontSize: '18px' }}>eSoluGen SSO Authentication</div>
      </div>
      <div className={loginStyles.formContainer}>
        <div style={{ textAlign: 'center', marginBottom: '24px', opacity: 0.7, fontSize: '13px', color: '#666' }}>
          Secure enterprise sign-in powered by Microsoft Azure AD
        </div>
        <Button 
          block 
          type="default"
          onClick={handleSSOLogin}
          className={loginStyles.submitButton}
        >
          <svg width="18" height="18" viewBox="0 0 23 23" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M21.5 11.5h-9v-9h9v9z" fill="#f25022"/>
            <path d="M10.5 11.5h-9v-9h9v9z" fill="#00a4ef"/>
            <path d="M10.5 22.5h-9v-9h9v9z" fill="#ffb900"/>
            <path d="M21.5 22.5h-9v-9h9v9z" fill="#7fba00"/>
          </svg>
          SIGN IN WITH MICROSOFT
        </Button>

        <div style={{ marginTop: '20px', fontSize: '11px', color: '#999', lineHeight: '1.6', textAlign: 'center' }}>
          <div>🔒 Enterprise SSO provides secure, seamless access</div>
          <div>using your corporate Microsoft account.</div>
        </div>
      </div>
    </>
  );
}
