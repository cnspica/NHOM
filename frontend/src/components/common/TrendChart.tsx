import React from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
  AreaChart,
  Area,
} from 'recharts';
import type { MetricTrend } from '../../types';

interface TrendChartProps {
  trends: MetricTrend[];
  type?: 'line' | 'area';
  height?: number;
  showLegend?: boolean;
}

const TrendChart: React.FC<TrendChartProps> = ({
  trends,
  type = 'line',
  height = 300,
  showLegend = true,
}) => {
  // 转换数据格式
  const transformData = () => {
    if (trends.length === 0) return [];

    // 获取所有时间点
    const periods = trends[0].data.map((d) => d.period);

    // 构建图表数据
    return periods.map((period, index) => {
      const dataPoint: Record<string, any> = { period };
      trends.forEach((trend) => {
        dataPoint[trend.metric_name] = trend.data[index]?.value || 0;
      });
      return dataPoint;
    });
  };

  const data = transformData();
  const colors = ['#0ea5e9', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6', '#ec4899'];

  // 格式化数值
  const formatValue = (value: number) => {
    if (value >= 10000) {
      return (value / 10000).toFixed(1) + '万';
    }
    return value.toFixed(1);
  };

  // 自定义Tooltip
  const CustomTooltip = ({ active, payload, label }: any) => {
    if (active && payload && payload.length) {
      return (
        <div className="bg-white p-3 border border-gray-200 rounded shadow-lg">
          <p className="text-gray-600 text-sm mb-2">{label}</p>
          {payload.map((entry: any, index: number) => (
            <p key={index} className="text-sm" style={{ color: entry.color }}>
              {entry.name}: {formatValue(entry.value)}
              {trends.find((t) => t.metric_name === entry.name)?.unit}
            </p>
          ))}
        </div>
      );
    }
    return null;
  };

  if (trends.length === 0) {
    return (
      <div className="flex items-center justify-center h-[300px] text-gray-400">
        暂无数据
      </div>
    );
  }

  const ChartComponent = type === 'area' ? AreaChart : LineChart;

  return (
    <ResponsiveContainer width="100%" height={height}>
      <ChartComponent data={data} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
        <XAxis
          dataKey="period"
          tick={{ fontSize: 12 }}
          stroke="#9ca3af"
        />
        <YAxis
          tick={{ fontSize: 12 }}
          stroke="#9ca3af"
          tickFormatter={formatValue}
        />
        <Tooltip content={<CustomTooltip />} />
        {showLegend && <Legend />}
        {trends.map((trend, index) => {
          const color = colors[index % colors.length];
          if (type === 'area') {
            return (
              <Area
                key={trend.metric_code}
                type="monotone"
                dataKey={trend.metric_name}
                stroke={color}
                fill={color}
                fillOpacity={0.1}
                strokeWidth={2}
              />
            );
          }
          return (
            <Line
              key={trend.metric_code}
              type="monotone"
              dataKey={trend.metric_name}
              stroke={color}
              strokeWidth={2}
              dot={{ r: 4 }}
              activeDot={{ r: 6 }}
            />
          );
        })}
      </ChartComponent>
    </ResponsiveContainer>
  );
};

export default TrendChart;
