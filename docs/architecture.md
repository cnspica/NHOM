# 养老机构运营北极星指标系统 Lite版 (NHOM) - 架构设计文档

## 1. 系统概述

### 1.1 项目背景
基于北京三家养老机构2021年8月运营分析报告，构建一套养老机构运营北极星指标系统 Lite版 (NHOM)，帮助养老机构管理者实时掌握运营状况，做出数据驱动的决策。

### 1.2 核心目标
- 建立北极星指标体系，聚焦关键经营指标
- 提供实时数据看板，支持多维度分析
- 支持移动端访问，随时随地掌握经营动态
- 数据脱敏后作为示范数据，保护敏感信息

## 2. 北极星指标体系设计

### 2.1 核心指标（North Star Metrics）

#### 财务健康度指标
| 指标名称 | 计算公式 | 业务意义 |
|---------|---------|---------|
| 营业收入 | 运营收入总额 | 反映机构整体收入规模 |
| 营业利润率 | 营业利润/营业收入 | 反映盈利能力 |
| 现金净流量 | 经营活动现金流入-流出 | 反映资金健康状况 |
| 预算执行率 | 实际/预算 | 反映预算管理能力 |

#### 运营效率指标
| 指标名称 | 计算公式 | 业务意义 |
|---------|---------|---------|
| 期末入住率 | 期末在住床位/总床位数 | 反映资源利用效率 |
| 平均入住率 | 平均在住床位/总床位数 | 反映月度运营稳定性 |
| 等级照护比例 | 等级照护人数/全部老人人数 | 反映服务深度 |
| 养护照护比 | 居住人数/护理员人数 | 反映人员配置效率 |

#### 服务质量指标
| 指标名称 | 计算公式 | 业务意义 |
|---------|---------|---------|
| 住户满意率 | 满意人数/调研总人数 | 反映服务满意度 |
| 服务提供完成率 | 实际完成数/计划完成数 | 反映服务执行力 |
| 院感发生率 | 感染人日数/总人日数 | 反映安全管理水平 |

#### 人力效能指标
| 指标名称 | 计算公式 | 业务意义 |
|---------|---------|---------|
| 人效（含外包） | 营业收入/人员经费 | 反映人力投入产出 |
| 员工离职率 | 离职人数/平均人数 | 反映团队稳定性 |
| 专业岗位持证率 | 持证人数/专业员工总数 | 反映专业水平 |

### 2.2 指标分类体系

```
指标体系
├── 财务指标
│   ├── 收入类（营业收入、长照收入、增值收入）
│   ├── 成本类（营业成本、人力成本、物料成本）
│   └── 利润类（营业利润、利润率、现金流）
├── 运营指标
│   ├── 入住类（入住率、净增床位、包房率）
│   ├── 照护类（等级照护比例、照护比、能力等级分布）
│   └── 服务类（服务完成率、满意度、投诉率）
├── 人力指标
│   ├── 配置类（员工比例、管理人员比例、照护比）
│   ├── 效能类（人效、人均利润贡献）
│   └── 稳定类（离职率、培训率、持证率）
└── 效率指标
    ├── 床效类（床均收入、床均成本、床均收益）
    ├── 坪效类（平效、单户利润）
    └── 销售类（单户销售成本）
```

## 3. 技术架构

### 3.1 技术栈选型

