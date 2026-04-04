from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.institution import InstitutionType


class InstitutionBase(BaseModel):
    """机构基础模型"""
    code: str = Field(..., description="机构编码")
    name: str = Field(..., description="机构名称")
    type: InstitutionType = Field(..., description="机构类型")
    region: Optional[str] = Field(None, description="所属区域")
    total_beds: int = Field(0, description="总床位数")
    total_rooms: int = Field(0, description="总房间数")
    single_rooms: int = Field(0, description="单人间数")
    double_rooms: int = Field(0, description="双人间数")
    building_area: int = Field(0, description="建筑面积(平方米)")


class InstitutionCreate(InstitutionBase):
    """创建机构"""
    pass


class InstitutionUpdate(BaseModel):
    """更新机构"""
    name: Optional[str] = None
    region: Optional[str] = None
    total_beds: Optional[int] = None
    total_rooms: Optional[int] = None
    single_rooms: Optional[int] = None
    double_rooms: Optional[int] = None
    building_area: Optional[int] = None
    status: Optional[str] = None


class InstitutionResponse(InstitutionBase):
    """机构响应模型"""
    id: str
    status: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class InstitutionList(BaseModel):
    """机构列表"""
    items: list[InstitutionResponse]
    total: int
