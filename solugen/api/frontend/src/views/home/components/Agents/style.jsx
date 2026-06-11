import { createStyles } from "antd-style";

const OFFSET_RANGES = [[-40, -10], [10, 40]];

export const generateRandomOffsets = (count) => {
  const offsets = [];
  
  for (let i = 0; i < count; i++) {
    if (i % 2 === 0) {
      offsets.push(0);
    } else {
      const range = OFFSET_RANGES[Math.floor(Math.random() * OFFSET_RANGES.length)];
      const offset = Math.floor(Math.random() * (range[1] - range[0] + 1)) + range[0];
      offsets.push(offset);
    }
  }
  
  const minOffset = Math.min(...offsets);
  return offsets.map(offset => offset - minOffset);
};

export const useStyles = createStyles(({ token, css }) => {
  return {
    agentContainer: css`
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
            font-family: ${token.fontFamily} !important;
            box-sizing: border-box;
            padding: 0;
            margin-bottom: 24px;
            border-bottom: 1px solid ${token.colorBorder};
            color: ${token.pageHeaderTitleColor};
            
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
                background: ${token.colorBgLayout};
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
                    background: ${token.agentCardBg1};
                }
                &:nth-child(4n+2) { 
                    animation: slideLeft 0.4s ease-out 0.45s forwards;
                    background: ${token.agentCardBg2};
                }
                &:nth-child(4n+3) { 
                    animation: scaleIn 0.4s ease-out 0.5s forwards;
                    background: ${token.agentCardBg3};
                }
                &:nth-child(4n) { 
                    animation: slideRight 0.4s ease-out 0.55s forwards;
                    background: ${token.agentCardBg4};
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
                    background: ${token.colorBgContainer};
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
                                color: ${token.pageHeaderTitleColor};
                                font-family: ${token.fontFamily} !important;
                                font-size: 17px;
                                font-weight: 500;
                                margin-bottom: 4px;
                            }
                            
                            .ant-card-meta-description {
                                color: ${token.agentCardTextColor || token.colorTextSecondary};
                                font-family: ${token.fontFamily} !important;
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
                            color: ${token.colorTextTertiary};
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
                    color: ${token.colorTextTertiary};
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
                    color: ${token.pageHeaderTitleColor};
                    font-weight: 500;
                    text-transform: uppercase;
                    user-select: none;
                    pointer-events: none;
                    letter-spacing: 0.5px;
                }
            }
        }
    `,
    avatar: css`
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
    `
  }
})