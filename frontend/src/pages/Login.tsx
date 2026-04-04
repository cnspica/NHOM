import React, { useState } from 'react';
import { Form, Input, Button, Card, Tabs, message } from 'antd';
import { UserOutlined, LockOutlined, SafetyOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import type { LoginFormData, RegisterFormData } from '../types/auth';

const Login: React.FC = () => {
  const navigate = useNavigate();
  const { login, register, loading } = useAuth();
  const [activeTab, setActiveTab] = useState('login');

  const handleLogin = async (values: LoginFormData) => {
    const success = await login(values);
    if (success) {
      navigate('/');
    }
  };

  const handleRegister = async (values: RegisterFormData) => {
    const success = await register(values);
    if (success) {
      setActiveTab('login');
    }
  };

  const loginForm = (
    <Form
      name="login"
      onFinish={handleLogin}
      autoComplete="off"
      size="large"
    >
      <Form.Item
        name="username"
        rules={[{ required: true, message: '请输入用户名' }]}
      >
        <Input
          prefix={<UserOutlined />}
          placeholder="用户名"
        />
      </Form.Item>

      <Form.Item
        name="password"
        rules={[{ required: true, message: '请输入密码' }]}
      >
        <Input.Password
          prefix={<LockOutlined />}
          placeholder="密码"
        />
      </Form.Item>

      <Form.Item>
        <Button
          type="primary"
          htmlType="submit"
          loading={loading}
          block
          className="bg-gradient-to-r from-blue-500 to-indigo-600 border-0 h-12 text-lg font-medium"
        >
          登 录
        </Button>
      </Form.Item>
    </Form>
  );

  const registerForm = (
    <Form
      name="register"
      onFinish={handleRegister}
      autoComplete="off"
      size="large"
    >
      <Form.Item
        name="username"
        rules={[
          { required: true, message: '请输入用户名' },
          { min: 3, message: '用户名至少3个字符' },
        ]}
      >
        <Input
          prefix={<UserOutlined />}
          placeholder="用户名"
        />
      </Form.Item>

      <Form.Item
        name="password"
        rules={[
          { required: true, message: '请输入密码' },
          { min: 6, message: '密码至少6个字符' },
        ]}
      >
        <Input.Password
          prefix={<LockOutlined />}
          placeholder="密码"
        />
      </Form.Item>

      <Form.Item
        name="confirmPassword"
        dependencies={['password']}
        rules={[
          { required: true, message: '请确认密码' },
          ({ getFieldValue }) => ({
            validator(_, value) {
              if (!value || getFieldValue('password') === value) {
                return Promise.resolve();
              }
              return Promise.reject(new Error('两次输入的密码不一致'));
            },
          }),
        ]}
      >
        <Input.Password
          prefix={<SafetyOutlined />}
          placeholder="确认密码"
        />
      </Form.Item>

      <Form.Item
        name="email"
        rules={[{ type: 'email', message: '请输入有效的邮箱' }]}
      >
        <Input
          prefix={<UserOutlined />}
          placeholder="邮箱（可选）"
        />
      </Form.Item>

      <Form.Item
        name="full_name"
      >
        <Input
          prefix={<UserOutlined />}
          placeholder="姓名（可选）"
        />
      </Form.Item>

      <Form.Item>
        <Button
          type="primary"
          htmlType="submit"
          loading={loading}
          block
          className="bg-gradient-to-r from-green-500 to-teal-600 border-0 h-12 text-lg font-medium"
        >
          注 册
        </Button>
      </Form.Item>
    </Form>
  );

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* 背景装饰 */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-blue-200 rounded-full mix-blend-multiply filter blur-xl opacity-70 animate-blob"></div>
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-purple-200 rounded-full mix-blend-multiply filter blur-xl opacity-70 animate-blob animation-delay-2000"></div>
        <div className="absolute top-40 left-40 w-80 h-80 bg-indigo-200 rounded-full mix-blend-multiply filter blur-xl opacity-70 animate-blob animation-delay-4000"></div>
      </div>

      <Card
        className="w-full max-w-md shadow-2xl border-0 relative z-10"
        bodyStyle={{ padding: '40px' }}
      >
        {/* Logo和标题 */}
        <div className="text-center mb-8">
          <div className="w-20 h-20 mx-auto mb-4 bg-gradient-to-br from-blue-500 to-indigo-600 rounded-2xl flex items-center justify-center shadow-lg">
            <SafetyOutlined className="text-4xl text-white" />
          </div>
          <h1 className="text-2xl font-bold text-gray-800 mb-2">
            养老机构运营北极星指标系统 Lite版
          </h1>
          <p className="text-gray-500">数据驱动决策，智慧养老管理</p>
        </div>

        {/* 登录/注册切换 */}
        <Tabs
          activeKey={activeTab}
          onChange={setActiveTab}
          centered
          className="mb-6"
          items={[
            {
              key: 'login',
              label: '账号登录',
              children: loginForm,
            },
            {
              key: 'register',
              label: '注册账号',
              children: registerForm,
            },
          ]}
        />

        {/* 底部信息 */}
        <div className="text-center text-gray-400 text-sm mt-6">
          <p>默认账号: admin / 密码: admin123</p>
        </div>
      </Card>
    </div>
  );
};

export default Login;
