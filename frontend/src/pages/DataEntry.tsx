import React, { useState } from 'react';
import { Layout, Card, Typography, Alert, Space } from 'antd';
import { MetricsForm } from '../components/forms';
import { InstitutionSelector, PeriodSelector } from '../components/common';
import { useInstitutions } from '../hooks/useInstitutions';

const { Content } = Layout;
const { Title } = Typography;

const DataEntry: React.FC = () => {
  const { institutions, loading: instLoading } = useInstitutions();
  
  const [selectedInstitution, setSelectedInstitution] = useState<string>('');
  const [year, setYear] = useState<number>(2023);
  const [month, setMonth] = useState<number>(6);
  const [successMessage, setSuccessMessage] = useState<string>('');

  // 默认选择第一个机构
  React.useEffect(() => {
    if (institutions.length > 0 && !selectedInstitution) {
      setSelectedInstitution(institutions[0].id);
    }
  }, [institutions, selectedInstitution]);

  const handleSuccess = () => {
    setSuccessMessage('数据录入成功！');
    setTimeout(() => setSuccessMessage(''), 3000);
  };

  return (
    <Content className="p-4 md:p-6">
      <Card className="mb-4" bodyStyle={{ padding: '16px' }}>
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
          <Title level={4} className="!mb-0">
            数据录入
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
              onChange={(y, m) => {
                setYear(y);
                setMonth(m);
              }}
            />
          </Space>
        </div>
      </Card>

      {successMessage && (
        <Alert
          message={successMessage}
          type="success"
          showIcon
          closable
          className="mb-4"
        />
      )}

      {selectedInstitution ? (
        <Card>
          <MetricsForm
            institutionId={selectedInstitution}
            year={year}
            month={month}
            onSuccess={handleSuccess}
          />
        </Card>
      ) : (
        <Alert
          message="请先选择机构"
          description="请从上方选择要录入数据的机构"
          type="info"
          showIcon
        />
      )}
    </Content>
  );
};

export default DataEntry;
