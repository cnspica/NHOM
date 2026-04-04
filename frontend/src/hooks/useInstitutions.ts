import { useState, useEffect, useCallback } from 'react';
import { institutionApi } from '../services/api';
import type { Institution } from '../types';

export const useInstitutions = () => {
  const [institutions, setInstitutions] = useState<Institution[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchInstitutions = useCallback(async () => {
    setLoading(true);
    setError(null);
    
    try {
      const response = await institutionApi.getList({ limit: 100 });
      const data = response as unknown as { items: Institution[]; total: number };
      setInstitutions(data.items);
    } catch (err) {
      setError('获取机构列表失败');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchInstitutions();
  }, [fetchInstitutions]);

  return {
    institutions,
    loading,
    error,
    refresh: fetchInstitutions,
  };
};
