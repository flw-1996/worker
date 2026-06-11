import React, { useState, useEffect, useRef, forwardRef, useImperativeHandle } from 'react';
import * as echarts from 'echarts';
import './style.less';

const ColumnCard = forwardRef((props, ref) => {
    const {
        title,
        useExport = false,
        exportData = () => [],
        onChartClick = (e) => { },
    } = props;

    const chartRef = useRef(null);
    const [chartInstance, setChartInstance] = useState(null);

    useEffect(() => {
        const dom = chartRef.current;
        const instance = echarts.init(dom);
        setChartInstance(instance);

        return () => {
            instance.dispose();
        };
    }, []);

    useEffect(() => {
        if (chartInstance) {
            chartInstance.resize();
        }
    }, [chartInstance]);

    const init = (data) => {
        const xLabels = data[0].data.map(v => v.name);
        let serieData = [];
        for (const series of data) {
            serieData.push({
                name: series.name,
                data: series.data.map(v => v.value),
                type: 'bar',
                barMaxWidth: 40,
            });
        }

        const option = {
            grid: {
                top: '5%',
                left: '5%',
                right: '5%',
                bottom: '5%',
                containLabel: true
            },
            tooltip: {
                trigger: 'axis',
                axisPointer: {
                    type: 'shadow'
                }
            },
            legend: {},
            dataZoom: {
                type: "inside"
            },
            xAxis: {
                type: 'category',
                data: xLabels,
                axisTick: { show: false },
            },
            yAxis: {
                type: 'value',
                splitLine: {
                    show: false
                },
                axisLabel: {
                    show: false
                },
            },
            series: serieData
        };

        chartInstance.setOption(option);
        chartInstance.hideLoading();

        chartInstance.off("click");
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
        if (chartInstance) {
            chartInstance.clear();
        } else {
            setChartInstance(echarts.init(chartRef.current));
        }
    };

    useImperativeHandle(ref, () => ({
        loading,
        init,
        clear
    }));

    return (
        <div className="insight-column-card">
            <div className="insight-column-card-top">
                <div className="insight-column-card-top-title">{title}</div>
                {useExport && (
                    <div className="insight-column-card-top-extra" onClick={exportData}>
                        <div className='icon icon-download-save' />
                    </div>
                )}
            </div>
            <div className="insight-column-card-bottom" ref={chartRef}></div>
        </div>
    );
});

export default ColumnCard;