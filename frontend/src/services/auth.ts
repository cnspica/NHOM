/**
 * 认证相关API服务
 */
import api from './api';
import type { User, LoginFormData, RegisterFormData, AuthResponse } from '../types/auth';

export const authApi = {
  /**
   * 用户登录
   */
  login: (data: LoginFormData) => {
    const formData = new FormData();
    formData.append('username', data.username);
    formData.append('password', data.password);
    
    return api.post<AuthResponse>('/auth/login', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
  },

  /**
   * 用户注册
   */
  register: (data: RegisterFormData) => {
    return api.post<User>('/auth/register', data);
  },

  /**
   * 获取当前用户信息
   */
  getMe: () => {
    return api.get<User>('/auth/me');
  },

  /**
   * 用户登出
   */
  logout: () => {
    return api.post('/auth/logout');
  },
};

export default authApi;
