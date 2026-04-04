#!/usr/bin/env python3
"""
启动前端服务脚本
"""
import subprocess
import sys
import os

def main():
    frontend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frontend')
    
    print("=" * 60)
    print("启动养老机构运营北极星指标系统 Lite版 (NHOM) - 前端服务")
    print("=" * 60)
    
    # 检查node_modules
    node_modules = os.path.join(frontend_dir, 'node_modules')
    if not os.path.exists(node_modules):
        print("\n[1/2] 安装依赖...")
        subprocess.run(['npm', 'install'], cwd=frontend_dir, shell=True)
        print("✓ 依赖安装完成")
    else:
        print("\n[1/2] 依赖已安装")
    
    # 启动开发服务器
    print("\n[2/2] 启动开发服务器...")
    print("\n" + "=" * 60)
    print("前端地址: http://localhost:3000")
    print("=" * 60 + "\n")
    
    subprocess.run(['npm', 'run', 'dev'], cwd=frontend_dir, shell=True)

if __name__ == '__main__':
    main()
