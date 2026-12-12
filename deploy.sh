#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT_DIR"

if ! command -v docker >/dev/null 2>&1; then
  echo "错误：未检测到 Docker，请先安装 Docker Desktop 或 Docker Engine。" >&2
  exit 1
fi

if ! docker compose version >/dev/null 2>&1; then
  echo "错误：当前 Docker 不支持 'docker compose'，请安装 Docker Compose v2。" >&2
  exit 1
fi

FRONTEND_PORT="${FRONTEND_PORT:-80}"
BACKEND_PORT="${BACKEND_PORT:-8000}"

echo "==> 构建并启动 NHOM（养老机构运营北极星指标系统）..."
docker compose up -d --build

if command -v curl >/dev/null 2>&1; then
  echo "==> 等待后端健康检查..."
  for _ in $(seq 1 30); do
    if curl -fsS "http://localhost:${BACKEND_PORT}/health" >/dev/null 2>&1; then
      echo "==> 后端服务已就绪"
      break
    fi
    sleep 2
  done
fi

echo ""
echo "✅ 部署完成"
echo "   前端界面: http://localhost:${FRONTEND_PORT}"
echo "   API 文档 : http://localhost:${BACKEND_PORT}/docs"
echo "   健康检查 : http://localhost:${BACKEND_PORT}/health"
echo "   默认账号 : admin/admin123、user/user123（生产环境请立即修改）"
echo ""
echo "常用命令:"
echo "   查看日志: docker compose logs -f"
echo "   停止服务: docker compose down"
echo "   更新部署: git pull && bash deploy.sh"
