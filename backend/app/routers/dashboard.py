from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.models.base import get_db
from app.services.dashboard import DashboardService
from app.schemas.metrics import DashboardSummary, MetricTrend, MetricComparison

router = APIRouter(prefix="/dashboard", tags=["看板"])


@router.get("/summary", response_model=DashboardSummary)
def get_dashboard_summary(
    institution_id: str = Query(..., description="机构ID"),
    year: int = Query(..., description="年份"),
    month: int = Query(..., ge=1, le=12, description="月份"),
    db: Session = Depends(get_db)
):
    """获取看板汇总数据"""
    try:
        return DashboardService.get_summary(db, institution_id, year, month)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/trends", response_model=List[MetricTrend])
def get_metric_trends(
    institution_id: str = Query(..., description="机构ID"),
    metric_codes: List[str] = Query(..., description="指标编码列表"),
    start_year: int = Query(..., description="开始年份"),
    start_month: int = Query(..., ge=1, le=12, description="开始月份"),
    end_year: int = Query(..., description="结束年份"),
    end_month: int = Query(..., ge=1, le=12, description="结束月份"),
    db: Session = Depends(get_db)
):
    """获取指标趋势"""
    return DashboardService.get_trends(
        db, institution_id, metric_codes,
        start_year, start_month, end_year, end_month
    )


@router.get("/comparison", response_model=MetricComparison)
def get_metric_comparison(
    institution_ids: List[str] = Query(..., description="机构ID列表"),
    metric_code: str = Query(..., description="指标编码"),
    year: int = Query(..., description="年份"),
    month: int = Query(..., ge=1, le=12, description="月份"),
    db: Session = Depends(get_db)
):
    """获取多机构指标对比"""
    return DashboardService.get_comparison(db, institution_ids, metric_code, year, month)
