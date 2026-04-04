from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_
from decimal import Decimal

from app.models.metrics import MonthlyMetrics
from app.schemas.metrics import MonthlyMetricsCreate, MonthlyMetricsUpdate


class MetricsService:
    """指标服务"""
    
    @staticmethod
    def create(db: Session, data: MonthlyMetricsCreate) -> MonthlyMetrics:
        """创建月度指标"""
        # 检查是否已存在
        existing = db.query(MonthlyMetrics).filter(
            and_(
                MonthlyMetrics.institution_id == data.institution_id,
                MonthlyMetrics.year == data.year,
                MonthlyMetrics.month == data.month
            )
        ).first()
        
        if existing:
            raise ValueError("该月份数据已存在")
        
        # 计算派生指标
        db_obj = MonthlyMetrics(**data.model_dump())
        db_obj = MetricsService._calculate_derived_metrics(db_obj)
        
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    @staticmethod
    def update(db: Session, id: str, data: MonthlyMetricsUpdate) -> MonthlyMetrics:
        """更新月度指标"""
        db_obj = db.query(MonthlyMetrics).filter(MonthlyMetrics.id == id).first()
        if not db_obj:
            raise ValueError("数据不存在")
        
        update_data = data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        
        # 重新计算派生指标
        db_obj = MetricsService._calculate_derived_metrics(db_obj)
        db_obj.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    @staticmethod
    def get_by_id(db: Session, id: str) -> Optional[MonthlyMetrics]:
        """根据ID获取"""
        return db.query(MonthlyMetrics).filter(MonthlyMetrics.id == id).first()
    
    @staticmethod
    def get_by_period(
        db: Session, 
        institution_id: str, 
        year: int, 
        month: int
    ) -> Optional[MonthlyMetrics]:
        """根据期间获取"""
        return db.query(MonthlyMetrics).filter(
            and_(
                MonthlyMetrics.institution_id == institution_id,
                MonthlyMetrics.year == year,
                MonthlyMetrics.month == month
            )
        ).first()
    
    @staticmethod
    def list_by_institution(
        db: Session,
        institution_id: str,
        skip: int = 0,
        limit: int = 100
    ) -> List[MonthlyMetrics]:
        """获取机构的所有月度数据"""
        return db.query(MonthlyMetrics).filter(
            MonthlyMetrics.institution_id == institution_id
        ).order_by(
            MonthlyMetrics.year.desc(),
            MonthlyMetrics.month.desc()
        ).offset(skip).limit(limit).all()
    
    @staticmethod
    def delete(db: Session, id: str) -> bool:
        """删除月度指标"""
        db_obj = db.query(MonthlyMetrics).filter(MonthlyMetrics.id == id).first()
        if not db_obj:
            return False
        
        db.delete(db_obj)
        db.commit()
        return True
    
    @staticmethod
    def _calculate_derived_metrics(obj: MonthlyMetrics) -> MonthlyMetrics:
        """计算派生指标"""
        # 利润率
        if obj.revenue and float(obj.revenue) > 0:
            obj.profit_margin = Decimal(float(obj.operating_profit or 0) / float(obj.revenue) * 100)
        
        # 入住率
        if obj.total_beds and obj.total_beds > 0:
            obj.occupancy_rate = Decimal(float(obj.occupied_beds or 0) / obj.total_beds * 100)
        
        # 等级照护比例
        if obj.total_elderly and obj.total_elderly > 0:
            obj.care_level_ratio = Decimal(float(obj.care_level_count or 0) / obj.total_elderly * 100)
        
        # 人效
        if obj.labor_cost and float(obj.labor_cost) > 0:
            obj.hr_efficiency_with_outsource = Decimal(float(obj.revenue or 0) / float(obj.labor_cost))
            obj.hr_efficiency_without_outsource = obj.hr_efficiency_with_outsource
        
        # 人力费用占比
        if obj.revenue and float(obj.revenue) > 0:
            obj.labor_cost_ratio = Decimal(float(obj.labor_cost or 0) / float(obj.revenue) * 100)
        
        # 床均收入
        if obj.occupied_beds and obj.occupied_beds > 0:
            obj.revenue_per_bed = Decimal(float(obj.revenue or 0) / obj.occupied_beds)
        
        # 床均收益
        if obj.occupied_beds and obj.occupied_beds > 0:
            obj.profit_per_bed = Decimal(float(obj.operating_profit or 0) / obj.occupied_beds)
        
        # 净增床位
        obj.net_beds = (obj.new_beds or 0) - (obj.left_beds or 0)
        
        return obj


from datetime import datetime
