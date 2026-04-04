"""
数据脱敏与示范数据生成模块

原始数据来源：北京三家养老机构2021年8月经营分析报告
脱敏规则：
1. 机构名称：使用代号（机构A、机构B、机构C）
2. 时间偏移：2021年8月 → 2023年6月（偏移22个月）
3. 金额数据：保持比例关系，绝对值乘以0.8系数
4. 人员数据：保持比例，绝对值随机微调
"""

import uuid
import random
from decimal import Decimal
from datetime import datetime
from typing import List, Dict


class DataGenerator:
    """示范数据生成器"""
    
    # 机构定义（脱敏后）
    INSTITUTIONS = [
        {
            "code": "INST-A",
            "name": "颐养苑",
            "type": "apartment",
            "region": "华北区",
            "total_beds": 320,
            "total_rooms": 280,
            "single_rooms": 80,
            "double_rooms": 200,
            "building_area": 18500
        },
        {
            "code": "INST-B",
            "name": "康乐居",
            "type": "institution",
            "region": "华北区",
            "total_beds": 260,
            "total_rooms": 180,
            "single_rooms": 60,
            "double_rooms": 120,
            "building_area": 15200
        },
        {
            "code": "INST-C",
            "name": "福寿园",
            "type": "institution",
            "region": "华北区",
            "total_beds": 210,
            "total_rooms": 150,
            "single_rooms": 50,
            "double_rooms": 100,
            "building_area": 12800
        }
    ]
    
    # 基准数据模板（基于原始数据，已脱敏处理）
    BASE_METRICS = {
        "INST-A": {
            # 财务基准（万元）- 基于原始数据*0.8系数
            "revenue_base": 502,  # 628 * 0.8
            "cost_base": 231,     # 289 * 0.8
            "profit_base": 254,   # 317 * 0.8
            "cash_flow_base": 305, # 381 * 0.8
            
            # 运营基准
            "occupancy_base": 99.3,
            "care_level_ratio_base": 50,
            
            # 人力基准
            "staff_base": 85,
            "care_staff_base": 45,
            
            # 服务基准
            "satisfaction_base": 96.5,
        },
        "INST-B": {
            "revenue_base": 384,
            "cost_base": 192,
            "profit_base": 168,
            "cash_flow_base": 216,
            "occupancy_base": 94.2,
            "care_level_ratio_base": 65,
            "staff_base": 72,
            "care_staff_base": 38,
            "satisfaction_base": 94.8,
        },
        "INST-C": {
            "revenue_base": 312,
            "cost_base": 168,
            "profit_base": 128,
            "cash_flow_base": 176,
            "occupancy_base": 91.5,
            "care_level_ratio_base": 72,
            "staff_base": 58,
            "care_staff_base": 32,
            "satisfaction_base": 93.2,
        }
    }
    
    @staticmethod
    def generate_institutions() -> List[Dict]:
        """生成机构数据"""
        institutions = []
        for inst_def in DataGenerator.INSTITUTIONS:
            institution = {
                "id": str(uuid.uuid4()),
                **inst_def,
                "status": "active",
                "created_at": datetime.utcnow().isoformat(),
                "updated_at": datetime.utcnow().isoformat()
            }
            institutions.append(institution)
        return institutions
    
    @staticmethod
    def generate_monthly_metrics(institution_id: str, inst_code: str, year: int, month: int) -> Dict:
        """生成月度指标数据"""
        base = DataGenerator.BASE_METRICS.get(inst_code, DataGenerator.BASE_METRICS["INST-A"])
        
        # 生成波动因子（模拟月度变化）
        revenue_factor = random.uniform(0.92, 1.08)
        occupancy_factor = random.uniform(0.97, 1.02)
        
        # 计算入住情况
        total_beds = next((i["total_beds"] for i in DataGenerator.INSTITUTIONS if i["code"] == inst_code), 300)
        occupancy_rate = min(100, base["occupancy_base"] * occupancy_factor)
        occupied_beds = int(total_beds * occupancy_rate / 100)
        total_elderly = int(occupied_beds * random.uniform(0.95, 1.0))
        care_level_count = int(total_elderly * base["care_level_ratio_base"] / 100 * random.uniform(0.95, 1.05))
        
        # 计算财务数据
        revenue = round(base["revenue_base"] * revenue_factor, 2)
        operating_cost = round(base["cost_base"] * random.uniform(0.95, 1.05), 2)
        operating_profit = round(revenue - operating_cost, 2)
        profit_margin = round(operating_profit / revenue * 100, 2) if revenue > 0 else 0
        cash_flow = round(base["cash_flow_base"] * random.uniform(0.9, 1.15), 2)
        
        # 人力数据
        total_staff = int(base["staff_base"] * random.uniform(0.95, 1.05))
        care_staff = int(base["care_staff_base"] * random.uniform(0.95, 1.05))
        labor_cost = round(operating_cost * random.uniform(0.45, 0.55), 2)
        
        # 服务数据
        satisfaction_rate = min(100, base["satisfaction_base"] * random.uniform(0.98, 1.01))
        service_completion_rate = random.uniform(94, 99)
        
        # 新增/离院（模拟波动）
        new_beds = random.randint(2, 8)
        left_beds = random.randint(1, 6)
        
        return {
            "id": str(uuid.uuid4()),
            "institution_id": institution_id,
            "year": year,
            "month": month,
            
            # 财务指标
            "revenue": Decimal(str(revenue)),
            "basic_income": Decimal(str(revenue * 0.75)),
            "special_income": Decimal(str(revenue * 0.15)),
            "catering_income": Decimal(str(revenue * 0.08)),
            "value_added_income": Decimal(str(revenue * 0.02)),
            "operating_cost": Decimal(str(operating_cost)),
            "labor_cost": Decimal(str(labor_cost)),
            "material_cost": Decimal(str(operating_cost * 0.25)),
            "operating_profit": Decimal(str(operating_profit)),
            "profit_margin": Decimal(str(profit_margin)),
            "cash_flow": Decimal(str(cash_flow)),
            
            # 运营指标
            "total_beds": total_beds,
            "occupied_beds": occupied_beds,
            "avg_occupied_beds": int((occupied_beds + occupied_beds * random.uniform(0.98, 1.02)) / 2),
            "occupancy_rate": Decimal(str(occupancy_rate)),
            "avg_occupancy_rate": Decimal(str(occupancy_rate * random.uniform(0.98, 1.0))),
            "new_beds": new_beds,
            "left_beds": left_beds,
            "net_beds": new_beds - left_beds,
            "total_elderly": total_elderly,
            "care_level_count": care_level_count,
            "care_level_ratio": Decimal(str(round(care_level_count / total_elderly * 100, 2))),
            "one_to_one_care": int(care_level_count * 0.15),
            "care_ratio_with_outsource": Decimal(str(round(total_elderly / care_staff * random.uniform(2.5, 3.0), 2))),
            "care_ratio_without_outsource": Decimal(str(round(total_elderly / care_staff * random.uniform(3.5, 4.2), 2))),
            
            # 人力指标
            "total_staff": total_staff,
            "care_staff": care_staff,
            "nurse_count": int(total_staff * 0.12),
            "doctor_count": int(total_staff * 0.05),
            "management_count": int(total_staff * 0.08),
            "staff_ratio": Decimal(str(round(total_staff / total_elderly * 100, 2))),
            "management_ratio": Decimal(str(round(int(total_staff * 0.08) / total_staff * 100, 2))),
            "certification_rate": Decimal(str(random.uniform(88, 96))),
            "hr_efficiency_with_outsource": Decimal(str(round(revenue / labor_cost, 2))),
            "hr_efficiency_without_outsource": Decimal(str(round(revenue / labor_cost * 0.85, 2))),
            "labor_cost_ratio": Decimal(str(round(labor_cost / revenue * 100, 2))),
            "profit_per_capita": Decimal(str(round(operating_profit / total_staff, 2))),
            "turnover_rate": Decimal(str(random.uniform(8, 18))),
            "training_rate": Decimal(str(random.uniform(85, 95))),
            
            # 服务指标
            "satisfaction_rate": Decimal(str(round(satisfaction_rate, 2))),
            "family_satisfaction_rate": Decimal(str(round(satisfaction_rate * random.uniform(0.95, 1.02), 2))),
            "service_completion_rate": Decimal(str(round(service_completion_rate, 2))),
            "infection_rate": Decimal(str(round(random.uniform(0.1, 0.5), 4))),
            "fall_rate": Decimal(str(round(random.uniform(0.5, 2.0), 4))),
            
            # 效率指标
            "revenue_per_bed": Decimal(str(round(revenue / occupied_beds, 2))),
            "cost_per_bed": Decimal(str(round(operating_cost / occupied_beds, 2))),
            "profit_per_bed": Decimal(str(round(operating_profit / occupied_beds, 2))),
            "space_efficiency": Decimal(str(round(operating_profit * 10000 / (total_beds * 30), 2))),
            "revenue_per_household": Decimal(str(round(revenue / occupied_beds * random.uniform(0.95, 1.05), 2))),
            "profit_per_household": Decimal(str(round(operating_profit / occupied_beds * random.uniform(0.95, 1.05), 2))),
            "care_revenue_per_person": Decimal(str(round(revenue * 0.3 / care_level_count, 2))),
            
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }
    
    @staticmethod
    def generate_all_sample_data() -> Dict:
        """生成所有示范数据"""
        # 生成机构
        institutions = DataGenerator.generate_institutions()
        
        # 生成12个月的月度数据
        monthly_metrics = []
        
        # 时间范围：2023年1月-12月（脱敏后的时间）
        for institution in institutions:
            for month in range(1, 13):
                metric = DataGenerator.generate_monthly_metrics(
                    institution_id=institution["id"],
                    inst_code=institution["code"],
                    year=2023,
                    month=month
                )
                monthly_metrics.append(metric)
        
        return {
            "institutions": institutions,
            "monthly_metrics": monthly_metrics
        }


