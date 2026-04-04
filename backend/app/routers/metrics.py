from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.models.base import get_db
from app.services.metrics import MetricsService
from app.schemas.metrics import (
    MonthlyMetricsCreate,
    MonthlyMetricsResponse,
    MonthlyMetricsUpdate,
    MonthlyMetricsList,
    MetricsFormData
)

router = APIRouter(prefix="/metrics", tags=["指标管理"])


@router.get("/monthly", response_model=MonthlyMetricsList)
def list_monthly_metrics(
    institution_id: str = Query(..., description="机构ID"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取月度指标列表"""
    items = MetricsService.list_by_institution(db, institution_id, skip, limit)
    total = len(items)  # 简化处理
    return MonthlyMetricsList(items=items, total=total)


@router.get("/monthly/{metric_id}", response_model=MonthlyMetricsResponse)
def get_monthly_metric(metric_id: str, db: Session = Depends(get_db)):
    """获取月度指标详情"""
    metric = MetricsService.get_by_id(db, metric_id)
    if not metric:
        raise HTTPException(status_code=404, detail="数据不存在")
    return metric


@router.get("/monthly/by-period", response_model=MonthlyMetricsResponse)
def get_monthly_metric_by_period(
    institution_id: str = Query(..., description="机构ID"),
    year: int = Query(..., description="年份"),
    month: int = Query(..., ge=1, le=12, description="月份"),
    db: Session = Depends(get_db)
):
    """根据期间获取月度指标"""
    metric = MetricsService.get_by_period(db, institution_id, year, month)
    if not metric:
        raise HTTPException(status_code=404, detail="该月份数据不存在")
    return metric


@router.post("/monthly", response_model=MonthlyMetricsResponse)
def create_monthly_metric(data: MonthlyMetricsCreate, db: Session = Depends(get_db)):
    """创建月度指标"""
    try:
        return MetricsService.create(db, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.put("/monthly/{metric_id}", response_model=MonthlyMetricsResponse)
def update_monthly_metric(
    metric_id: str,
    data: MonthlyMetricsUpdate,
    db: Session = Depends(get_db)
):
    """更新月度指标"""
    try:
        return MetricsService.update(db, metric_id, data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/monthly/{metric_id}")
def delete_monthly_metric(metric_id: str, db: Session = Depends(get_db)):
    """删除月度指标"""
    success = MetricsService.delete(db, metric_id)
    if not success:
        raise HTTPException(status_code=404, detail="数据不存在")
    return {"message": "删除成功"}


@router.post("/monthly/form", response_model=MonthlyMetricsResponse)
def submit_metrics_form(data: MetricsFormData, db: Session = Depends(get_db)):
    """提交指标录入表单"""
    # 转换表单数据为模型数据
    create_data = MonthlyMetricsCreate(
        institution_id=data.institution_id,
        year=data.year,
        month=data.month,
        revenue=data.revenue,
        operating_cost=data.operating_cost,
        operating_profit=data.operating_profit,
        cash_flow=data.cash_flow,
        total_beds=data.total_beds,
        occupied_beds=data.occupied_beds,
        total_elderly=data.total_elderly,
        care_level_count=data.care_level_count,
        total_staff=data.total_staff,
        care_staff=data.care_staff,
        labor_cost=data.labor_cost,
        satisfaction_rate=data.satisfaction_rate,
        service_completion_rate=data.service_completion_rate
    )
    
    try:
        return MetricsService.create(db, create_data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
