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
          border-bottom: 2px solid ${token.colorBorder} !important;
        }

        tbody > tr:nth-child(2n + 1) > td,
        tbody > tr:nth-child(2n + 1) > th {
          background-color: ${token.colorBgLayout} !important;
        }

        tbody > tr:hover > td,
        tbody > tr:hover > th {
          background-color: ${token.colorBgTextHover} !important;
        }

    
        tbody > tr > td {
          padding: 8px;
          line-height: 1.4285714;
          vertical-align: top;
          border: none;
          border-bottom: 1px solid ${token.colorBorder} !important;
        }

        
      }

      .table:after {
          background-color: ${token.colorBorder} !important;
        }
    `,
    }
})