import { useState, useEffect, useCallback } from 'react';
import { dashboardApi } from '../services/api';
import type { DashboardSummary, MetricTrend } from '../types';

interface UseDashboardOptions {
  institutionId: string;
  year: number;
  month: number;
}

export const useDashboard = (options: UseDashboardOptions) => {
  const { institutionId, year, month } = options;
  
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchSummary = useCallback(async () => {
    if (!institutionId) return;
    
    setLoading(true);
    setError(null);
    
    try {
      const response = await dashboardApi.getSummary({
        institution_id: institutionId,
        year,
        month,
      });
      setSummary(response as unknown as DashboardSummary);
    } catch (err) {
      setError('获取看板数据失败');
    } finally {
      setLoading(false);
    }
  }, [institutionId, year, month]);

  useEffect(() => {
    fetchSummary();
  }, [fetchSummary]);

  return {
    summary,
    loading,
    error,
    refresh: fetchSummary,
  };
};

interface UseTrendsOptions {
  institutionId: string;
  metricCodes: string[];
  startYear: number;
  startMonth: number;
  endYear: number;
  endMonth: number;
}

export const useTrends = (options: UseTrendsOptions) => {
  const { institutionId, metricCodes, startYear, startMonth, endYear, endMonth } = options;
  
  const [trends, setTrends] = useState<MetricTrend[]>([]);
  const [loading, setLoading] = useState(false);

  const fetchTrends = useCallback(async () => {
    if (!institutionId || metricCodes.length === 0) return;
    
    setLoading(true);
    
    try {
      const response = await dashboardApi.getTrends({
        institution_id: institutionId,
        metric_codes: metricCodes,
        start_year: startYear,
        start_month: startMonth,
        end_year: endYear,
        end_month: endMonth,
      });
      setTrends(response as unknown as MetricTrend[]);
    } catch (err) {
      console.error('获取趋势数据失败', err);
    } finally {
      setLoading(false);
    }
  }, [institutionId, metricCodes, startYear, startMonth, endYear, endMonth]);

  useEffect(() => {
    fetchTrends();
  }, [fetchTrends]);

  return {
    trends,
    loading,
    refresh: fetchTrends,
  };
};
