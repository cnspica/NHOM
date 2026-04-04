import React, { useState } from 'react';
import {
  Layout,
  Card,
  Table,
  Tag,
  Typography,
  Button,
  Space,
  Popconfirm,
  message,
  Tooltip,
} from 'antd';
import {
  PlusOutlined,
  EditOutlined,
  DeleteOutlined,
  ReloadOutlined,
} from '@ant-design/icons';
import { useInstitutions } from '../hooks/useInstitutions';
import InstitutionForm from '../components/InstitutionForm';
import { institutionApi } from '../services/api';
import type { Institution } from '../types';

const { Content } = Layout;
const { Title } = Typography;

const Institutions: React.FC = () => {
  const { institutions, loading, refresh } = useInstitutions();
  const [formVisible, setFormVisible] = useState(false);
  const [editingInstitution, setEditingInstitution] = useState<Institution | null>(null);

  // 打开新增表单
  const handleAdd = () => {
    setEditingInstitution(null);
    setFormVisible(true);
  };

  // 打开编辑表单
  const handleEdit = (record: Institution) => {
    setEditingInstitution(record);
    setFormVisible(true);
  };

  // 删除机构
  const handleDelete = async (id: string) => {
    try {
      await institutionApi.delete(id);
      message.success('机构删除成功');
      refresh();
    } catch (error: any) {
      console.error('删除失败:', error);
      message.error(error.response?.data?.detail || '删除失败');
    }
  };

  // 表单提交成功
  const handleFormSuccess = () => {
    setFormVisible(false);
    setEditingInstitution(null);
    refresh();
  };

  // 表单取消
  const handleFormCancel = () => {
    setFormVisible(false);
    setEditingInstitution(null);
  };

  // 获取类型标签
  const getTypeTag = (type: string) => {
    const typeMap: Record<string, { color: string; text: string }> = {
      nursing_home: { color: 'blue', text: '养老机构' },
      apartment: { color: 'green', text: '养老公寓' },
      community: { color: 'purple', text: '社区养老' },
      day_care: { color: 'orange', text: '日间照料' },
    };
    const config = typeMap[type] || { color: 'default', text: type };
    return <Tag color={config.color}>{config.text}</Tag>;
  };

  // 获取状态标签
  const getStatusTag = (status: string) => {
    const statusMap: Record<string, { color: string; text: string }> = {
      active: { color: 'success', text: '运营中' },
      inactive: { color: 'default', text: '已停用' },
      construction: { color: 'warning', text: '建设中' },
    };
    const config = statusMap[status] || { color: 'default', text: status };
    return <Tag color={config.color}>{config.text}</Tag>;
  };

  const columns = [
    {
      title: '机构编码',
      dataIndex: 'code',
      key: 'code',
      width: 120,
    },
    {
      title: '机构名称',
      dataIndex: 'name',
      key: 'name',
      ellipsis: true,
    },
    {
      title: '类型',
      dataIndex: 'type',
      key: 'type',
      width: 100,
      render: (type: string) => getTypeTag(type),
    },
    {
      title: '区域',
      dataIndex: 'region',
      key: 'region',
      ellipsis: true,
    },
    {
      title: '床位数',
      dataIndex: 'total_beds',
      key: 'total_beds',
      width: 80,
      align: 'center' as const,
    },
    {
      title: '房间数',
      dataIndex: 'total_rooms',
      key: 'total_rooms',
      width: 80,
      align: 'center' as const,
    },
    {
      title: '面积(㎡)',
      dataIndex: 'building_area',
      key: 'building_area',
      width: 100,
      align: 'right' as const,
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      width: 90,
      render: (status: string) => getStatusTag(status),
    },
    {
      title: '操作',
      key: 'action',
      width: 120,
      fixed: 'right' as const,
      render: (_: any, record: Institution) => (
        <Space size="small">
          <Tooltip title="编辑">
            <Button
              type="text"
              icon={<EditOutlined />}
              onClick={() => handleEdit(record)}
            />
          </Tooltip>
          <Tooltip title="删除">
            <Popconfirm
              title="确认删除"
              description={`确定要删除机构"${record.name}"吗？此操作不可恢复。`}
              onConfirm={() => handleDelete(record.id)}
              okText="删除"
              cancelText="取消"
              okButtonProps={{ danger: true }}
            >
              <Button
                type="text"
                danger
                icon={<DeleteOutlined />}
              />
            </Popconfirm>
          </Tooltip>
        </Space>
      ),
    },
  ];

  return (
    <Content className="p-4 md:p-6">
      <Card>
        <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center mb-4 gap-3">
          <Title level={4} className="!mb-0">
            机构管理
          </Title>
          <Space className="mobile-button-group">
            <Button
              icon={<ReloadOutlined />}
              onClick={refresh}
              loading={loading}
            >
              <span className="hidden sm:inline">刷新</span>
            </Button>
            <Button
              type="primary"
              icon={<PlusOutlined />}
              onClick={handleAdd}
              className="btn-gradient-blue"
            >
              <span className="hidden sm:inline">新增机构</span>
              <span className="sm:hidden">新增</span>
            </Button>
          </Space>
        </div>
        
        <Table
          columns={columns}
          dataSource={institutions}
          loading={loading}
          rowKey="id"
          pagination={{
            pageSize: 10,
            showSizeChanger: true,
            showTotal: (total) => `共 ${total} 条记录`,
          }}
          scroll={{ x: 1000 }}
        />
      </Card>

      <InstitutionForm
        visible={formVisible}
        institution={editingInstitution}
        onSuccess={handleFormSuccess}
        onCancel={handleFormCancel}
      />
    </Content>
  );
};

export default Institutions;
