import { Form, Input, Checkbox, Button } from "antd";
import { LockOutlined, UserOutlined } from '@ant-design/icons';
import { useTranslation } from "react-i18next";
import { login } from "@/servers/api";
import { setStorage, getStorage, removeStorage } from "@/utils/storage";
import Cookies from "js-cookie";
import Base64 from "@/utils/base64";
import { TOKEN } from "@/utils/config";
import { TOKEN_EXPIRE_TIME } from "@/utils/config";
import { useNavigate } from "react-router-dom";
import { useEffect } from "react";
import { useDispatch } from "react-redux";
import { setUserInfo } from "@/stores/user";
import { cloneDeep } from "lodash";
import { useLoginStyles } from "./style.jsx";

export default function LoginPanel({ styles, loginForm, setErrorMsg, setLoading, onSwitchToRegister, onSwitchToSSO }) {
  const { t } = useTranslation();
  const navigate = useNavigate();
  const dispatch = useDispatch();
  const base64_ins = new Base64();
  const { styles: loginStyles } = useLoginStyles();

  useEffect(() => {
    const isRememberPwd = getStorage("_op_isRemember") === "true";
    loginForm.setFieldsValue({
      username: getStorage("_op_username") || null,
      password: isRememberPwd ? (base64_ins.decode(decodeURIComponent(getStorage("_op_password") || ""))) || "" : "",
      remember: isRememberPwd
    });
    setStorage("_temp_isRemember", isRememberPwd);
    if (!isRememberPwd) {
      loginForm.resetFields(["password"]);
    }
  }, []);

  const saveUserInfo = (result) => {
    try {
      dispatch(setUserInfo(result));
      setStorage("userInfo", JSON.stringify(result));
      setStorage("loginTime", Date.now());
      const info = cloneDeep(result);
      Cookies.set("userInfo", JSON.stringify(info), {
        expires: new Date(Date.now() + TOKEN_EXPIRE_TIME),
      });
    } catch (err) {
      console.error("Fail to read user information!");
      console.error(err);
    }
  };

  const saveUerInfoCache = (username, password, eid, solu_group) => {
    let bool = getStorage("_temp_isRemember") == "true";
    setStorage("_op_isRemember", bool);
    if (bool) {
      setStorage("_op_username", username);
      setStorage("_op_eid", eid);
      setStorage("_op_password", base64_ins.encode(password));
    } else {
      removeStorage("_op_username");
      removeStorage("_op_eid");
      removeStorage("_op_password");
    }
  };

  const handleChange = (e) => {
    setStorage("_temp_isRemember", e.target.checked);
  };

  const checkLowercaseOnly = (rule, value, callback) => {
    if (!value) return callback();
    if (/[A-Z]/.test(value)) {
      return callback(new Error('eid must contain only lowercase letters'));
    }
    callback();
  };

  const eidRules = [
    { required: true, message: 'Please input your eid!', whitespace: true },
    { min: 7, message: 'eid must be exactly 7 characters' },
    { max: 7, message: 'eid must be exactly 7 characters' },
    { validator: checkLowercaseOnly }
  ];

  const onChange = () => setErrorMsg(['']);

  const loginSubmit = async () => {
    const username = loginForm.getFieldValue('username');
    const password = loginForm.getFieldValue('password');

    if (!username || !password) {
      setErrorMsg(["Username or Password wrong, Please check!"]);
      return;
    }
    try {
      setErrorMsg([""]);
      setLoading(true);
      const res = await login({ username, password: base64_ins.encode(password) });
      if (res && res.code === 200) {
        const { status, eid, solu_group, user_name } = res.data;
        if (status === 0) {
          setErrorMsg(["Registration information has been submitted! The eSoluGen team will approve and please try later."]);
          setLoading(false);
        } else {
          saveUerInfoCache(username, password, eid, solu_group);
          const tokenVal = res.data.token || `eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJlYXBhbm9oIiwiYXV0aG9yaXRpZXMiOiJbXSIsImV4cCI6MTc0ODQ1MzQxNH0.EXkuIMyf_jyxLz_0-0QRU2QSFceEDRkANATbGfHKJJbNXSnj4s5kqdhPNiiNRk3C-BILc6nY2pjetFM1dcD6mQ`;
          Cookies.set(TOKEN, tokenVal, { expires: new Date(Date.now() + TOKEN_EXPIRE_TIME) });
          saveUserInfo({ ...res.data, username: user_name });
          window.dispatchEvent(new Event('xterm-restore'));
          navigate("/", { replace: true });
        }
      } else {
        setErrorMsg(["Login failed, Please check your credentials or register firstly."]);
        setLoading(false);
      }
    } catch (err) {
      setErrorMsg(["Login Failed! " + err]);
      setLoading(false);
    }
  };

  return (
    <>
      <div className={loginStyles.loginTitle}>
        <div className="product" style={{ marginBottom: '12px' }}><i className="icon icon-econ" style={{ fontSize: '32px' }} /></div>
        <div className="product" style={{ fontSize: '20px' }}>eSoluGen Authetication</div>
      </div>
      <Form
        name="login"
        initialValues={{ remember: true }}
        className={loginStyles.formContainer}
        onChange={onChange}
        form={loginForm}>
        <Form.Item
          name="username"
          rules={eidRules}
          style={{ marginBottom: '8px' }}
        >
          <Input prefix={<UserOutlined />} placeholder="Username" autoComplete="username" className={loginStyles.inputField} />
        </Form.Item>

        <Form.Item
          name="password"
          rules={[{ required: true, message: 'Please input your password!' }]}
          style={{ marginBottom: '8px' }}
        >
          <Input prefix={<LockOutlined />} type="password" autoComplete="new-password" placeholder="Password" className={loginStyles.inputField} />
        </Form.Item>
        <Form.Item name="remember" valuePropName="checked" style={{ marginBottom: '0' }}>
          <Checkbox
            className={loginStyles.checkbox}
            onChange={(e) => handleChange(e)}
          >
            {t("login.rememberMe")}
          </Checkbox>
        </Form.Item>

        <Form.Item>
          <Button 
            block 
            type="default" 
            htmlType="submit" 
            onClick={() => loginSubmit()} 
            className={loginStyles.submitButton}
          >
            <svg version="1.1" role="img" aria-labelledby="login" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 32 32">
              <title id="login">login</title>
              <path d="M30 4v24h-6v-2h4v-20h-4v-2h6zM14 6l10 10-10 10-1.4-1.4 7.6-7.6h-18.2v-2h18.2l-7.6-7.6 1.4-1.4z" fill="#4CAF50" />
            </svg>
            {t("login.login")}
          </Button>

          <div style={{ marginTop: '10px', fontSize: '12px', color: '#888', lineHeight: '1.5', textAlign: 'center' }}>
            <div style={{ fontWeight: 'bold' }}>Note</div>
            <div>This login is for users with dedicated account access. Regular users please{' '}
              <a 
                onClick={() => {
                  if (onSwitchToSSO) {
                    onSwitchToSSO();
                  }
                }}
                style={{ cursor: 'pointer' }}
              >
                sign in with Microsoft
              </a>.
            </div>
            <div>To become a dedicated user, you can{' '}
              <a 
                onClick={() => {
                  if (onSwitchToRegister) {
                    onSwitchToRegister();
                  }
                }}
                style={{ cursor: 'pointer' }}
              >
                register now
              </a>, but this login method is not recommended.
            </div>
          </div>
        </Form.Item>
      </Form>
    </>
  );
}