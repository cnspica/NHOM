// 机构类型
export interface Institution {
  id: string;
  code: string;
  name: string;
  type: 'nursing_home' | 'apartment' | 'community' | 'day_care';
  region: string;
  address?: string;
  total_beds: number;
  total_rooms: number;
  single_rooms?: number;
  double_rooms?: number;
  building_area: number;
  status: 'active' | 'inactive' | 'construction';
  contact_person?: string;
  contact_phone?: string;
  description?: string;
  created_at: string;
  updated_at: string;
}

// 月度指标
export interface MonthlyMetrics {
  id: string;
  institution_id: string;
  year: number;
  month: number;
  
  // 财务指标
  revenue: number;
  operating_cost: number;
  operating_profit: number;
  profit_margin: number;
  cash_flow: number;
  
  // 运营指标
  occupancy_rate: number;
  avg_occupancy_rate: number;
  care_level_ratio: number;
  
  // 人力指标
  total_staff: number;
  care_staff: number;
  hr_efficiency_with_outsource: number;
  labor_cost_ratio: number;
  
  // 服务指标
  satisfaction_rate: number;
  service_completion_rate: number;
  
  // 效率指标
  revenue_per_bed: number;
  profit_per_bed: number;
  space_efficiency: number;
  
  created_at: string;
  updated_at: string;
}

// 指标汇总项
export interface MetricSummaryItem {
  code: string;
  name: string;
  value: number;
  unit: string;
  target?: number;
  yoy_change?: number;
  mom_change?: number;
  trend: 'up' | 'down' | 'stable';
}

// 看板汇总
export interface DashboardSummary {
  institution_id: string;
  institution_name: string;
  period: string;
  north_star_metrics: MetricSummaryItem[];
  financial_summary: MetricSummaryItem[];
  operational_summary: MetricSummaryItem[];
  service_summary: MetricSummaryItem[];
  hr_summary: MetricSummaryItem[];
}

// 趋势数据点
export interface MetricTrendPoint {
  period: string;
  value: number;
  target?: number;
}

// 指标趋势
export interface MetricTrend {
  metric_code: string;
  metric_name: string;
  unit: string;
  data: MetricTrendPoint[];
}

// API响应
export interface ApiResponse<T> {
  data: T;
  message?: string;
  code: number;
}

// 表单数据
export interface MetricsFormData {
  institution_id: string;
  year: number;
  month: number;
  revenue: number;
  operating_cost: number;
  operating_profit: number;
  cash_flow: number;
  total_beds: number;
  occupied_beds: number;
  total_elderly: number;
  care_level_count: number;
  total_staff: number;
  care_staff: number;
  labor_cost: number;
  satisfaction_rate: number;
  service_completion_rate: number;
}
