#!/usr/bin/env python3
"""
测试后端API
"""
import requests
import sys

BASE_URL = "http://localhost:8888"

def test_health():
    """测试健康检查"""
    try:
        resp = requests.get(f"{BASE_URL}/health", timeout=5)
        print(f"健康检查: {resp.status_code}")
        print(f"响应: {resp.json()}")
        return resp.status_code == 200
    except Exception as e:
        print(f"健康检查失败: {e}")
        return False

def test_institutions():
    """测试机构列表"""
    try:
        resp = requests.get(f"{BASE_URL}/api/v1/institutions", timeout=5)
        print(f"\n机构列表: {resp.status_code}")
        data = resp.json()
        print(f"机构数量: {data.get('total', 0)}")
        for item in data.get('items', [])[:3]:
            print(f"  - {item['code']}: {item['name']} ({item['type']})")
        return resp.status_code == 200
    except Exception as e:
        print(f"机构列表测试失败: {e}")
        return False

def test_dashboard():
    """测试看板数据"""
    try:
        params = {
            "institution_id": "INST-A",
            "year": 2023,
            "month": 8
        }
        resp = requests.get(f"{BASE_URL}/api/v1/dashboard/summary", params=params, timeout=5)
        print(f"\n看板数据: {resp.status_code}")
        data = resp.json()
        print(f"机构: {data.get('institution', {}).get('name', 'N/A')}")
        print(f"期间: {data.get('year')}年{data.get('month')}月")
        print(f"北极星指标数: {len(data.get('north_star_metrics', []))}")
        return resp.status_code == 200
    except Exception as e:
        print(f"看板测试失败: {e}")
        return False

def main():
    print("=" * 50)
    print("养老机构运营北极星指标系统 Lite版 (NHOM) - API测试")
    print("=" * 50)
    
    results = []
    
    print("\n[1/3] 测试健康检查...")
    results.append(("健康检查", test_health()))
    
    print("\n[2/3] 测试机构列表...")
    results.append(("机构列表", test_institutions()))
    
    print("\n[3/3] 测试看板数据...")
    results.append(("看板数据", test_dashboard()))
    
    print("\n" + "=" * 50)
    print("测试结果汇总")
    print("=" * 50)
    for name, passed in results:
        status = "通过" if passed else "失败"
        print(f"  {name}: {status}")
    
    all_passed = all(r[1] for r in results)
    print("\n" + ("全部测试通过!" if all_passed else "部分测试失败!"))
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
