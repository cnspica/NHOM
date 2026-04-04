import React from 'react';
import { Select } from 'antd';
import { HomeOutlined } from '@ant-design/icons';
import type { Institution } from '../../types';

const { Option } = Select;

interface InstitutionSelectorProps {
  institutions: Institution[];
  value: string;
  onChange: (value: string) => void;
  loading?: boolean;
  style?: React.CSSProperties;
}

const InstitutionSelector: React.FC<InstitutionSelectorProps> = ({
  institutions,
  value,
  onChange,
  loading = false,
  style,
}) => {
  return (
    <Select
      value={value}
      onChange={onChange}
      loading={loading}
      style={{ width: 200, ...style }}
      placeholder="选择机构"
      prefix={<HomeOutlined />}
    >
      {institutions.map((inst) => (
        <Option key={inst.id} value={inst.id}>
          {inst.name}
        </Option>
      ))}
    </Select>
  );
};

export default InstitutionSelector;
