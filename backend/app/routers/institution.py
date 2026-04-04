from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.models.base import get_db
from app.models.institution import Institution, InstitutionType
from app.schemas.institution import (
    InstitutionCreate, 
    InstitutionResponse, 
    InstitutionUpdate,
    InstitutionList
)

router = APIRouter(prefix="/institutions", tags=["机构管理"])


@router.get("", response_model=InstitutionList)
def list_institutions(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """获取机构列表"""
    total = db.query(Institution).count()
    items = db.query(Institution).offset(skip).limit(limit).all()
    return InstitutionList(items=items, total=total)


@router.get("/{institution_id}", response_model=InstitutionResponse)
def get_institution(institution_id: str, db: Session = Depends(get_db)):
    """获取机构详情"""
    institution = db.query(Institution).filter(Institution.id == institution_id).first()
    if not institution:
        raise HTTPException(status_code=404, detail="机构不存在")
    return institution


@router.post("", response_model=InstitutionResponse)
def create_institution(data: InstitutionCreate, db: Session = Depends(get_db)):
    """创建机构"""
    # 检查编码是否已存在
    existing = db.query(Institution).filter(Institution.code == data.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="机构编码已存在")
    
    institution = Institution(**data.model_dump())
    db.add(institution)
    db.commit()
    db.refresh(institution)
    return institution


@router.put("/{institution_id}", response_model=InstitutionResponse)
def update_institution(
    institution_id: str, 
    data: InstitutionUpdate, 
    db: Session = Depends(get_db)
):
    """更新机构"""
    institution = db.query(Institution).filter(Institution.id == institution_id).first()
    if not institution:
        raise HTTPException(status_code=404, detail="机构不存在")
    
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(institution, field, value)
    
    db.commit()
    db.refresh(institution)
    return institution


@router.delete("/{institution_id}")
def delete_institution(institution_id: str, db: Session = Depends(get_db)):
    """删除机构"""
    institution = db.query(Institution).filter(Institution.id == institution_id).first()
    if not institution:
        raise HTTPException(status_code=404, detail="机构不存在")
    
    db.delete(institution)
    db.commit()
    return {"message": "删除成功"}
