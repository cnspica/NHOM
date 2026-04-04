import React, { useState, useEffect } from 'react';
import { Layout, Menu, Button, Drawer, Dropdown, Avatar, message } from 'antd';
import {
  DashboardOutlined,
  FormOutlined,
  HomeOutlined,
  MenuOutlined,
  UserOutlined,
  LogoutOutlined,
  DownOutlined,
} from '@ant-design/icons';
import { Routes, Route, Link, useLocation, useNavigate, Navigate } from 'react-router-dom';
import { Dashboard, DataEntry, Institutions, Login } from './pages';
import { useAuth } from './hooks/useAuth';

const { Header, Content, Sider } = Layout;

// 受保护的路由组件
const ProtectedRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();
  const location = useLocation();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="w-16 h-16 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-gray-500">加载中...</p>
        </div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  return <>{children}</>;
};

// 主布局组件
const MainLayout: React.FC = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { user, logout } = useAuth();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  // 菜单项
  const menuItems = [
    {
      key: '/',
      icon: <DashboardOutlined />,
      label: <Link to="/">北极星看板</Link>,
    },
    {
      key: '/data-entry',
      icon: <FormOutlined />,
      label: <Link to="/data-entry">数据录入</Link>,
    },
    {
      key: '/institutions',
      icon: <HomeOutlined />,
      label: <Link to="/institutions">机构管理</Link>,
    },
  ];

  // 获取当前选中的菜单项
  const getSelectedKey = () => {
    if (location.pathname === '/') return '/';
    return location.pathname;
  };

  // 处理登出
  const handleLogout = async () => {
    await logout();
    navigate('/login');
  };

  // 用户下拉菜单
  const userMenuItems = [
    {
      key: 'profile',
      icon: <UserOutlined />,
      label: '个人信息',
    },
    {
      key: 'logout',
      icon: <LogoutOutlined />,
      label: '退出登录',
      onClick: handleLogout,
    },
  ];

  return (
    <Layout className="min-h-screen">
      {/* 桌面端侧边栏 */}
      <Sider
        breakpoint="lg"
        collapsedWidth="0"
        className="hidden md:block"
        theme="light"
        style={{
          boxShadow: '2px 0 8px rgba(0,0,0,0.05)',
          zIndex: 10,
        }}
      >
        <div className="h-16 flex items-center justify-center border-b border-gray-100 bg-gradient-to-r from-blue-600 to-indigo-600">
          <h1 className="text-lg font-bold text-white px-4 text-center">
            养老北极星
          </h1>
        </div>
        <Menu
          mode="inline"
          selectedKeys={[getSelectedKey()]}
          items={menuItems}
          style={{ borderRight: 0 }}
          className="pt-2"
        />
      </Sider>

      {/* 移动端顶部导航 */}
      <Layout>
        <Header className="bg-white px-4 flex items-center justify-between md:hidden sticky top-0 z-20 shadow-sm">
          <h1 className="text-lg font-bold text-blue-600">
            养老北极星
          </h1>
          <Button
            icon={<MenuOutlined />}
            onClick={() => setMobileMenuOpen(true)}
            type="text"
          />
        </Header>

        {/* 移动端抽屉菜单 */}
        <Drawer
          title="菜单"
          placement="left"
          onClose={() => setMobileMenuOpen(false)}
          open={mobileMenuOpen}
          bodyStyle={{ padding: 0 }}
        >
          <Menu
            mode="inline"
            selectedKeys={[getSelectedKey()]}
            items={menuItems}
            onClick={() => setMobileMenuOpen(false)}
          />
        </Drawer>

        {/* 桌面端顶部标题栏 */}
        <Header className="bg-white px-6 hidden md:flex items-center justify-between sticky top-0 z-20 shadow-sm">
          <h2 className="text-lg font-medium text-gray-800">
            NHOM Lite版
          </h2>
          
          {/* 用户信息 */}
          <Dropdown menu={{ items: userMenuItems }} placement="bottomRight">
            <div className="flex items-center gap-2 cursor-pointer hover:bg-gray-50 px-3 py-2 rounded-lg transition-colors">
              <Avatar 
                icon={<UserOutlined />} 
                className="bg-gradient-to-r from-blue-500 to-indigo-600"
              />
              <span className="text-gray-700">{user?.full_name || user?.username}</span>
              <DownOutlined className="text-gray-400 text-xs" />
            </div>
          </Dropdown>
        </Header>

        {/* 主内容区 */}
        <Content className="bg-gray-50 min-h-screen">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/data-entry" element={<DataEntry />} />
            <Route path="/institutions" element={<Institutions />} />
          </Routes>
        </Content>

        {/* 移动端底部导航 */}
        <div className="md:hidden fixed bottom-0 left-0 right-0 bg-white border-t border-gray-200 z-30">
          <div className="flex justify-around py-2">
            {menuItems.map((item) => (
              <Link
                key={item.key}
                to={item.key}
                className={`flex flex-col items-center px-4 py-1 ${
                  getSelectedKey() === item.key
                    ? 'text-blue-600'
                    : 'text-gray-500'
                }`}
              >
                {item.icon}
                <span className="text-xs mt-1">
                  {item.label.props.children}
                </span>
              </Link>
            ))}
          </div>
        </div>
      </Layout>
    </Layout>
  );
};

// 主应用组件
const App: React.FC = () => {
  const location = useLocation();
  const isLoginPage = location.pathname === '/login';

  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route
        path="/*"
        element={
          <ProtectedRoute>
            <MainLayout />
          </ProtectedRoute>
        }
      />
    </Routes>
  );
};

export default App;
