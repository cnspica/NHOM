import React from 'react';
import { Card, Statistic } from 'antd';
import { ArrowUpOutlined, ArrowDownOutlined, MinusOutlined } from '@ant-design/icons';
import type { MetricSummaryItem } from '../../types';

interface MetricCardProps {
  metric: MetricSummaryItem;
  size?: 'small' | 'default' | 'large';
  className?: string;
}

const MetricCard: React.FC<MetricCardProps> = ({ metric, size = 'default', className = '' }) => {
  const { value, unit, mom_change, trend } = metric;

  // 格式化数值
  const formatValue = (val: number): string => {
    if (val === null || val === undefined) return '-';
    if (Math.abs(val) >= 10000) {
      return (val / 10000).toFixed(2) + '万';
    }
    if (unit === '%') {
      return val.toFixed(1) + '%';
    }
    return val.toFixed(2);
  };

  // 趋势图标
  const getTrendIcon = () => {
    if (trend === 'up') {
      return <ArrowUpOutlined className="trend-up" />;
    }
    if (trend === 'down') {
      return <ArrowDownOutlined className="trend-down" />;
    }
    return <MinusOutlined className="trend-stable" />;
  };

  // 趋势颜色（中国股市：红涨绿跌）
  const getTrendColor = () => {
    if (trend === 'up') return '#ef4444';
    if (trend === 'down') return '#10b981';
    return '#6b7280';
  };

  return (
    <Card 
      className={`metric-card h-full ${className}`}
      size={size === 'large' ? 'default' : size}
      bodyStyle={{ padding: size === 'small' ? '12px' : '20px' }}
    >
      <Statistic
        title={
          <span className="text-gray-600 text-sm">{metric.name}</span>
        }
        value={formatValue(value)}
        valueStyle={{
          fontSize: size === 'large' ? '28px' : size === 'small' ? '18px' : '24px',
          fontWeight: 'bold',
          color: '#1f2937',
        }}
        suffix={
          mom_change !== undefined && (
            <span 
              className="text-xs ml-2 flex items-center gap-1"
              style={{ color: getTrendColor() }}
            >
              {getTrendIcon()}
              {Math.abs(mom_change).toFixed(1)}%
            </span>
          )
        }
      />
      {unit && unit !== '%' && (
        <div className="text-xs text-gray-400 mt-1">单位: {unit}</div>
      )}
    </Card>
  );
};

export default MetricCard;
