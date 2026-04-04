import React from 'react';
import { DatePicker, Select, Space } from 'antd';
import type { Dayjs } from 'dayjs';
import dayjs from 'dayjs';

const { Option } = Select;

interface PeriodSelectorProps {
  year: number;
  month: number;
  onChange: (year: number, month: number) => void;
  allowYearOnly?: boolean;
}

const PeriodSelector: React.FC<PeriodSelectorProps> = ({
  year,
  month,
  onChange,
  allowYearOnly = false,
}) => {
  const currentYear = dayjs().year();
  const years = Array.from({ length: 5 }, (_, i) => currentYear - 2 + i);
  const months = Array.from({ length: 12 }, (_, i) => i + 1);

  return (
    <Space>
      <Select
        value={year}
        onChange={(value) => onChange(value, month)}
        style={{ width: 100 }}
        placeholder="选择年份"
      >
        {years.map((y) => (
          <Option key={y} value={y}>
            {y}年
          </Option>
        ))}
      </Select>
      
      {!allowYearOnly && (
        <Select
          value={month}
          onChange={(value) => onChange(year, value)}
          style={{ width: 90 }}
          placeholder="选择月份"
        >
          {months.map((m) => (
            <Option key={m} value={m}>
              {m}月
            </Option>
          ))}
        </Select>
      )}
    </Space>
  );
};

export default PeriodSelector;
