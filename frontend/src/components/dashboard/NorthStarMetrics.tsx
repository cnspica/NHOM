import React from 'react';
import { Row, Col } from 'antd';
import { MetricCard } from '../common';
import type { MetricSummaryItem } from '../../types';

interface NorthStarMetricsProps {
  metrics: MetricSummaryItem[];
}

const NorthStarMetrics: React.FC<NorthStarMetricsProps> = ({ metrics }) => {
  return (
    <div className="mb-6">
      <h2 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
        <span className="w-1 h-5 bg-primary-500 rounded mr-2"></span>
        北极星指标
      </h2>
      <Row gutter={[16, 16]}>
        {metrics.map((metric) => (
          <Col key={metric.code} xs={12} sm={12} md={8} lg={8} xl={4}>
            <MetricCard metric={metric} size="default" />
          </Col>
        ))}
      </Row>
    </div>
  );
};

export default NorthStarMetrics;
