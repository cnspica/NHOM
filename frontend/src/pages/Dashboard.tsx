import React, { useState } from 'react';
import { Layout, Spin, Alert, Space, Typography, Card } from 'antd';
import {
  NorthStarMetrics,
  CategoryMetrics,
  TrendSection,
} from '../components/dashboard';
import { InstitutionSelector, PeriodSelector } from '../components/common';
import { useDashboard } from '../hooks/useDashboard';
import { useInstitutions } from '../hooks/useInstitutions';
import {
  DollarOutlined,
  TeamOutlined,
  HeartOutlined,
  BarChartOutlined,
} from '@ant-design/icons';

const { Content } = Layout;
const { Title } = Typography;

const Dashboard: React.FC = () => {
  const { institutions, loading: instLoading } = useInstitutions();
  
  const [selectedInstitution, setSelectedInstitution] = useState<string>('');
  const [year, setYear] = useState<number>(2023);
  const [month, setMonth] = useState<number>(6);

  // 默认选择第一个机构
  React.useEffect(() => {
    if (institutions.length > 0 && !selectedInstitution) {
      setSelectedInstitution(institutions[0].id);
    }
  }, [institutions, selectedInstitution]);

  const { summary, loading, error } = useDashboard({
    institutionId: selectedInstitution,
    year,
    month,
  });

  const handlePeriodChange = (newYear: number, newMonth: number) => {
    setYear(newYear);
    setMonth(newMonth);
  };

  if (instLoading) {
    return (
      <div className="flex items-center justify-center h-screen">
        <Spin size="large" tip="加载中..." />
      </div>
    );
  }

  return (
    <Content className="p-4 md:p-6">
      {/* 页面标题和筛选器 */}
      <Card className="mb-4" bodyStyle={{ padding: '16px' }}>
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <Title level={4} className="!mb-0">
            经营北极星指标看板
          </Title>
          <Space wrap>
            <InstitutionSelector
              institutions={institutions}
              value={selectedInstitution}
              onChange={setSelectedInstitution}
              loading={instLoading}
            />
            <PeriodSelector
              year={year}
              month={month}
              onChange={handlePeriodChange}
            />
          </Space>
        </div>
      </Card>

      {error && (
        <Alert
          message="数据加载失败"
          description={error}
          type="error"
          showIcon
          className="mb-4"
        />
      )}

      {loading ? (
        <div className="flex items-center justify-center h-64">
          <Spin size="large" tip="加载数据中..." />
        </div>
      ) : summary ? (
        <>
          {/* 北极星指标 */}
          <NorthStarMetrics metrics={summary.north_star_metrics} />

          {/* 趋势图表 */}
          <TrendSection
            institutionId={selectedInstitution}
            year={year}
            month={month}
          />

          {/* 分类指标 */}
          <CategoryMetrics
            title="财务指标"
            icon={<DollarOutlined />}
            metrics={summary.financial_summary}
            color="#0ea5e9"
          />

          <CategoryMetrics
            title="运营指标"
            icon={<BarChartOutlined />}
            metrics={summary.operational_summary}
            color="#10b981"
          />

          <CategoryMetrics
            title="服务指标"
            icon={<HeartOutlined />}
            metrics={summary.service_summary}
            color="#ef4444"
          />

          <CategoryMetrics
            title="人力指标"
            icon={<TeamOutlined />}
            metrics={summary.hr_summary}
            color="#8b5cf6"
          />
        </>
      ) : (
        <Alert
          message="暂无数据"
          description="请选择机构和时间段查看数据"
          type="info"
          showIcon
        />
      )}
    </Content>
  );
};

export default Dashboard;
