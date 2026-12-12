# NHOM 一键部署指南

本指南适用于已经安装 Docker 的环境。仓库内已提供完整部署文件，无需手写 Dockerfile 或 Compose 配置。

## 1. 前置条件

- Docker Engine 24+ 或 Docker Desktop 4.x+
- Docker Compose v2（`docker compose version` 可用）
- 服务器需开放宿主机端口（默认 `80` 前端、`8000` 后端 API）

## 2. 一键启动

### Linux / macOS

```bash
git clone https://github.com/cnspica/NHOM.git
cd NHOM
cp .env.example .env   # 按需修改端口与 SECRET_KEY
bash deploy.sh
```

### Windows

```bat
git clone https://github.com/cnspica/NHOM.git
cd NHOM
copy .env.example .env
deploy.bat
```

启动完成后访问：

| 入口 | 地址 |
|------|------|
| 前端界面 | http://localhost |
| API 文档 | http://localhost:8000/docs |
| 健康检查 | http://localhost:8000/health |

默认账号：`admin / admin123`、`user / user123`。**生产环境请立即修改密码和 `SECRET_KEY`。**

## 3. 部署文件说明

| 文件 | 作用 |
|------|------|
| `backend/Dockerfile` | 构建 FastAPI 后端镜像 |
| `frontend/Dockerfile` | 构建 Vite 产物并由 Nginx 托管 |
| `frontend/nginx.conf` | SPA 路由回退 + `/api` 反向代理 |
| `docker-compose.yml` | 编排前后端、数据卷、健康检查 |
| `deploy.sh` / `deploy.bat` | 一键构建、启动并输出访问地址 |
| `Makefile` | 常用命令快捷入口 |
| `.env.example` | 端口与密钥配置模板 |

## 4. 数据与持久化

SQLite 数据库位于命名卷 `nhom-data` 中的 `/app/data/elderly_care.db`。

- 首次启动自动执行 `backend/init_db.py`，创建表、示范数据与默认用户。
- 后续重启不会重复初始化；`init_db.py` 的示范数据生成逻辑在重复执行时可能产生冗余，因此容器启动命令中做了数据库文件存在性判断。
- 备份示例：

```bash
docker run --rm -v nhom-data:/data -v "$PWD":/backup alpine \
  cp /data/elderly_care.db /backup/elderly_care.db
```

## 5. 常用操作

```bash
make logs      # 查看日志
make status    # 查看容器状态
make restart   # 重启服务
make down      # 停止并移除容器（数据卷保留）
git pull && bash deploy.sh   # 更新后重新部署
```

## 6. 自定义端口

编辑 `.env`：

```env
FRONTEND_PORT=8080
BACKEND_PORT=8001
```

然后重新执行 `bash deploy.sh`。容器内端口固定为前端 `80`、后端 `8000`，宿主机端口可映射为任意可用端口。

## 7. 生产建议

1. 在 `.env` 中设置强随机 `SECRET_KEY`。
2. 使用 Nginx 或云负载均衡配置 HTTPS。
3. 限制 8000 端口仅内网访问，前端域名走 80/443。
4. 定期备份 `nhom-data` 数据卷。
5. 修改默认账号密码。
