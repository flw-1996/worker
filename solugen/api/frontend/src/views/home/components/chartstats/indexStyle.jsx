import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
  return {
    statisticContainer: css`
        margin: 1px auto;
        width: 75vw;
        height: calc(100vh - 120px);
        overflow: hidden;
        scrollbar-width: none;
        -ms-overflow-style: none;
        &::-webkit-scrollbar { display: none; }
        background-color: ${token.colorBgLayout} !important;
        color: ${token.colorText} !important;
        //border: 1px solid ${token.colorBorder} !important;
        border-radius: ${token.borderRadius}px;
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
            position: sticky;
            align-items: center;
            user-select: none;
            display: flex;
            font-size: 20px;
            font-weight: 600;
            line-height: 20px;
            font-family: ${token.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin: 0;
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