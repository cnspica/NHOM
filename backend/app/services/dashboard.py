from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from decimal import Decimal

from app.models.metrics import MonthlyMetrics
from app.models.institution import Institution
from app.schemas.metrics import (
    DashboardSummary, 
    MetricSummaryItem, 
    MetricTrend, 
    MetricTrendPoint,
    MetricComparison,
    ComparisonItem
)


class DashboardService:
    """看板服务"""
    
    # 北极星指标定义
    NORTH_STAR_METRICS = [
        {"code": "revenue", "name": "营业收入", "unit": "万元"},
        {"code": "profit_margin", "name": "营业利润率", "unit": "%"},
        {"code": "occupancy_rate", "name": "期末入住率", "unit": "%"},
        {"code": "satisfaction_rate", "name": "住户满意率", "unit": "%"},
        {"code": "hr_efficiency", "name": "人效(含外包)", "unit": ""},
        {"code": "cash_flow", "name": "现金净流量", "unit": "万元"},
    ]
    
    @staticmethod
    def get_summary(db: Session, institution_id: str, year: int, month: int) -> DashboardSummary:
        """获取看板汇总数据"""
        # 获取机构信息
        institution = db.query(Institution).filter(Institution.id == institution_id).first()
        if not institution:
            raise ValueError("机构不存在")
        
        # 获取当前月份数据
        current = db.query(MonthlyMetrics).filter(
            MonthlyMetrics.institution_id == institution_id,
            MonthlyMetrics.year == year,
            MonthlyMetrics.month == month
        ).first()
        
        if not current:
            raise ValueError("该月份数据不存在")
        
        # 获取上月数据用于环比
        prev_month = month - 1 if month > 1 else 12
        prev_year = year if month > 1 else year - 1
        previous = db.query(MonthlyMetrics).filter(
            MonthlyMetrics.institution_id == institution_id,
            MonthlyMetrics.year == prev_year,
            MonthlyMetrics.month == prev_month
        ).first()
        
        # 构建北极星指标
        north_star_metrics = []
        for metric_def in DashboardService.NORTH_STAR_METRICS:
            code = metric_def["code"]
            value = getattr(current, code, 0) or 0
            
            # 计算环比
            mom_change = None
            if previous:
                prev_value = getattr(previous, code, 0) or 0
                if prev_value and float(prev_value) != 0:
                    mom_change = round((float(value) - float(prev_value)) / float(prev_value) * 100, 2)
            
            # 确定趋势
            trend = "stable"
            if mom_change is not None:
                if mom_change > 5:
                    trend = "up"
                elif mom_change < -5:
                    trend = "down"
            
            north_star_metrics.append(MetricSummaryItem(
                code=code,
                name=metric_def["name"],
                value=float(value),
                unit=metric_def["unit"],
                mom_change=mom_change,
                trend=trend
            ))
        
        # 财务汇总
        financial_summary = [
            MetricSummaryItem(code="revenue", name="营业收入", value=float(current.revenue or 0), unit="万元"),
            MetricSummaryItem(code="operating_cost", name="营业成本", value=float(current.operating_cost or 0), unit="万元"),
            MetricSummaryItem(code="operating_profit", name="营业利润", value=float(current.operating_profit or 0), unit="万元"),
            MetricSummaryItem(code="profit_margin", name="利润率", value=float(current.profit_margin or 0), unit="%"),
            MetricSummaryItem(code="cash_flow", name="现金净流量", value=float(current.cash_flow or 0), unit="万元"),
        ]
        
        # 运营汇总
        operational_summary = [
            MetricSummaryItem(code="occupancy_rate", name="期末入住率", value=float(current.occupancy_rate or 0), unit="%"),
            MetricSummaryItem(code="avg_occupancy_rate", name="平均入住率", value=float(current.avg_occupancy_rate or 0), unit="%"),
            MetricSummaryItem(code="care_level_ratio", name="等级照护比例", value=float(current.care_level_ratio or 0), unit="%"),
            MetricSummaryItem(code="net_beds", name="净增床位", value=float(current.net_beds or 0), unit="床"),
        ]
        
        # 服务汇总
        service_summary = [
            MetricSummaryItem(code="satisfaction_rate", name="住户满意率", value=float(current.satisfaction_rate or 0), unit="%"),
            MetricSummaryItem(code="service_completion_rate", name="服务完成率", value=float(current.service_completion_rate or 0), unit="%"),
            MetricSummaryItem(code="infection_rate", name="院感发生率", value=float(current.infection_rate or 0), unit="%"),
        ]
        
        # 人力汇总
        hr_summary = [
            MetricSummaryItem(code="total_staff", name="员工总数", value=float(current.total_staff or 0), unit="人"),
            MetricSummaryItem(code="hr_efficiency", name="人效", value=float(current.hr_efficiency_with_outsource or 0), unit=""),
            MetricSummaryItem(code="labor_cost_ratio", name="人力费用占比", value=float(current.labor_cost_ratio or 0), unit="%"),
            MetricSummaryItem(code="turnover_rate", name="员工离职率", value=float(current.turnover_rate or 0), unit="%"),
        ]
        
        return DashboardSummary(
            institution_id=institution_id,
            institution_name=institution.name,
            period=f"{year}-{month:02d}",
            north_star_metrics=north_star_metrics,
            financial_summary=financial_summary,
            operational_summary=operational_summary,
            service_summary=service_summary,
            hr_summary=hr_summary
        )
    
    @staticmethod
    def get_trends(
        db: Session, 
        institution_id: str, 
        metric_codes: List[str],
        start_year: int,
        start_month: int,
        end_year: int,
        end_month: int
    ) -> List[MetricTrend]:
        """获取指标趋势"""
        # 查询时间范围内的数据
        metrics = db.query(MonthlyMetrics).filter(
            MonthlyMetrics.institution_id == institution_id,
            ((MonthlyMetrics.year == start_year) & (MonthlyMetrics.month >= start_month)) |
            ((MonthlyMetrics.year > start_year) & (MonthlyMetrics.year < end_year)) |
            ((MonthlyMetrics.year == end_year) & (MonthlyMetrics.month <= end_month))
        ).order_by(MonthlyMetrics.year, MonthlyMetrics.month).all()
        
        # 指标名称映射
        metric_names = {
            "revenue": "营业收入",
            "operating_profit": "营业利润",
            "profit_margin": "营业利润率",
            "occupancy_rate": "期末入住率",
            "satisfaction_rate": "住户满意率",
            "cash_flow": "现金净流量",
            "care_level_ratio": "等级照护比例",
        }
        
        metric_units = {
            "revenue": "万元",
            "operating_profit": "万元",
            "profit_margin": "%",
            "occupancy_rate": "%",
            "satisfaction_rate": "%",
            "cash_flow": "万元",
            "care_level_ratio": "%",
        }
        
        result = []
        for code in metric_codes:
            data_points = []
            for m in metrics:
                value = getattr(m, code, 0) or 0
                data_points.append(MetricTrendPoint(
                    period=f"{m.year}-{m.month:02d}",
                    value=float(value)
                ))
            
            result.append(MetricTrend(
                metric_code=code,
                metric_name=metric_names.get(code, code),
                unit=metric_units.get(code, ""),
                data=data_points
            ))
        
        return result
    
    @staticmethod
    def get_comparison(
        db: Session,
        institution_ids: List[str],
        metric_code: str,
        year: int,
        month: int
    ) -> MetricComparison:
        """获取多机构对比"""
        # 查询所有机构的数据
        metrics = db.query(MonthlyMetrics, Institution).join(
            Institution, MonthlyMetrics.institution_id == Institution.id
        ).filter(
            MonthlyMetrics.institution_id.in_(institution_ids),
            MonthlyMetrics.year == year,
            MonthlyMetrics.month == month
        ).all()
        
        # 构建对比项
        items = []
        for metric, institution in metrics:
            value = getattr(metric, metric_code, 0) or 0
            items.append({
                "institution_id": institution.id,
                "institution_name": institution.name,
                "value": float(value),
            })
        
        # 排序并添加排名
        items.sort(key=lambda x: x["value"], reverse=True)
        comparison_items = [
            ComparisonItem(**item, rank=i+1)
            for i, item in enumerate(items)
        ]
        
        # 指标名称映射
        metric_names = {
            "revenue": "营业收入",
            "operating_profit": "营业利润",
            "profit_margin": "营业利润率",
            "occupancy_rate": "期末入住率",
            "satisfaction_rate": "住户满意率",
        }
        
        return MetricComparison(
            metric_code=metric_code,
            metric_name=metric_names.get(metric_code, metric_code),
            unit="",
            institutions=comparison_items
        )
