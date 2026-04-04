from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


class MonthlyMetricsBase(BaseModel):
    """月度指标基础模型"""
    institution_id: str
    year: int
    month: int
    
    # 财务指标
    revenue: Decimal = Field(Decimal("0"), description="营业收入(万元)")
    operating_cost: Decimal = Field(Decimal("0"), description="营业成本(万元)")
    operating_profit: Decimal = Field(Decimal("0"), description="营业利润(万元)")
    profit_margin: Decimal = Field(Decimal("0"), description="营业利润率(%)")
    cash_flow: Decimal = Field(Decimal("0"), description="现金净流量(万元)")
    
    # 运营指标
    occupancy_rate: Decimal = Field(Decimal("0"), description="期末入住率(%)")
    avg_occupancy_rate: Decimal = Field(Decimal("0"), description="平均入住率(%)")
    care_level_ratio: Decimal = Field(Decimal("0"), description="等级照护比例(%)")
    
    # 人力指标
    total_staff: int = Field(0, description="员工总数")
    care_staff: int = Field(0, description="护理员人数")
    hr_efficiency_with_outsource: Decimal = Field(Decimal("0"), description="人效(含外包)")
    labor_cost_ratio: Decimal = Field(Decimal("0"), description="人力费用占比(%)")
    
    # 服务指标
    satisfaction_rate: Decimal = Field(Decimal("0"), description="住户满意率(%)")
    service_completion_rate: Decimal = Field(Decimal("0"), description="服务提供完成率(%)")
    
    # 效率指标
    revenue_per_bed: Decimal = Field(Decimal("0"), description="床均收入(万元/床/月)")
    profit_per_bed: Decimal = Field(Decimal("0"), description="床均收益(万元/床/月)")
    space_efficiency: Decimal = Field(Decimal("0"), description="平效(元/㎡/天)")


class MonthlyMetricsCreate(MonthlyMetricsBase):
    """创建月度指标"""
    pass


class MonthlyMetricsUpdate(BaseModel):
    """更新月度指标"""
    revenue: Optional[Decimal] = None
    operating_cost: Optional[Decimal] = None
    operating_profit: Optional[Decimal] = None
    occupancy_rate: Optional[Decimal] = None
    satisfaction_rate: Optional[Decimal] = None


class MonthlyMetricsResponse(MonthlyMetricsBase):
    """月度指标响应"""
    id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class MonthlyMetricsList(BaseModel):
    """月度指标列表"""
    items: List[MonthlyMetricsResponse]
    total: int


# ========== 看板相关模型 ==========

class MetricSummaryItem(BaseModel):
    """指标汇总项"""
    code: str
    name: str
    value: float
    unit: str
    target: Optional[float] = None
    yoy_change: Optional[float] = None
    mom_change: Optional[float] = None
    trend: str = "stable"  # up, down, stable


class DashboardSummary(BaseModel):
    """看板汇总数据"""
    institution_id: str
    institution_name: str
    period: str  # 2023-08
    
    # 北极星指标
    north_star_metrics: List[MetricSummaryItem]
    
    # 分类汇总
    financial_summary: List[MetricSummaryItem]
    operational_summary: List[MetricSummaryItem]
    service_summary: List[MetricSummaryItem]
    hr_summary: List[MetricSummaryItem]


class MetricTrendPoint(BaseModel):
    """指标趋势点"""
    period: str
    value: float
    target: Optional[float] = None


class MetricTrend(BaseModel):
    """指标趋势"""
    metric_code: str
    metric_name: str
    unit: str
    data: List[MetricTrendPoint]


class ComparisonItem(BaseModel):
    """对比项"""
    institution_id: str
    institution_name: str
    value: float
    rank: int


class MetricComparison(BaseModel):
    """指标对比"""
    metric_code: str
    metric_name: str
    unit: str
    institutions: List[ComparisonItem]


# ========== 录入表单模型 ==========

class MetricsFormData(BaseModel):
    """指标录入表单数据"""
    institution_id: str
    year: int
    month: int
    
    # 财务数据
    revenue: Decimal
    operating_cost: Decimal
    operating_profit: Decimal
    cash_flow: Decimal
    
    # 运营数据
    total_beds: int
    occupied_beds: int
    total_elderly: int
    care_level_count: int
    
    # 人力数据
    total_staff: int
    care_staff: int
    labor_cost: Decimal
    
    # 服务数据
    satisfaction_rate: Decimal
    service_completion_rate: Decimal
