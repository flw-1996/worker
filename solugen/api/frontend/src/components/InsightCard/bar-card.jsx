import React, { useRef, useEffect, useImperativeHandle, forwardRef } from 'react';
import * as echarts from 'echarts';
import './style.less';

const BarCard = forwardRef((props, ref) => {
    const {
        title,
        yLabelFormatFunction = (value, index) => {
            return value;
        },
        tooltipFormatFunction = (e) => {
            let params = e[0]
            return `${params.name}<br>${params.marker}  <b>${params.value}</b>`;
        },
        useToolbox = false,
        useTitleExtra = false,
        onChartClick = (e) => { },
        slots
    } = props;

    const chartRef = useRef(null);
    let chartInstance = null;

    const init = (data) => {
        data = data.reverse();
        const option = {
            grid: {
                top: '5%',
                bottom: '5%',
                containLabel: true
            },
            tooltip: {
                trigger: 'axis',
                axisPointer: {
                    type: 'shadow'
                },
                formatter: tooltipFormatFunction
            },
            dataZoom: {
                type: "inside"
            },
            toolbox: {
                show: useToolbox,
                showTitle: false,
                feature: {
                    dataView: { readOnly: true },
                }
            },
            xAxis: {
                type: 'value',
                splitLine: {
                    show: false
                },
                axisLabel: {
                    show: false
                },
            },
            yAxis: {
                type: 'category',
                data: data.map(v => v.name),
                axisTick: { show: false },
                axisLabel: {
                    interval: 0,
                    formatter: yLabelFormatFunction
                }
            },
            series: [
                {
                    name: "data",
                    data: data.map(v => v.value),
                    type: 'bar',
                    barMaxWidth: 40,
                    itemStyle: {
                        normal: {
                            label: {
                                show: true,
                                distance: 2,
                                position: 'right',
                            }
                        }
                    }
                }
            ]
        };

        if (!chartInstance) {
            chartInstance = echarts.init(chartRef.current);
        }

        chartInstance.setOption(option);
        chartInstance.hideLoading();

        chartInstance.off('click');
        chartInstance.on('click', (e) => {
            // 处理点击事件
            onChartClick(e);
        });
    };

    const loading = () => {
        clear();
        chartInstance.showLoading();
    };

    const clear = () => {
        if (!chartInstance) {
            chartInstance = echarts.init(chartRef.current);
        }
        chartInstance.clear();
    };

    useEffect(() => {
        chartInstance = echarts.init(chartRef.current);

        const resizeHandler = () => {
            chartInstance.resize();
        };

        window.addEventListener('resize', resizeHandler);

        return () => {
            window.removeEventListener('resize', resizeHandler);
            chartInstance.dispose();
        };
    }, []);

    useImperativeHandle(ref, () => ({
        loading,
        init,
        clear
    }));

    return (
        <div className="insight-bar-card">
            <div className="insight-bar-card-top">
                <div className="insight-bar-card-top-title">{title}</div>
                {useTitleExtra && <div className="insight-bar-card-top-extra">{slots.titleExtra}</div>}
            </div>
            <div className="insight-bar-card-bottom" ref={chartRef}></div>
        </div>
    );
});

export default BarCard;