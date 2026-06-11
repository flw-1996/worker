import { Form, Input, Button, Select } from "antd";
import { UserOutlined, LockOutlined, MailOutlined, TeamOutlined } from '@ant-design/icons';
import { useTranslation } from "react-i18next";
import { register } from "@/servers/api";
import Base64 from "@/utils/base64";
import { useLoginStyles } from "./style.jsx";

export default function RegisterPanel({ styles, registerForm, setErrorMsg, setLoading, onSwitchToLogin }) {
  const { t } = useTranslation();
  const base64_ins = new Base64();
  const { styles: loginStyles } = useLoginStyles();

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

  const checkPasswordStrength = (rule, value, callback) => {
    if (!value) return callback();
    
    const hasNumber = /\d/.test(value);
    const hasLetter = /[a-zA-Z]/.test(value);
    const hasSpecial = /[!@#$%^&*(),.?":{}|<>]/.test(value);
    const isLongEnough = value.length >= 8;
    
    if (!isLongEnough) {
      return callback(new Error('Password must be at least 8 characters'));
    }
    if (!hasNumber) {
      return callback(new Error('Password must contain at least one number'));
    }
    if (!hasLetter) {
      return callback(new Error('Password must contain at least one letter'));
    }
    if (!hasSpecial) {
      return callback(new Error('Password must contain at least one special character'));
    }
    callback();
  };

  const pwdRules = [
    { required: true, message: 'Please input your password!', whitespace: true },
    { max: 20, message: 'Password must be less than 20 characters' },
    { validator: checkPasswordStrength }
  ];

  const onChange = () => setErrorMsg(['']);

  const registerSubmit = async () => {
    try {
      await registerForm.validateFields();
    } catch (errorInfo) {
      setErrorMsg(['Please fix the validation errors above']);
      return;
    }

    const eid = registerForm.getFieldValue('eid');
    const email = registerForm.getFieldValue('email');
    const user_name = registerForm.getFieldValue('user_name');
    const solu_group = registerForm.getFieldValue('solu_group');
    const password = base64_ins.encode(registerForm.getFieldValue('password'));
    
    try {
      const rules = [
        { valid: /^[a-z]{7}$/.test(eid), message: ' EID must be exactly 7 letters (a-z) ' },
        { valid: email.toLowerCase().endsWith('@ericsson.com'), message: ' Email must end with @ericsson.com ' },
        { valid: user_name.length >= 3 && user_name.length <= 15, message: ' Username must be 3-15 characters ' },
        { valid: !!solu_group, message: ' Agent Group cannot be empty ' }
      ];
      const invalidMessages = rules.filter(rule => !rule.valid).map(rule => rule.message);
      if (invalidMessages.length > 0) {
        setErrorMsg(invalidMessages);
        return false;
      }
      
      setErrorMsg([""]);
      setLoading(true);
      const res = await register({ eid, user_name, email, solu_group, password });
      if (res && res.code === 200) {
        const { eid: update_eid, email: update_email, user_name: update_user_name, status: update_status, solu_group: update_group } = res.data;
        
        if (eid === update_eid && email === update_email && user_name === update_user_name && update_group === solu_group) {
          if (update_status === 0) {
            setErrorMsg(["Registration information has been submitted! The eSoluGen team will review and please login for try."]);
          } else if (update_status === 1) {
            setErrorMsg(["Your account information has been updated and please login for try."]);
          }
        } else {
          setErrorMsg(["Registration information submitted failed, Please contact eSoluGen team!"]);
        }
      } else {
        setErrorMsg(["Registration failed, Please contact eSoluGen team!"]);
      }
    } catch (err) {
      setErrorMsg([`Registration failed: ${err}`]);
    } finally {
      setTimeout(() => setLoading(false), 1000);
    }
  };

  return (
    <>
      <div className={loginStyles.loginTitle}>
        <div className="product">eSoluGen Registration</div>
      </div>
      <Form
        name="register"
        className={loginStyles.formContainer}
        onChange={onChange}
        form={registerForm}
        scrollToFirstError
        >

        <Form.Item
          name="eid"
          rules={eidRules}
        >
          <Input prefix={<UserOutlined />} placeholder="Signum" className={loginStyles.inputField} />
        </Form.Item>

        <Form.Item
          name="password"
          rules={pwdRules}
          hasFeedback
        >
          <Input.Password prefix={<LockOutlined />} placeholder="Password" className={loginStyles.inputField} />
        </Form.Item>

        <Form.Item
          name="confirm"
          dependencies={['password']}
          hasFeedback
          rules={[
            ...pwdRules,
            ({ getFieldValue }) => ({
              validator(_, value) {
                if (!value || getFieldValue('password') === value) {
                  return Promise.resolve();
                }
                return Promise.reject(new Error('The new password that you entered do not match!'));
              },
            }),
          ]}
        >
          <Input.Password prefix={<LockOutlined />} placeholder="Confirm Password" className={loginStyles.inputField} />
        </Form.Item>

        <Form.Item
          name="user_name"
          rules={[
            { required: true, message: 'Please enter your name!' },
            { min: 3, message: 'Name must be at least 2 characters' },
            { max: 15, message: 'Name cannot exceed 15 characters' }
          ]}
        >
          <Input prefix={<UserOutlined />} placeholder="Name" className={loginStyles.inputField} />
        </Form.Item>

        <Form.Item
          name="email"
          rules={[
            {
              type: 'email',
              message: 'The input is not valid E-mail!',
            },
            {
              required: true,
              message: 'Please input your E-mail!',
            },
            {
              pattern: /^[a-zA-Z0-9._%+-]+@(ericsson\.com)$/,
              message: 'Email must be from @ericsson.com domain!',
            }
          ]}
        >
          <Input prefix={<MailOutlined />} placeholder="E-mail" className={loginStyles.inputField} />
        </Form.Item>

        <Form.Item
          name="solu_group"
          rules={[
            {
              required: true,
              message: 'Please input the agent-group you want to use!',
            },
          ]}
        >
          <Select prefix={<TeamOutlined />} size="large" placeholder="Agent Group" className={loginStyles.selectField}>
            <Select.Option value="Solu-Group1" key={1}>Group-1(Consumer)</Select.Option>
          </Select>
        </Form.Item>

        <Form.Item>
          <Button 
            block 
            type="default" 
            htmlType="submit" 
            onClick={() => registerSubmit()} 
            style={{ 
              height: '40px', 
              marginTop: '10px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '8px'
            }}
          >
            <svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="request-access" width="18" height="18" viewBox="0 0 32 32">
              <title id="request-access">request access</title>
              <path d="m5.302 28.7 2.656-2.656H19.04l8.762-8.768a.884.884 0 0 0 .294-.659l-.002-.054v.002-.017a.981.981 0 0 0-.292-.699.995.995 0 0 0-.712-.298h-.008a.995.995 0 0 0-.712.298l-4.38 4.38c.079.222.124.479.124.745v.015-.001a3.044 3.044 0 0 1-3.027 3.03h-7.081V22h7.08l.06.002a1 1 0 0 0 .196-1.981l-.006-.001a.484.484 0 0 0-.207-.046l-.045.002h.002H8.972a1.23 1.23 0 0 0-.554.171l.006-.003-.292.3-1.858 1.894L4.212 24.4l-1.434-1.434 4.088-4.088.212-.2a2.865 2.865 0 0 1 1.901-.716h.039-.002 10.132c.649 0 1.246.226 1.715.604l-.005-.004 4.082-4.09a3.142 3.142 0 0 1 2.148-.884h.002a3.05 3.05 0 0 1 2.15.884c.53.558.855 1.315.855 2.147s-.326 1.589-.857 2.148l.001-.001-9.312 9.31H8.803l-2.062 2.07zM5.994 8v-.02a4 4 0 0 1 7.872-1.008l.006.028H24v5h-2V9h-2v3h-2V9h-4.126a4.008 4.008 0 0 1-3.878 3.02 4 4 0 0 1-4-4v-.021V8zm2.07 0a1.938 1.938 0 1 0 1.938-1.938H10c-1.07 0-1.938.868-1.938 1.938v.002z" fill="#2196F3" />
            </svg>
            {t("login.register")}
          </Button>
        </Form.Item>
        <Form.Item>
          <Button 
            block 
            type="default" 
            onClick={() => {
              setErrorMsg(['']);
              if (onSwitchToLogin) {
                onSwitchToLogin();
              }
            }} 
            style={{ 
              height: '40px', 
              marginTop: '10px',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              gap: '8px'
            }}
          >
            <svg version="1.1" role="img" aria-labelledby="login" xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 32 32">
              <title id="login">login</title>
              <path d="M30 4v24h-6v-2h4v-20h-4v-2h6zM14 6l10 10-10 10-1.4-1.4 7.6-7.6h-18.2v-2h18.2l-7.6-7.6 1.4-1.4z" fill="#4CAF50" />
            </svg>
            Back to Login
          </Button>
        </Form.Item>
      </Form>
    </>
  );
}