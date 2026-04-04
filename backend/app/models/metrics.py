import uuid
from datetime import datetime
from decimal import Decimal
from sqlalchemy import Column, String, Integer, DateTime, Numeric, ForeignKey, Enum, Text, Boolean
from sqlalchemy.orm import relationship
from app.models.base import Base
import enum


class MetricCategory(str, enum.Enum):
    """指标类别"""
    FINANCIAL = "financial"       # 财务指标
    OPERATIONAL = "operational"   # 运营指标
    SERVICE = "service"           # 服务指标
    HUMAN_RESOURCE = "hr"         # 人力指标
    EFFICIENCY = "efficiency"     # 效率指标


class PeriodType(str, enum.Enum):
    """周期类型"""
    MONTH = "month"
    QUARTER = "quarter"
    YEAR = "year"


class MetricDefinition(Base):
    """指标定义"""
    __tablename__ = "metric_definitions"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    code = Column(String(50), unique=True, nullable=False, index=True, comment="指标编码")
    name = Column(String(100), nullable=False, comment="指标名称")
    category = Column(Enum(MetricCategory), nullable=False, comment="指标类别")
    
    # 计算与展示
    formula = Column(Text, nullable=True, comment="计算公式")
    unit = Column(String(20), nullable=True, comment="单位")
    description = Column(Text, nullable=True, comment="指标说明")
    
    # 标记
    is_north_star = Column(Boolean, default=False, comment="是否北极星指标")
    sort_order = Column(Integer, default=0, comment="排序")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class MonthlyMetrics(Base):
    """月度经营指标数据"""
    __tablename__ = "monthly_metrics"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    institution_id = Column(String(36), ForeignKey("institutions.id"), nullable=False, index=True)
    year = Column(Integer, nullable=False, comment="年份")
    month = Column(Integer, nullable=False, comment="月份")
    
    # ========== 财务指标 ==========
    # 收入
    revenue = Column(Numeric(18, 2), default=0, comment="营业收入(万元)")
    basic_income = Column(Numeric(18, 2), default=0, comment="基础收入(万元)")
    special_income = Column(Numeric(18, 2), default=0, comment="特约收入(万元)")
    catering_income = Column(Numeric(18, 2), default=0, comment="餐饮收入(万元)")
    value_added_income = Column(Numeric(18, 2), default=0, comment="增值性收入(万元)")
    subsidy_income = Column(Numeric(18, 2), default=0, comment="补贴收入(万元)")
    
    # 成本
    operating_cost = Column(Numeric(18, 2), default=0, comment="营业成本(万元)")
    labor_cost = Column(Numeric(18, 2), default=0, comment="人力成本(万元)")
    material_cost = Column(Numeric(18, 2), default=0, comment="物料成本(万元)")
    
    # 利润
    operating_profit = Column(Numeric(18, 2), default=0, comment="营业利润(万元)")
    profit_margin = Column(Numeric(5, 2), default=0, comment="营业利润率(%)")
    cash_flow = Column(Numeric(18, 2), default=0, comment="现金净流量(万元)")
    
    # ========== 运营指标 ==========
    # 入住情况
    total_beds = Column(Integer, default=0, comment="总床位数")
    occupied_beds = Column(Integer, default=0, comment="期末在住床位数")
    avg_occupied_beds = Column(Integer, default=0, comment="平均在住床位数")
    occupancy_rate = Column(Numeric(5, 2), default=0, comment="期末入住率(%)")
    avg_occupancy_rate = Column(Numeric(5, 2), default=0, comment="平均入住率(%)")
    
    # 新增/离院
    new_beds = Column(Integer, default=0, comment="新增床位")
    left_beds = Column(Integer, default=0, comment="离院床位")
    net_beds = Column(Integer, default=0, comment="净增床位")
    
    # 包房
    private_room_count = Column(Integer, default=0, comment="包房数")
    private_room_rate = Column(Numeric(5, 2), default=0, comment="包房率(%)")
    
    # 照护
    total_elderly = Column(Integer, default=0, comment="在院老人总数")
    care_level_count = Column(Integer, default=0, comment="等级照护人数")
    care_level_ratio = Column(Numeric(5, 2), default=0, comment="等级照护比例(%)")
    one_to_one_care = Column(Integer, default=0, comment="一对一照护人数")
    
    # 照护比
    care_ratio_with_outsource = Column(Numeric(5, 2), default=0, comment="养护照护比(含外包)")
    care_ratio_without_outsource = Column(Numeric(5, 2), default=0, comment="养护照护比(不含外包)")
    
    # ========== 人力指标 ==========
    total_staff = Column(Integer, default=0, comment="员工总数")
    care_staff = Column(Integer, default=0, comment="护理员人数")
    nurse_count = Column(Integer, default=0, comment="护士人数")
    doctor_count = Column(Integer, default=0, comment="医生人数")
    management_count = Column(Integer, default=0, comment="管理人员数")
    
    staff_ratio = Column(Numeric(5, 2), default=0, comment="员工比例(%)")
    management_ratio = Column(Numeric(5, 2), default=0, comment="管理人员比例(%)")
    certification_rate = Column(Numeric(5, 2), default=0, comment="专业岗位持证率(%)")
    
    # 效能
    hr_efficiency_with_outsource = Column(Numeric(8, 2), default=0, comment="人效(含外包)")
    hr_efficiency_without_outsource = Column(Numeric(8, 2), default=0, comment="人效(不含外包)")
    labor_cost_ratio = Column(Numeric(5, 2), default=0, comment="人力费用占比(%)")
    profit_per_capita = Column(Numeric(8, 2), default=0, comment="人均利润贡献(万元/人)")
    
    # 稳定
    turnover_rate = Column(Numeric(5, 2), default=0, comment="员工年度离职率(%)")
    training_rate = Column(Numeric(5, 2), default=0, comment="年度技术培训率(%)")
    
    # ========== 服务指标 ==========
    satisfaction_rate = Column(Numeric(5, 2), default=0, comment="住户满意率(%)")
    family_satisfaction_rate = Column(Numeric(5, 2), default=0, comment="家属满意率(%)")
    service_completion_rate = Column(Numeric(5, 2), default=0, comment="服务提供完成率(%)")
    
    # 安全
    infection_rate = Column(Numeric(8, 4), default=0, comment="院感发生率(%)")
    fall_rate = Column(Numeric(8, 4), default=0, comment="跌倒发生率(%)")
    pressure_sore_rate = Column(Numeric(8, 4), default=0, comment="压疮发生率(%)")
    
    # ========== 效率指标 ==========
    # 床效
    revenue_per_bed = Column(Numeric(8, 2), default=0, comment="床均收入(万元/床/月)")
    cost_per_bed = Column(Numeric(8, 2), default=0, comment="床均成本(万元/床/月)")
    profit_per_bed = Column(Numeric(8, 2), default=0, comment="床均收益(万元/床/月)")
    
    # 坪效
    space_efficiency = Column(Numeric(8, 2), default=0, comment="平效(元/㎡/天)")
    
    # 户效
    revenue_per_household = Column(Numeric(8, 2), default=0, comment="长照户均收入(万元/户/月)")
    profit_per_household = Column(Numeric(8, 2), default=0, comment="单户利润(万元/户/月)")
    sales_cost_per_household = Column(Numeric(8, 2), default=0, comment="单户销售成本(万元/户)")
    
    # 照护收入
    care_revenue_per_person = Column(Numeric(8, 2), default=0, comment="等级照护人均收入(万元/人/月)")
    
    # ========== 预算与对比 ==========
    revenue_budget = Column(Numeric(18, 2), default=0, comment="收入预算(万元)")
    cost_budget = Column(Numeric(18, 2), default=0, comment="成本预算(万元)")
    profit_budget = Column(Numeric(18, 2), default=0, comment="利润预算(万元)")
    
    revenue_yoy = Column(Numeric(5, 2), default=0, comment="收入同比变化(%)")
    revenue_mom = Column(Numeric(5, 2), default=0, comment="收入环比变化(%)")
    
    # 关联
    institution = relationship("Institution", backref="monthly_metrics")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<MonthlyMetrics {self.institution_id} {self.year}-{self.month}>"


class MetricHistory(Base):
    """指标历史数据（用于灵活查询）"""
    __tablename__ = "metric_history"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    metric_id = Column(String(36), ForeignKey("metric_definitions.id"), nullable=False)
    institution_id = Column(String(36), ForeignKey("institutions.id"), nullable=False)
    
    period_type = Column(Enum(PeriodType), nullable=False, comment="周期类型")
    period_value = Column(String(20), nullable=False, comment="周期值，如2023-08")
    
    actual_value = Column(Numeric(18, 4), default=0, comment="实际值")
    target_value = Column(Numeric(18, 4), default=0, comment="目标值")
    yoy_change = Column(Numeric(8, 2), default=0, comment="同比变化(%)")
    mom_change = Column(Numeric(8, 2), default=0, comment="环比变化(%)")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<MetricHistory {self.metric_id} {self.period_value}>"
