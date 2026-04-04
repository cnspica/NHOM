#!/usr/bin/env python3
"""
启动后端服务（简化版）
"""
import subprocess
import sys
import os
import time

def main():
    backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend')
    
    print("=" * 60)
    print("启动养老机构运营北极星指标系统 Lite版 (NHOM) - 后端服务")
    print("=" * 60)
    
    # 检查依赖
    print("\n[1/2] 检查依赖...")
    req_file = os.path.join(backend_dir, 'requirements.txt')
    if os.path.exists(req_file):
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-r', req_file], cwd=backend_dir)
        print("OK 依赖检查完成")
    
    # 初始化数据库
    print("\n[2/2] 初始化数据库...")
    init_script = os.path.join(backend_dir, 'init_db.py')
    if os.path.exists(init_script):
        subprocess.run([sys.executable, init_script], cwd=backend_dir)
    
    # 启动服务（后台）
    print("\n" + "=" * 60)
    print("启动 FastAPI 服务...")
    print("API文档: http://localhost:8888/docs")
    print("按 Ctrl+C 停止服务")
    print("=" * 60 + "\n")
    
    try:
        process = subprocess.Popen([
            sys.executable, '-m', 'uvicorn', 
            'app.main:app', 
            '--host', '0.0.0.0', 
            '--port', '8888'
        ], cwd=backend_dir)
        
        # 等待服务启动
        time.sleep(3)
        print(f"服务进程PID: {process.pid}")
        print("服务已启动，正在运行...\n")
        
        # 保持运行
        process.wait()
    except KeyboardInterrupt:
        print("\n正在停止服务...")
        process.terminate()
        print("服务已停止")

if __name__ == '__main__':
    main()