```
┌─────────────────────────────────────────────────────────────┐
│                      前端层 (Frontend)                       │
│  React 18 + TypeScript + Tailwind CSS + Recharts + Antd     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      API 层 (Backend)                        │
│              FastAPI + SQLAlchemy + Pydantic                │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      数据层 (Database)                       │
│              SQLite (开发) / PostgreSQL (生产)              │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 项目结构

```
NHOM/
├── backend/                    # 后端服务
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI入口
│   │   ├── config.py          # 配置管理
│   │   ├── models/            # 数据模型
│   │   │   ├── __init__.py
│   │   │   ├── base.py        # 基础模型
│   │   │   ├── institution.py # 机构模型
│   │   │   ├── metrics.py     # 指标模型
│   │   │   └── report.py      # 报表模型
│   │   ├── schemas/           # Pydantic模型
│   │   │   ├── __init__.py
│   │   │   ├── institution.py
│   │   │   ├── metrics.py
│   │   │   └── report.py
│   │   ├── routers/           # API路由
│   │   │   ├── __init__.py
│   │   │   ├── dashboard.py   # 看板API
│   │   │   ├── metrics.py     # 指标API
│   │   │   ├── institution.py # 机构API
│   │   │   └── report.py      # 报表API
│   │   ├── services/          # 业务逻辑
│   │   │   ├── __init__.py
│   │   │   ├── dashboard.py
│   │   │   ├── metrics.py
│   │   │   └── report.py
│   │   └── utils/             # 工具函数
│   │       ├── __init__.py
│   │       └── data_generator.py  # 脱敏数据生成
│   ├── alembic/               # 数据库迁移
│   ├── tests/                 # 测试
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                   # 前端应用
│   ├── src/
│   │   ├── components/        # 组件
│   │   │   ├── common/        # 通用组件
│   │   │   ├── dashboard/     # 看板组件
│   │   │   ├── metrics/       # 指标组件
│   │   │   └── forms/         # 表单组件
│   │   ├── pages/             # 页面
│   │   ├── hooks/             # 自定义Hooks
│   │   ├── services/          # API服务
│   │   ├── types/             # TypeScript类型
│   │   ├── utils/             # 工具函数
│   │   ├── App.tsx
│   │   └── main.tsx
│   ├── public/
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   └── vite.config.ts
├── data/                       # 数据文件
│   └── sample_data.json       # 示范数据
├── docs/                       # 文档
└── docker-compose.yml
```

## 4. 数据模型设计

### 4.1 核心实体

```python
# 机构信息
class Institution:
    id: UUID
    code: str                    # 机构编码（脱敏）
    name: str                    # 机构名称（脱敏）
    type: InstitutionType        # 类型：公寓/机构
    region: str                  # 区域
    total_beds: int             # 总床位数
    total_rooms: int            # 总房间数
    created_at: datetime

# 月度经营数据
class MonthlyMetrics:
    id: UUID
    institution_id: UUID
    year: int
    month: int
    
    # 财务指标
    revenue: Decimal            # 营业收入
    operating_cost: Decimal     # 营业成本
    operating_profit: Decimal   # 营业利润
    cash_flow: Decimal          # 现金净流量
    
    # 运营指标
    occupancy_rate: Decimal     # 期末入住率
    avg_occupancy_rate: Decimal # 平均入住率
    care_level_ratio: Decimal   # 等级照护比例
    
    # 人力指标
    total_staff: int            # 员工总数
    care_staff: int             # 护理员人数
    
    # 服务指标
    satisfaction_rate: Decimal  # 满意率
    service_completion_rate: Decimal  # 服务完成率
    
    created_at: datetime
    updated_at: datetime
```

### 4.2 指标维度表

```python
# 指标定义
class MetricDefinition:
    id: UUID
    code: str                   # 指标编码
    name: str                   # 指标名称
    category: MetricCategory    # 指标类别
    formula: str               # 计算公式
    unit: str                  # 单位
    description: str           # 说明
    is_north_star: bool        # 是否北极星指标
    sort_order: int           # 排序

# 指标历史数据
class MetricHistory:
    id: UUID
    metric_id: UUID
    institution_id: UUID
    period_type: PeriodType     # 周期类型：月/季/年
    period_value: str          # 周期值：2021-08
    actual_value: Decimal      # 实际值
    target_value: Decimal      # 目标值
    yoy_change: Decimal        # 同比变化
    mom_change: Decimal        # 环比变化
```

## 5. API 设计

### 5.1 核心接口

```yaml
# 看板数据
GET /api/v1/dashboard/summary
  query: institution_id, period
  response: 北极星指标汇总

GET /api/v1/dashboard/trends
  query: institution_id, metric_codes, start_date, end_date
  response: 指标趋势数据

# 指标管理
GET /api/v1/metrics
  query: category, is_north_star
  response: 指标列表

GET /api/v1/metrics/{code}/history
  query: institution_id, period_type
  response: 指标历史数据

