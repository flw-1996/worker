import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    statisticContainer: css`
        margin: 1px auto;
        width: 75vw;
        overflow: auto;
        scrollbar-width: none;
        -ms-overflow-style: none;
        background-color: ${token.colorBgLayout} !important;
        color: ${token.colorText} !important;
        border-radius: ${token.borderRadius}px;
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
            border-bottom: 1px solid ${token.colorBorder};
            color: ${token.pageHeaderTitleColor};
        }

        .tabs {
          .titles {
            .tab-title {
              transition: transform 0.2s ease;
              outline: none !important;

              &:hover {
                font-weight: 600;
                background: ${token.primaryGradient};
                background-size: 200% auto !important;
                -webkit-background-clip: text !important;
                -webkit-text-fill-color: transparent !important;
                background-clip: text !important;
                animation: gradient-shift 7s linear infinite !important;
              }
              
              &[selected] {
                font-weight: 600 !important;
                background: ${token.primaryGradient};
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
            font-family: ${token.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            //margin-bottom: 24px;
            
            &::before {
                content: '';
                font-size: 28px;
                margin-right: 0px;
            }
        }

    `,
  loading: css`
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        color: ${token.colorTextQuaternary} !important;
    `,
  }
})