import React, { useState } from 'react';
import {
  Form,
  Input,
  InputNumber,
  Button,
  Card,
  Row,
  Col,
  Divider,
  message,
} from 'antd';
import { SaveOutlined } from '@ant-design/icons';
import { metricsApi } from '../../services/api';
import type { MetricsFormData } from '../../types';

interface MetricsFormProps {
  institutionId: string;
  year: number;
  month: number;
  onSuccess?: () => void;
}

const MetricsForm: React.FC<MetricsFormProps> = ({
  institutionId,
  year,
  month,
  onSuccess,
}) => {
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (values: any) => {
    setLoading(true);
    
    try {
      const formData: MetricsFormData = {
        institution_id: institutionId,
        year,
        month,
        ...values,
      };

      await metricsApi.submitForm(formData);
      message.success('数据保存成功');
      form.resetFields();
      onSuccess?.();
    } catch (error) {
      message.error('保存失败，请重试');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Form
      form={form}
      layout="vertical"
      onFinish={handleSubmit}
      initialValues={{
        revenue: 0,
        operating_cost: 0,
        operating_profit: 0,
        cash_flow: 0,
        total_beds: 0,
        occupied_beds: 0,
        total_elderly: 0,
        care_level_count: 0,
        total_staff: 0,
        care_staff: 0,
        labor_cost: 0,
        satisfaction_rate: 0,
        service_completion_rate: 0,
      }}
    >
      {/* 财务指标 */}
      <Card title="财务指标" size="small" className="mb-4">
        <Row gutter={16}>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="revenue"
              label="营业收入(万元)"
              rules={[{ required: true, message: '请输入营业收入' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={2} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="operating_cost"
              label="营业成本(万元)"
              rules={[{ required: true, message: '请输入营业成本' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={2} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="operating_profit"
              label="营业利润(万元)"
              rules={[{ required: true, message: '请输入营业利润' }]}
            >
              <InputNumber style={{ width: '100%' }} precision={2} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="cash_flow"
              label="现金净流量(万元)"
              rules={[{ required: true, message: '请输入现金净流量' }]}
            >
              <InputNumber style={{ width: '100%' }} precision={2} />
            </Form.Item>
          </Col>
        </Row>
      </Card>

      {/* 运营指标 */}
      <Card title="运营指标" size="small" className="mb-4">
        <Row gutter={16}>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="total_beds"
              label="总床位数"
              rules={[{ required: true, message: '请输入总床位数' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={0} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="occupied_beds"
              label="在住床位数"
              rules={[{ required: true, message: '请输入在住床位数' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={0} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="total_elderly"
              label="在院老人数"
              rules={[{ required: true, message: '请输入在院老人数' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={0} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="care_level_count"
              label="等级照护人数"
              rules={[{ required: true, message: '请输入等级照护人数' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={0} />
            </Form.Item>
          </Col>
        </Row>
      </Card>

      {/* 人力指标 */}
      <Card title="人力指标" size="small" className="mb-4">
        <Row gutter={16}>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="total_staff"
              label="员工总数"
              rules={[{ required: true, message: '请输入员工总数' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={0} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="care_staff"
              label="护理员人数"
              rules={[{ required: true, message: '请输入护理员人数' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={0} />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="labor_cost"
              label="人力成本(万元)"
              rules={[{ required: true, message: '请输入人力成本' }]}
            >
              <InputNumber style={{ width: '100%' }} min={0} precision={2} />
            </Form.Item>
          </Col>
        </Row>
      </Card>

      {/* 服务指标 */}
      <Card title="服务指标" size="small" className="mb-4">
        <Row gutter={16}>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="satisfaction_rate"
              label="住户满意率(%)"
              rules={[{ required: true, message: '请输入住户满意率' }]}
            >
              <InputNumber
                style={{ width: '100%' }}
                min={0}
                max={100}
                precision={2}
              />
            </Form.Item>
          </Col>
          <Col xs={24} sm={12} md={8}>
            <Form.Item
              name="service_completion_rate"
              label="服务完成率(%)"
              rules={[{ required: true, message: '请输入服务完成率' }]}
            >
              <InputNumber
                style={{ width: '100%' }}
                min={0}
                max={100}
                precision={2}
              />
            </Form.Item>
          </Col>
        </Row>
      </Card>

      <div className="flex justify-end">
        <Button
          type="primary"
          htmlType="submit"
          icon={<SaveOutlined />}
          loading={loading}
          size="large"
        >
          保存数据
        </Button>
      </div>
    </Form>
  );
};

export default MetricsForm;
