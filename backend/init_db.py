"""
数据库初始化脚本
生成示范数据并导入数据库
"""

import sys
import os

# 添加backend到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.models.base import SessionLocal, engine, Base
from app.models.user import User
from app.services.auth import get_password_hash
from app.utils.data_generator import init_sample_data


def create_default_users(db):
    """创建默认用户"""
    # 检查是否已存在用户
    existing_user = db.query(User).filter(User.username == "admin").first()
    if existing_user:
        print("OK 默认用户已存在")
        return
    
    # 创建管理员用户
    admin_user = User(
        username="admin",
        email="admin@example.com",
        hashed_password=get_password_hash("admin123"),
        full_name="系统管理员",
        role="admin",
        is_active=True
    )
    db.add(admin_user)
    
    # 创建普通用户
    normal_user = User(
        username="user",
        email="user@example.com",
        hashed_password=get_password_hash("user123"),
        full_name="普通用户",
        role="user",
        is_active=True
    )
    db.add(normal_user)
    
    db.commit()
    print("OK 已创建默认用户 (admin/admin123, user/user123)")


def main():
    print("=" * 60)
    print("养老机构运营北极星指标系统 Lite版 (NHOM) - 数据库初始化")
    print("=" * 60)
    
    # 创建表
    print("\n[1/4] 创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("OK 数据库表创建完成")
    
    # 生成示范数据
    print("\n[2/4] 生成示范数据...")
    db = SessionLocal()
    try:
        result = init_sample_data(db)
        print(f"OK 已创建 {result['institutions_count']} 个示范机构")
        print(f"OK 已创建 {result['metrics_count']} 条月度指标数据")
    except Exception as e:
        print(f"ERROR 数据生成失败: {e}")
        raise
    finally:
        db.close()
    
    # 创建默认用户
    print("\n[3/4] 创建默认用户...")
    db = SessionLocal()
    try:
        create_default_users(db)
    except Exception as e:
        print(f"ERROR 创建用户失败: {e}")
        raise
    finally:
        db.close()
    
    print("\n[4/4] 初始化完成!")
    print("=" * 60)
    print("API服务已就绪，请运行: python -m uvicorn app.main:app --reload")
    print("Swagger文档: http://localhost:8000/docs")
    print("=" * 60)


if __name__ == "__main__":
    main()
