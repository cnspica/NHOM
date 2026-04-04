import React, { useState } from 'react';
import { Card, Checkbox, Space, Button } from 'antd';
import { ReloadOutlined } from '@ant-design/icons';
import { TrendChart } from '../common';
import { useTrends } from '../../hooks/useDashboard';

interface TrendSectionProps {
  institutionId: string;
  year: number;
  month: number;
}

const AVAILABLE_METRICS = [
  { code: 'revenue', name: '营业收入' },
  { code: 'operating_profit', name: '营业利润' },
  { code: 'profit_margin', name: '利润率' },
  { code: 'occupancy_rate', name: '入住率' },
  { code: 'satisfaction_rate', name: '满意率' },
  { code: 'cash_flow', name: '现金流' },
];

const TrendSection: React.FC<TrendSectionProps> = ({ institutionId, year, month }) => {
  const [selectedMetrics, setSelectedMetrics] = useState<string[]>(['revenue', 'occupancy_rate']);

  // 获取最近12个月的趋势数据
  const startYear = month >= 12 ? year : year - 1;
  const startMonth = month >= 12 ? month - 11 : month + 1;
  const endYear = year;
  const endMonth = month;

  const { trends, loading, refresh } = useTrends({
    institutionId,
    metricCodes: selectedMetrics,
    startYear,
    startMonth,
    endYear,
    endMonth,
  });

  const handleMetricChange = (checkedValues: string[]) => {
    setSelectedMetrics(checkedValues);
  };

  return (
    <Card
      className="mb-4"
      title={
        <div className="flex items-center justify-between">
          <span>指标趋势</span>
          <Button
            icon={<ReloadOutlined />}
            size="small"
            onClick={refresh}
            loading={loading}
          >
            刷新
          </Button>
        </div>
      }
    >
      <div className="mb-4">
        <Space wrap>
          <span className="text-gray-600">选择指标：</span>
          <Checkbox.Group
            options={AVAILABLE_METRICS.map((m) => ({ label: m.name, value: m.code }))}
            value={selectedMetrics}
            onChange={handleMetricChange}
          />
        </Space>
      </div>
      
      <TrendChart trends={trends} type="line" height={350} />
    </Card>
  );
};

export default TrendSection;
