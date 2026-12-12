import axios, { AxiosInstance, AxiosError } from 'axios';
import { message } from 'antd';
import type {
  Institution,
  DashboardSummary,
  MetricTrend,
  MonthlyMetrics,
  MetricsFormData,
} from '../types';

// 创建axios实例
const api: AxiosInstance = axios.create({
  baseURL: '/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器 - 添加token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('elderly_care_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error: AxiosError) => {
    const status = error.response?.status;
    const errorData = error.response?.data as { detail?: string } | undefined;
    const errorMessage = errorData?.detail || '请求失败';
    
    // 处理401未授权错误
    if (status === 401) {
      message.error('登录已过期，请重新登录');
      localStorage.removeItem('elderly_care_token');
      localStorage.removeItem('elderly_care_user');
      window.location.href = '/login';
    } else {
      message.error(errorMessage);
    }
    
    return Promise.reject(error);
  }
);

// 机构API
export const institutionApi = {
  // 获取机构列表
  getList: (params?: { skip?: number; limit?: number }) =>
    api.get<{ items: Institution[]; total: number }>('/institutions', { params }),

  // 获取机构详情
  getById: (id: string) => api.get<Institution>(`/institutions/${id}`),

  // 创建机构
  create: (data: Partial<Institution>) => api.post<Institution>('/institutions', data),

  // 更新机构
  update: (id: string, data: Partial<Institution>) =>
    api.put<Institution>(`/institutions/${id}`, data),

  // 删除机构
  delete: (id: string) => api.delete(`/institutions/${id}`),
};

// 看板API
export const dashboardApi = {
  // 获取看板汇总
  getSummary: (params: {
    institution_id: string;
    year: number;
    month: number;
  }) => api.get<DashboardSummary>('/dashboard/summary', { params }),

  // 获取指标趋势
  getTrends: (params: {
    institution_id: string;
    metric_codes: string[];
    start_year: number;
    start_month: number;
    end_year: number;
    end_month: number;
  }) => api.get<MetricTrend[]>('/dashboard/trends', { params }),

  // 获取多机构对比
  getComparison: (params: {
    institution_ids: string[];
    metric_code: string;
    year: number;
    month: number;
  }) => api.get('/dashboard/comparison', { params }),
};

// 指标API
export const metricsApi = {
  // 获取月度指标列表
  getList: (params: { institution_id: string; skip?: number; limit?: number }) =>
    api.get<{ items: MonthlyMetrics[]; total: number }>('/metrics/monthly', { params }),

  // 获取月度指标详情
  getById: (id: string) => api.get<MonthlyMetrics>(`/metrics/monthly/${id}`),

  // 根据期间获取
  getByPeriod: (params: { institution_id: string; year: number; month: number }) =>
    api.get<MonthlyMetrics>('/metrics/monthly/by-period', { params }),

  // 创建月度指标
  create: (data: Partial<MonthlyMetrics>) =>
    api.post<MonthlyMetrics>('/metrics/monthly', data),

  // 更新月度指标
  update: (id: string, data: Partial<MonthlyMetrics>) =>
    api.put<MonthlyMetrics>(`/metrics/monthly/${id}`, data),

  // 删除月度指标
  delete: (id: string) => api.delete(`/metrics/monthly/${id}`),

  // 提交表单
  submitForm: (data: MetricsFormData) =>
    api.post<MonthlyMetrics>('/metrics/monthly/form', data),
};

export default api;