def init_sample_data(db_session):
    """初始化示范数据到数据库"""
    from app.models.institution import Institution
    from app.models.metrics import MonthlyMetrics
    
    data = DataGenerator.generate_all_sample_data()
    
    # 插入机构数据
    for inst_data in data["institutions"]:
        # 移除SQLAlchemy不认识的字段
        inst_data.pop("created_at", None)
        inst_data.pop("updated_at", None)
        
        existing = db_session.query(Institution).filter(
            Institution.code == inst_data["code"]
        ).first()
        
        if not existing:
            institution = Institution(**inst_data)
            db_session.add(institution)
    
    db_session.commit()
    
    # 获取机构ID映射
    institution_map = {}
    for inst in db_session.query(Institution).all():
        institution_map[inst.code] = inst.id
    
    # 插入月度指标数据
    for metric_data in data["monthly_metrics"]:
        # 更新institution_id为实际数据库ID
        original_code = next(
            (code for code, id in institution_map.items() if id == metric_data["institution_id"]),
            None
        )
        if original_code and metric_data["institution_id"] in institution_map.values():
            pass  # ID已经是正确的
        
        # 检查是否已存在
        existing = db_session.query(MonthlyMetrics).filter(
            MonthlyMetrics.institution_id == metric_data["institution_id"],
            MonthlyMetrics.year == metric_data["year"],
            MonthlyMetrics.month == metric_data["month"]
        ).first()
        
        if not existing:
            metric_data.pop("created_at", None)
            metric_data.pop("updated_at", None)
            metric = MonthlyMetrics(**metric_data)
            db_session.add(metric)
    
    db_session.commit()
    
    return {
        "institutions_count": len(data["institutions"]),
        "metrics_count": len(data["monthly_metrics"])
    }


if __name__ == "__main__":
    # 测试数据生成
    data = DataGenerator.generate_all_sample_data()
    print(f"生成了 {len(data['institutions'])} 个机构")
    print(f"生成了 {len(data['monthly_metrics'])} 条月度指标数据")
    
    # 打印示例
    print("\n机构示例:")
    print(data["institutions"][0])
    print("\n月度指标示例:")
    print(data["monthly_metrics"][0])
