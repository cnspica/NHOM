/**
 * 认证相关Hook
 */
import { useState, useEffect, useCallback } from 'react';
import { message } from 'antd';
import { authApi } from '../services/auth';
import type { User, LoginFormData, RegisterFormData, AuthResponse } from '../types/auth';

const TOKEN_KEY = 'elderly_care_token';
const USER_KEY = 'elderly_care_user';

export const useAuth = () => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  // 初始化时从localStorage读取
  useEffect(() => {
    const storedToken = localStorage.getItem(TOKEN_KEY);
    const storedUser = localStorage.getItem(USER_KEY);
    
    if (storedToken && storedUser) {
      setToken(storedToken);
      setUser(JSON.parse(storedUser));
      setIsAuthenticated(true);
    }
    setLoading(false);
  }, []);

  /**
   * 登录
   */
  const login = useCallback(async (data: LoginFormData) => {
    try {
      setLoading(true);
      const response = await authApi.login(data);
      
      // 响应拦截器已返回 response.data，这里显式断言以匹配运行时行为
      const { access_token, user: userData } = response as unknown as AuthResponse;
      
      // 保存到localStorage
      localStorage.setItem(TOKEN_KEY, access_token);
      localStorage.setItem(USER_KEY, JSON.stringify(userData));
      
      // 更新状态
      setToken(access_token);
      setUser(userData);
      setIsAuthenticated(true);
      
      message.success('登录成功');
      return true;
    } catch (error: any) {
      message.error(error.response?.data?.detail || '登录失败');
      return false;
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * 注册
   */
  const register = useCallback(async (data: RegisterFormData) => {
    try {
      setLoading(true);
      await authApi.register(data);
      message.success('注册成功，请登录');
      return true;
    } catch (error: any) {
      message.error(error.response?.data?.detail || '注册失败');
      return false;
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * 登出
   */
  const logout = useCallback(async () => {
    try {
      await authApi.logout();
    } catch (error) {
      // 忽略错误
    } finally {
      // 清除localStorage
      localStorage.removeItem(TOKEN_KEY);
      localStorage.removeItem(USER_KEY);
      
      // 重置状态
      setToken(null);
      setUser(null);
      setIsAuthenticated(false);
      
      message.success('已登出');
    }
  }, []);

  /**
   * 更新用户信息
   */
  const updateUser = useCallback((userData: User) => {
    setUser(userData);
    localStorage.setItem(USER_KEY, JSON.stringify(userData));
  }, []);

  return {
    user,
    token,
    loading,
    isAuthenticated,
    login,
    register,
    logout,
    updateUser,
  };
};

export default useAuth;
