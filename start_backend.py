#!/usr/bin/env python3
"""
启动后端服务脚本
"""
import subprocess
import sys
import os

def main():
    backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend')
    
    print("=" * 60)
    print("启动养老机构运营北极星指标系统 Lite版 (NHOM) - 后端服务")
    print("=" * 60)
    
    # 检查虚拟环境
    venv_path = os.path.join(backend_dir, 'venv')
    if os.path.exists(venv_path):
        python_exe = os.path.join(venv_path, 'Scripts', 'python.exe')
    else:
        python_exe = sys.executable
    
    # 安装依赖
    print("\n[1/2] 检查依赖...")
    req_file = os.path.join(backend_dir, 'requirements.txt')
    if os.path.exists(req_file):
        subprocess.run([python_exe, '-m', 'pip', 'install', '-q', '-r', req_file], cwd=backend_dir)
        print("OK 依赖检查完成")
    
    # 初始化数据库
    print("\n[2/2] 初始化数据库...")
    init_script = os.path.join(backend_dir, 'init_db.py')
    if os.path.exists(init_script):
        subprocess.run([python_exe, init_script], cwd=backend_dir)
    
    # 启动服务
    print("\n" + "=" * 60)
    print("启动 FastAPI 服务...")
    print("API文档: http://localhost:8888/docs")
    print("=" * 60 + "\n")
    
    subprocess.run([
        python_exe, '-m', 'uvicorn', 
        'app.main:app', 
        '--reload', 
        '--host', '0.0.0.0', 
        '--port', '8888'
    ], cwd=backend_dir)

if __name__ == '__main__':
    main()
