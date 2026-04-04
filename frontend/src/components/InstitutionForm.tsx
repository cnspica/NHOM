import React, { useEffect } from 'react';
import {
  Modal,
  Form,
  Input,
  Select,
  InputNumber,
  Row,
  Col,
  message,
} from 'antd';
import { institutionApi } from '../services/api';
import type { Institution } from '../types';

const { Option } = Select;

interface InstitutionFormProps {
  visible: boolean;
  institution: Institution | null;
  onSuccess: () => void;
  onCancel: () => void;
}

const InstitutionForm: React.FC<InstitutionFormProps> = ({
  visible,
  institution,
  onSuccess,
  onCancel,
}) => {
  const [form] = Form.useForm();
  const isEdit = !!institution;

  useEffect(() => {
    if (visible && institution) {
      form.setFieldsValue(institution);
    } else if (visible) {
      form.resetFields();
    }
  }, [visible, institution, form]);

  const handleSubmit = async () => {
    try {
      const values = await form.validateFields();
      
      if (isEdit && institution) {
        await institutionApi.update(institution.id, values);
        message.success('机构更新成功');
      } else {
        await institutionApi.create(values);
        message.success('机构创建成功');
      }
      
      form.resetFields();
      onSuccess();
    } catch (error: any) {
      console.error('提交失败:', error);
      message.error(error.response?.data?.detail || '操作失败');
    }
  };

  const handleCancel = () => {
    form.resetFields();
    onCancel();
  };

  return (
    <Modal
      title={isEdit ? '编辑机构' : '新增机构'}
      open={visible}
      onOk={handleSubmit}
      onCancel={handleCancel}
      width={720}
      okText={isEdit ? '保存' : '创建'}
      cancelText="取消"
    >
      <Form
        form={form}
        layout="vertical"
        initialValues={{
          type: 'nursing_home',
          status: 'active',
        }}
      >
        <Row gutter={16}>
          <Col span={12}>
            <Form.Item
              name="code"
              label="机构编码"
              rules={[
                { required: true, message: '请输入机构编码' },
                { max: 20, message: '最多20个字符' },
              ]}
            >
              <Input placeholder="如：INST-001" disabled={isEdit} />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item
              name="name"
              label="机构名称"
              rules={[
                { required: true, message: '请输入机构名称' },
                { max: 100, message: '最多100个字符' },
              ]}
            >
              <Input placeholder="请输入机构名称" />
            </Form.Item>
          </Col>
        </Row>

        <Row gutter={16}>
          <Col span={12}>
            <Form.Item
              name="type"
              label="机构类型"
              rules={[{ required: true, message: '请选择机构类型' }]}
            >
              <Select placeholder="请选择机构类型">
                <Option value="nursing_home">养老机构</Option>
                <Option value="apartment">养老公寓</Option>
                <Option value="community">社区养老</Option>
                <Option value="day_care">日间照料</Option>
              </Select>
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item
              name="status"
              label="状态"
              rules={[{ required: true, message: '请选择状态' }]}
            >
              <Select placeholder="请选择状态">
                <Option value="active">运营中</Option>
                <Option value="inactive">已停用</Option>
                <Option value="construction">建设中</Option>
              </Select>
            </Form.Item>
          </Col>
        </Row>

        <Row gutter={16}>
          <Col span={12}>
            <Form.Item
              name="region"
              label="所属区域"
              rules={[{ required: true, message: '请输入所属区域' }]}
            >
              <Input placeholder="如：北京市朝阳区" />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item
              name="address"
              label="详细地址"
            >
              <Input placeholder="请输入详细地址" />
            </Form.Item>
          </Col>
        </Row>

        <Row gutter={16}>
          <Col span={8}>
            <Form.Item
              name="total_beds"
              label="总床位数"
              rules={[{ required: true, message: '请输入总床位数' }]}
            >
              <InputNumber
                min={1}
                max={10000}
                style={{ width: '100%' }}
                placeholder="床位数"
              />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item
              name="total_rooms"
              label="总房间数"
              rules={[{ required: true, message: '请输入总房间数' }]}
            >
              <InputNumber
                min={1}
                max={5000}
                style={{ width: '100%' }}
                placeholder="房间数"
              />
            </Form.Item>
          </Col>
          <Col span={8}>
            <Form.Item
              name="building_area"
              label="建筑面积(㎡)"
              rules={[{ required: true, message: '请输入建筑面积' }]}
            >
              <InputNumber
                min={1}
                max={1000000}
                style={{ width: '100%' }}
                placeholder="平方米"
              />
            </Form.Item>
          </Col>
        </Row>

        <Row gutter={16}>
          <Col span={12}>
            <Form.Item
              name="contact_person"
              label="联系人"
            >
              <Input placeholder="请输入联系人姓名" />
            </Form.Item>
          </Col>
          <Col span={12}>
            <Form.Item
              name="contact_phone"
              label="联系电话"
            >
              <Input placeholder="请输入联系电话" />
            </Form.Item>
          </Col>
        </Row>

        <Form.Item
          name="description"
          label="机构简介"
        >
          <Input.TextArea
            rows={3}
            placeholder="请输入机构简介"
            maxLength={500}
            showCount
          />
        </Form.Item>
      </Form>
    </Modal>
  );
};

export default InstitutionForm;
