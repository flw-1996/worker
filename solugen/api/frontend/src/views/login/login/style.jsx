import { createStyles } from 'antd-style';

export const useLoginStyles = createStyles(({ token }) => ({
  loginTitle: {
    textAlign: 'center',
    marginBottom: '8px',
    '& .product': {
      fontFamily: 'Broadway',
      fontSize: '24px',
      fontWeight: 'bold',
      background: token.homeAccentGradient,
      WebkitBackgroundClip: 'text',
      WebkitTextFillColor: 'transparent',
      backgroundClip: 'text',
    },
    '&::after': {
      content: '""',
      display: 'block',
      width: '60%',
      height: '1px',
      margin: '16px auto 16px',
      background: `linear-gradient(to right, transparent, ${token.colorPrimary}, transparent)`,
    }
  },
  
  formContainer: {
    maxWidth: '500px !important',
    width: '100%',
  },
  
  submitButton: {
    height: '40px',
    marginTop: '10px',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: '8px',
    position: 'relative',
    overflow: 'hidden',
    transition: 'transform 0.2s ease, box-shadow 0.2s ease, background 0.3s ease',
    '&:hover': {
      transform: 'translateY(-1px)',
      boxShadow: '0 4px 14px rgba(32, 178, 170, 0.25)',
    },
    '&:active': {
      transform: 'translateY(0) scale(0.98)',
      boxShadow: 'none',
    },
  },
  
  checkbox: {
    '&.ant-checkbox-wrapper': {
      display: 'flex',
      alignItems: 'center',
      color: `${token.colorText} !important`,
    },
    '& .ant-checkbox': {
      top: 'auto',
    },
    '& .ant-checkbox-inner': {
      backgroundColor: token.colorBgContainer,
      borderColor: token.colorBorder,
    },
    '& .ant-checkbox-checked .ant-checkbox-inner': {
      backgroundColor: token.colorPrimary,
      borderColor: token.colorPrimary,
    },
    '& .ant-checkbox-label': {
      color: `${token.colorText} !important`,
      paddingLeft: '8px',
    }
  },
  
  backButton: {
    height: '40px',
    marginTop: '10px',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    gap: '8px',
    backgroundColor: token.colorBgContainer,
    borderColor: token.colorBorder,
    color: token.colorText,
    '&:hover': {
      backgroundColor: token.colorBgTextHover,
      borderColor: token.colorPrimary,
    }
  },
  
  flexContainer: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  
  inputField: {
    '& .ant-input': {
      backgroundColor: token.colorBgContainer,
      borderColor: token.colorBorder,
      color: token.colorText,
      caretColor: token.colorText,
      transition: 'border-color 0.3s ease, box-shadow 0.3s ease',
    },
    '& .ant-input::placeholder': {
      color: token.colorTextPlaceholder,
    },
    '& .ant-input:focus, & .ant-input-focused': {
      borderColor: '#20B2AA',
      boxShadow: '0 0 0 3px rgba(32, 178, 170, 0.15), 0 0 12px rgba(32, 178, 170, 0.1)',
    },
    '&.ant-input-affix-wrapper': {
      transition: 'border-color 0.3s ease, box-shadow 0.3s ease',
    },
    '&.ant-input-affix-wrapper-focused, &.ant-input-affix-wrapper:focus': {
      borderColor: '#20B2AA',
      boxShadow: '0 0 0 3px rgba(32, 178, 170, 0.15), 0 0 12px rgba(32, 178, 170, 0.1)',
    }
  },
  
  selectField: {
    '& .ant-select-selector': {
      backgroundColor: token.colorBgContainer,
      borderColor: token.colorBorder,
      color: token.colorText,
      height: '40px',
      display: 'flex',
      alignItems: 'center',
    },
    '& .ant-select-selection-item': {
      fontSize: '14px',
    },
    '& .ant-select-selection-placeholder': {
      color: token.colorTextPlaceholder,
      fontSize: '14px',
    }
  }
}));
