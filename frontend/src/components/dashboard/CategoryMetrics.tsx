import React from 'react';
import { Row, Col, Card } from 'antd';
import { MetricCard } from '../common';
import type { MetricSummaryItem } from '../../types';

interface CategoryMetricsProps {
  title: string;
  icon?: React.ReactNode;
  metrics: MetricSummaryItem[];
  color?: string;
}

const CategoryMetrics: React.FC<CategoryMetricsProps> = ({
  title,
  icon,
  metrics,
  color = '#0ea5e9',
}) => {
  return (
    <Card className="mb-4" bodyStyle={{ padding: '16px' }}>
      <div className="flex items-center mb-4">
        {icon && <span className="mr-2 text-lg" style={{ color }}>{icon}</span>}
        <h3 className="text-base font-semibold text-gray-800">{title}</h3>
      </div>
      <Row gutter={[12, 12]}>
        {metrics.map((metric) => (
          <Col key={metric.code} xs={12} sm={12} md={8} lg={8} xl={6}>
            <MetricCard metric={metric} size="small" />
          </Col>
        ))}
      </Row>
    </Card>
  );
};

export default CategoryMetrics;
