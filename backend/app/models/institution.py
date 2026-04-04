import uuid
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Enum, Text
from sqlalchemy.dialects.postgresql import UUID
from app.models.base import Base
import enum


class InstitutionType(str, enum.Enum):
    """机构类型"""
    APARTMENT = "apartment"      # 养老公寓
    INSTITUTION = "institution"  # 养老机构


class Institution(Base):
    """养老机构信息"""
    __tablename__ = "institutions"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    code = Column(String(20), unique=True, nullable=False, index=True, comment="机构编码")
    name = Column(String(100), nullable=False, comment="机构名称")
    type = Column(Enum(InstitutionType), nullable=False, comment="机构类型")
    region = Column(String(50), nullable=True, comment="所属区域")
    
    # 规模信息
    total_beds = Column(Integer, default=0, comment="总床位数")
    total_rooms = Column(Integer, default=0, comment="总房间数")
    single_rooms = Column(Integer, default=0, comment="单人间数")
    double_rooms = Column(Integer, default=0, comment="双人间数")
    
    # 建筑信息
    building_area = Column(Integer, default=0, comment="建筑面积(平方米)")
    
    # 状态
    status = Column(String(20), default="active", comment="状态: active/inactive")
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow, comment="创建时间")
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, comment="更新时间")
    
    def __repr__(self):
        return f"<Institution {self.code}: {self.name}>"
