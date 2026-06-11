import { createStyles } from "antd-style";

export const useStyles = createStyles(({ token, css }) => {
    return {
        statisticContainerGradeRateCommentCount: css`
            width: 100% !important;
            height: calc(110px - 6px) !important;
            padding: 2px !important;
            margin: 1px !important;
            background-color: ${token.colorBgLayout} !important;
            border-radius: ${token.borderRadius}px;
            color: ${token.colorText} !important;
            border: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 0 10px 0 10px;
                align-items: center;
                height: 35%;
                font-size: 15px;
                box-sizing: border-box;
                color: ${token.colorText} !important;
                font-family: ${token.fontFamily} !important;
            }
            .user-session-content {
                display: flex;
                flex-direction: row;
                font-family: ${token.fontFamily} !important;

                .rate-comment {
                    width: 100% !important;
                    height: 30%;
                    display: flex;
                    flex-direction: column;
                    text-align: center;
                    align-items: center;
                    justify-content: center;
                    box-sizing: border-box;
                    color: ${token.colorText} !important;
                    font-size: 13px;
                    //font-weight: 400 !important;

                    .rate-comment-count {
                        margin-top: 10px;
                        margin-bottom: 10px;
                        font-size: 16px;
                        //font-weight: 380 !important;
                        font-display: auto;
                        box-sizing: border-box;
                        color: ${token.colorText} !important;
                    }
                }
            }
        `,

        statisticContainerGradeAverage: css`
            width: 100%;
            height: calc(110px - 6px) !important;
            padding: 2px;
            margin: 1px;
            border: 1px solid #dedcdc;
            background-color: white;
            position: relative;
            background-color: ${token.colorBgLayout} !important;
            border-radius: ${token.borderRadius}px;
            color: ${token.colorText} !important;
            border: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 0 10px 0 10px;
                align-items: center;
                height: 30%;
                font-size: 15px;
                box-sizing: border-box;
                //color: ${token.colorText} !important;
                font-family: ${token.fontFamily} !important;
            }

            .user-session-content {
                display: flex;
                flex-direction: row;
                font-family: ${token.fontFamily} !important;

                .rate-comment {
                    width: 100% !important;
                    height: 35%;
                    display: flex;
                    flex-direction: column;
                    text-align: center;
                    align-items: center;
                    justify-content: center;
                    box-sizing: border-box;
                    color: ${token.colorText} !important;
                    font-size: 13px;
                    //font-weight: 400 !important;

                    .rate-comment-count {
                        margin-top: 10px;
                        margin-bottom: 10px;
                        font-size: 16px;
                        //font-weight: 380 !important;
                        font-display: auto;
                        box-sizing: border-box;
                        color: ${token.colorText} !important;
                    }

                    /*
                    .grade-average-rate {
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        background-color: ${token.colorBgLayout} !important;
                        margin-bottom: 10px;

                        .average-rating-container .row span span:not(.rating-number):not(.rating-number *) {
                            font-size: 18px;
                        }

                        .row i {
                            display: none;
                        }

                        .row span span {
                            color: ${token.colorText} !important;
                        }
                    }
                    */
                }
            }


            .eds-gauge tspan {
                //fill: ${token.colorTextSecondary} !important;
                text-anchor: middle;
            }


        `,

    singleSortingTable: css`
            border: none !important;
            border-collapse: collapse !important;
            font-family: ${token.fontFamily} !important;

            &::after {
                    display: none !important;
                }

            thead {
                border-top: none !important;
                border-bottom: none !important;

                tr {
                    border-top: 1px solid ${token.colorBorder} !important;
                    border-bottom: 1px dashed ${token.colorBorder} !important;
                }

                th {
                    font-size: 13px !important;
                }
            }

            tbody {
                border-top: 1px dashed ${token.colorBorder} !important;
                border-bottom: 1px dashed ${token.colorBorder} !important;

                tr {
                    //font-weight: 400 !important;
                    font-size: 12px !important;
                }
                
            }

            td, th {
                border-top: 1px dashed ${token.colorBorder} !important;
                border-bottom: 1px dashed ${token.colorBorder} !important;
                font-weight: 400 !important;
                text-align: center !important;
            }
        `,

    statisticContainerGradeRateCommentCountWeek: css`
            width: 100% !important;
            height: 240px !important;
            padding: 2px !important;
            margin: 1px !important;
            background-color: ${token.colorBgLayout} !important;
            color: ${token.colorText} !important;
            border: 1px solid ${token.colorBorder} !important;
            border-radius: ${token.borderRadius}px;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 3px;
                align-items: center;
                height: 10%;
                font-size: 13px;
                box-sizing: border-box;
                color: ${token.colorText} !important;
                font-family: ${token.fontFamily} !important;
            }
            .user-session-content {
                display: flex;
                flex-direction: row;
                .user-session {
                    width: 100% !important;
                    height: 35%;
                    display: flex;
                    flex-direction: column;
                    text-align: center;
                    align-items: center;
                    justify-content: center;
                    color: ${token.colorText} !important;
                    box-sizing: border-box;
                    font-size: 13px;

                    .user-session-count {
                        margin-top: 10px;
                        margin-bottom: 10px;
                        font-size: 18px;
                        font-display: auto;
                        color: ${token.colorText} !important;
                        box-sizing: border-box;
                    }
                }
            }
        `,

    statisticContainerGradeAllagentGradeVbar: css`
        width: 100%;
        height: 350px;
        padding: 2px;
        margin: 1px;
        padding-left: 10px;
        background-color: ${token.colorBgLayout} !important;
        border-radius: ${token.borderRadius}px;
        color: ${token.colorText} !important;
        border: 1px solid ${token.colorBorder} !important;
        box-sizing: border-box;

        .statistic-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 0 10px 0 10px;
            align-items: center;
            height: 8%;
            font-size: 15px;
            box-sizing: border-box;
            color: ${token.colorText} !important;
            font-family: ${token.fontFamily} !important;
        }

        #allagentGradeVbar{
            .chart {
                text {
                    //color: ${token.colorText} !important;
                    //fill: ${token.colorText} !important;
                    font-weight: 400 !important;
                }
                line {
                    //fill: ${token.colorText} !important;
                    //stroke: ${token.colorTextTertiary} !important;
                }
            }
        }

    `,

    statisticContainerGradeAgentRateCommentStats: css`
        width: 100%;
        height: 400px;
        padding: 2px;
        margin: 1px;
        position: relative;
        background-color: ${token.colorBgLayout} !important;
        border-radius: ${token.borderRadius}px;
        color: ${token.colorText} !important;
        border: 1px solid ${token.colorBorder} !important;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        flex-grow: 0;
        box-sizing: border-box;

        .statistic-donut-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 15px;
            box-sizing: border-box;
            color: ${token.colorText} !important;
            font-family: ${token.fontFamily} !important;
            }

        .radio-group {
            label {
                color: ${token.colorText} !important;
                justify-content: center;
                align-items: center;
                &::before {
                    }
            }
        }

        .statistic-donut {
            #agentProportion {
                .chart-legend {
                    display: inline-flex;
                    text-align: center;
                    width: 100%;
                    justify-content: center;

                    .series-group {
                        //display: inline-block;

                        span {
                            //color: ${token.colorText} !important;
                            //background-color: ${token.colorBgLayout} !important;
                        }
                    }
                }

                .chart {
                    width: 100% !important;
                    height: 250px !important;
                    padding: 0 !important;

                    text {
                        //color: ${token.colorText} !important;
                        //fill: ${token.colorText} !important;
                    }
                    line {
                        //fill: ${token.colorText} !important;
                        //stroke: ${token.colorTextTertiary} !important;
                    }
                    .canvas {
                        transform: translate(50%, 120px);
                    }
                }
            }
        }

        .radio-group {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 10px;
            position: static !important;
            margin-bottom: 30px;
            box-sizing: border-box;
        }
    `,



        statisticContainerGradeAllagentRateHbar: css`
        width: 100%;
        height: 400px;
        padding: 2px;
        margin: 1px;
        position: relative;
        background-color: ${token.colorBgLayout} !important;
        border-radius: ${token.borderRadius}px;
        color: ${token.colorText} !important;
        border: 1px solid ${token.colorBorder} !important;
        box-sizing: border-box;

        .statistic-feedback-name {
            display: flex;
            justify-content: center;
            padding: 5px;
            margin: 10px;
            align-items: center;
            height: 30px;
            font-size: 15px;
            color: ${token.colorText} !important;
            font-family: ${token.fontFamily} !important;

            .feedback-switch {
                position: absolute;
                right: 16px;
                display: flex;
                font-size: 16px;
                width: 100px;
                height: 30px;
                align-items: center;
                justify-content: center;

                .switch {
                    margin: 0;
                }
            }
        }

        #allagentRateHbar {
            background-color: ${token.colorBgLayout} !important;
            //border-radius: ${token.borderRadius}px;
            color: ${token.colorTextSecondary} !important;
            //font-family: "Ericsson Hilda", Helvetica, Arial, sans-serif !important;
            //border: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box;
            justify-content: center;

            .chart-legend {
                display: inline-flex;
                text-align: center;
                width: 100%;
                justify-content: center;

                .series-group {
                    display: inline-block;
                    justify-content: center;
                    align-items: center;

                    span {
                        text-align: center !important;
                        //color: ${token.colorText} !important;
                        //background-color: ${token.colorBgLayout} !important;

                        i,
                        span {
                        text-align: center !important;
                        }
                    }
                }
            }

            .chart {
                width: 100% !important;
                height: 300px !important;
                padding: 0cap !important;

                text {
                    //color: ${token.colorText} !important;
                    //fill: ${token.colorText} !important;
                }
                .tick {
                    line {
                    //fill: ${token.colorText} !important;
                    //stroke: ${token.colorTextTertiary} !important;
                    }
                }

                .canvas {
                    transform: translate(1%, 0);
                    .bar-group .label {
                        color: ${token.colorTextSecondary} !important;
                        font-family: ${token.fontFamily} !important;
                    }
                }
            }
        }

        #statistic-container-basic-rate-radar {
            justify-content: center;
            background-color: ${token.colorBgLayout} !important;
            //border-radius: ${token.borderRadius}px;
            color: ${token.colorTextSecondary} !important;
            //font-family: "Ericsson Hilda", Helvetica, Arial, sans-serif !important;
            //border: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box;

            .chart-legend {
                display: inline-flex;
                text-align: center;
                width: 100%;
                justify-content: center;

                .series-group {
                    display: inline-block;
                    justify-content: center;
                    align-items: center;

                    span {
                        text-align: center !important;
                        //color: ${token.colorText} !important;
                        //background-color: ${token.colorBgLayout} !important;

                        i,
                        span {
                        text-align: center !important;
                        }
                    }
                }
            }

            .chart {
                width: 100% !important;
                height: 300px !important;
                padding: 0cap !important;

                text {
                    //color: ${token.colorText} !important;
                    //fill: ${token.colorText} !important;
                }
                .tick {
                    line {
                    //fill: ${token.colorText} !important;
                    //stroke: ${token.colorTextTertiary} !important;
                    }
                }

                .radar-chart {
                    .container {
                        transform:translate(250px, 120px) !important;
                    }
                }
            }

        }
        `,

        statisticContainerGradeAllagentRateLine: css`
            width: 100%;
            height: 380px;
            padding: 2px;
            margin-right: 2px;
            padding-left: 10px;
            background-color: ${token.colorBgLayout} !important;
            border-radius: ${token.borderRadius}px;
            color: ${token.colorText} !important;
            //font-family: "Ericsson Hilda", Helvetica, Arial, sans-serif !important;
            border: 1px solid ${token.colorBorder} !important;
            box-sizing: border-box;

            .statistic-name {
                display: flex;
                justify-content: center;
                padding: 5px;
                margin: 10px;
                align-items: center;
                height: 30px;
                font-size: 15px;
                box-sizing: border-box;
                color: ${token.colorText} !important;
                font-family: ${token.fontFamily} !important;
            }


            #allagentRateLine {
                .chart-legend {
                    display: inline-block;
                    text-align: center;
                    width: 100%;
                    justify-content: center;

                    .series-group {
                        display: inline-flex;
                        justify-content: center;
                        align-items: center;


                        span {
                            text-align: center !important;
                            color: ${token.colorText} !important;
                            background-color: ${token.colorBgLayout} !important;

                            i,
                            span {
                            text-align: center !important;
                            }
                        }
                    }
                }

                .chart {
                    width: 100% !important;
                    height: 100% !important;
                    max-width: 100% !important;
                    max-height: 100% !important;

                    text {
                    color: ${token.colorText} !important;
                    fill: ${token.colorText} !important;
                    }
                    .tick {
                        line {
                        //fill: ${token.colorText} !important;
                        stroke: ${token.colorTextTertiary} !important;
                        }
                    }
                    circle {
                        fill: ${token.colorBgLayout} !important;
                    }

                    .canvas {
                    transform: translate(22, 47);
                    }
                }
            }
        `,

        fadeInContainer: css`
            @keyframes fadeIn {
                from {
                    opacity: 0;
                }
                to {
                    opacity: 1;
                }
            }
            animation: fadeIn 0.6s ease-in;
            animation-fill-mode: both;
        `,
    }
})