POST /api/v1/metrics/batch
  body: 批量指标数据
  response: 保存结果

# 机构管理
GET /api/v1/institutions
  response: 机构列表

GET /api/v1/institutions/{id}/metrics
  query: year, month
  response: 机构月度指标

# 报表
GET /api/v1/reports/monthly
  query: institution_id, year, month
  response: 月度经营报告

GET /api/v1/reports/comparison
  query: institution_ids, metric_codes, period
  response: 多机构对比报告
```

## 6. 前端设计

### 6.1 页面结构

```
/
├── /dashboard                 # 北极星指标看板（首页）
│   ├── 核心指标卡片区
│   ├── 趋势图表区
│   └── 预警提醒区
├── /metrics                   # 指标管理
│   ├── 指标列表
│   ├── 指标详情
│   └── 指标录入
├── /institutions              # 机构管理
│   ├── 机构列表
│   └── 机构详情
├── /reports                   # 报表中心
│   ├── 月度报告
│   ├── 对比分析
│   └── 自定义报表
└── /settings                  # 系统设置
```

### 6.2 核心组件

```typescript
// 北极星指标卡片
interface NorthStarCardProps {
  metric: {
    code: string;
    name: string;
    value: number;
    unit: string;
    target: number;
    yoyChange: number;
    momChange: number;
    trend: 'up' | 'down' | 'stable';
  };
}

// 趋势图表
interface TrendChartProps {
  data: MetricDataPoint[];
  metrics: string[];
  period: 'month' | 'quarter' | 'year';
}

// 指标录入表单
interface MetricsFormProps {
  institutionId: string;
  year: number;
  month: number;
  onSubmit: (data: MetricsData) => void;
}
```

## 7. 数据脱敏策略

### 7.1 脱敏规则

| 数据类型 | 脱敏方式 | 示例 |
|---------|---------|------|
| 机构名称 | 代号替换 | 双井恭和苑 → 机构A |
| 地理位置 | 区域泛化 | 北京市朝阳区 → 华北区 |
| 具体时间 | 时间偏移 | 2021年8月 → 2023年6月（偏移22个月）|
| 人员姓名 | 删除/替换 | 删除 |
| 金额数据 | 比例保持 | 保持相对比例，绝对值调整 |

### 7.2 示范数据生成

```python
# 生成3个示范机构
institutions = [
    {"code": "INST-A", "name": "颐养苑", "type": "公寓", "beds": 300},
    {"code": "INST-B", "name": "康乐居", "type": "机构", "beds": 250},
    {"code": "INST-C", "name": "福寿园", "type": "机构", "beds": 200},
]

# 生成12个月的历史数据
# 保持原始数据的变化趋势和比例关系
# 调整绝对值使其成为示范数据
```

## 8. 移动端适配策略

### 8.1 响应式断点

```css
/* Tailwind CSS 断点配置 */
screens: {
  'xs': '375px',    /* 小屏手机 */
  'sm': '640px',    /* 大屏手机 */
  'md': '768px',    /* 平板 */
  'lg': '1024px',   /* 小桌面 */
  'xl': '1280px',   /* 大桌面 */
}
```

### 8.2 移动端优化

- 核心指标卡片：单列布局，大字体显示
- 图表：简化展示，支持横向滑动
- 表单：分步骤录入，减少输入项
- 导航：底部标签栏，便于单手操作

## 9. 部署方案

### 9.1 开发环境

```bash
# 后端
pip install -r requirements.txt
uvicorn app.main:app --reload

# 前端
cd frontend
npm install
npm run dev
```

### 9.2 生产部署

```yaml
# docker-compose.yml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend
```

## 10. 开发计划

| 阶段 | 任务 | 预计时间 |
|-----|------|---------|
| 1 | 后端基础架构 + 数据模型 | 2天 |
| 2 | 数据脱敏 + 示范数据 | 1天 |
| 3 | 前端基础架构 + 组件库 | 2天 |
| 4 | 北极星看板开发 | 2天 |
| 5 | 数据录入模块 | 1天 |
| 6 | 移动端适配 | 1天 |
| 7 | 测试优化 | 1天 |

总计：约10个工作日
