@echo off
setlocal
cd /d "%~dp0"

where docker >nul 2>nul
if errorlevel 1 (
  echo 错误：未检测到 Docker，请先安装 Docker Desktop。
  exit /b 1
)

docker compose version >nul 2>nul
if errorlevel 1 (
  echo 错误：当前 Docker 不支持 docker compose，请升级到 Docker Compose v2。
  exit /b 1
)

if "%FRONTEND_PORT%"=="" set FRONTEND_PORT=80
if "%BACKEND_PORT%"=="" set BACKEND_PORT=8000

echo ==^> 构建并启动 NHOM...
docker compose up -d --build
if errorlevel 1 exit /b 1

echo.
echo [OK] 部署完成
echo    前端界面: http://localhost:%FRONTEND_PORT%
echo    API 文档 : http://localhost:%BACKEND_PORT%/docs
echo    健康检查 : http://localhost:%BACKEND_PORT%/health
echo    默认账号 : admin/admin123^、user/user123（生产环境请立即修改）
echo.
echo 常用命令:
echo    查看日志: docker compose logs -f
echo    停止服务: docker compose down
echo    更新部署: git pull ^&^& deploy.bat
endlocal
