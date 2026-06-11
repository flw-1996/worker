import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
    return {
        statisticContainerFeedbackList: css`
        width: 100% !important;
        height: auto !important;
        padding: 2px !important;
        margin: 1px !important;
        background-color: ${token.colorBgLayout} !important;
        color: ${token.colorText} !important;
        font-family: ${token.fontFamily} !important;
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
          border-top: 1px solid ${token.colorBorder} !important;
          border-bottom: 1px solid ${token.colorBorder} !important;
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
            color: ${token.colorText} !important;
            font-family: ${token.fontFamily} !important;
        }

        .rate-comment {
            width: 100% !important;
            padding: 5px;
            margin-top: 10px;
            display: inline-block;
            text-align: center;
            box-sizing: border-box;
            color: ${token.colorText} !important;

            .rate-comment-count {
                margin-top: 10px;
                margin-bottom: 10px;
                font-size: 34px;
                font-display: auto;
                box-sizing: border-box;
                color: ${token.colorTextSecondary} !important;
                //font-weight : 10 !important;
            }
        }
    `,

    mdTable: css`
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
          background-color: ${token.colorFillQuaternary} !important;;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${token.colorFillTertiary} !important;;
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

        strong {
          font-size: 15px;
        }
        
      }

      li {
        font-family: ${token.fontFamily} !important;
        color: ${token.colorText} !important;
        font-weight: 350;
      }

      h1, h2, h3, h4, h5, h6 {
        font-family: ${token.fontFamily} !important;
        //background-color: ${token.colorFill} !important;
        color: ${token.colorText} !important;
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

      pre {
        font-family: ${token.fontFamily} !important;
        //background-color: #fafafa !important;
        background-color: ${token.colorBgLayout} !important;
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
        scrollbar-color: ${token.colorFillSecondary} ${token.colorBgLayout};
        
        &::-webkit-scrollbar {
          height: 6px;
        }
        
        &::-webkit-scrollbar-track {
          background: ${token.colorBgLayout};
        }
        
        &::-webkit-scrollbar-thumb {
          background: ${token.colorFillSecondary};
          border-radius: 3px;
        }
        
        &::-webkit-scrollbar-thumb:hover {
          background: ${token.colorFill};
        }
        
        code {
          background-color: transparent !important;
          color: inherit !important;
          padding: 0 !important;
        }
      }
    `,
}})