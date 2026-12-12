# 部署指南

本文档介绍养老机构运营北极星指标系统 Lite版 (NHOM) 的部署方法。

## 环境要求

### 开发环境

- Python 3.10+
- Node.js 18+
- npm 9+ 或 yarn 1.22+

### 生产环境

- Docker Engine 24+ 或 Docker Desktop 4.x+
- Docker Compose v2（`docker compose version` 可用）
- Linux服务器（推荐Ubuntu 22.04 LTS，手动部署时使用）
- Python 3.10+、Node.js 18+、Nginx（仅手动部署需要）
- PostgreSQL 14+（可选，默认使用SQLite）

## 部署方式

### 方式一：开发环境部署

#### 1. 克隆代码

```bash
git clone https://github.com/cnspica/NHOM.git
cd NHOM
```

#### 2. 后端部署

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 初始化数据库
python init_db.py

# 启动服务
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 3. 前端部署

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

#### 4. 访问

- 前端: http://localhost:3000
- 后端API: http://localhost:8000
- API文档: http://localhost:8000/docs

### 方式二：一键部署（Docker Compose，推荐）

仓库已内置全部部署文件，无需手工创建 Dockerfile 或 Compose 配置。

#### 1. 安装 Docker

```bash
# Ubuntu
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
sudo apt-get install docker-compose-plugin
```

#### 2. 一键启动

```bash
git clone https://github.com/cnspica/NHOM.git
cd NHOM
cp .env.example .env
bash deploy.sh
```

Windows 环境执行 `deploy.bat`。脚本会自动构建镜像、等待后端健康检查通过，并输出访问地址。

#### 3. 访问与登录

| 入口 | 地址 |
|------|------|
| 前端界面 | http://localhost |
| API 文档 | http://localhost:8000/docs |
| 健康检查 | http://localhost:8000/health |

默认账号：`admin / admin123`、`user / user123`。生产环境请务必修改密码和 `.env` 中的 `SECRET_KEY`。

#### 4. 内置部署文件

| 文件 | 说明 |
|------|------|
| `backend/Dockerfile` | FastAPI 后端生产镜像 |
| `frontend/Dockerfile` | Vite 构建 + Nginx 托管镜像 |
| `frontend/nginx.conf` | SPA 路由回退 + `/api` 反向代理 |
| `docker-compose.yml` | 前后端编排、健康检查、数据卷 |
| `deploy.sh` / `deploy.bat` | 一键构建启动脚本 |
| `Makefile` | `make deploy/logs/status/down` 快捷命令 |
| `.env.example` | 端口与密钥配置模板 |

更详细说明见 [一键部署指南](ONE_CLICK_DEPLOY.md)。

#### 5. 常用运维

```bash
docker compose logs -f        # 查看日志
docker compose ps             # 查看状态
docker compose restart        # 重启
docker compose down           # 停止容器（数据卷保留）
git pull && bash deploy.sh       # 更新后重新部署
```

> 数据库保存在命名卷 `nhom-data` 中，路径为 `/app/data/elderly_care.db`。首次启动自动初始化；后续重启不会重复生成示范数据。

### 方式三：生产环境部署（手动）

#### 1. 服务器准备

```bash
# 更新系统
sudo apt-get update
sudo apt-get upgrade -y

# 安装必要软件
sudo apt-get install -y python3-pip python3-venv nginx git

# 安装Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
```

#### 2. 部署后端

```bash
# 创建应用目录
sudo mkdir -p /var/www/NHOM
sudo chown $USER:$USER /var/www/NHOM

# 克隆代码
git clone https://github.com/cnspica/NHOM.git /var/www/NHOM

# 部署后端
cd /var/www/NHOM/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 初始化数据库
python init_db.py

# 创建systemd服务
sudo tee /etc/systemd/system/nhom-backend.service > /dev/null <<EOF
[Unit]
Description=NHOM Backend
After=network.target

[Service]
Type=simple
User=$USER
WorkingDirectory=/var/www/NHOM/backend
Environment="PATH=/var/www/NHOM/backend/venv/bin"
Environment="DATABASE_URL=sqlite:///./data/elderly_care.db"
ExecStart=/var/www/NHOM/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
EOF

# 启动服务
sudo systemctl daemon-reload
sudo systemctl enable nhom-backend
sudo systemctl start nhom-backend
```

#### 3. 部署前端

```bash
cd /var/www/NHOM/frontend

# 安装依赖
npm ci

# 构建
npm run build

# 复制到nginx目录
sudo cp -r dist/* /var/www/html/
```

#### 4. 配置Nginx

```bash
sudo tee /etc/nginx/sites-available/nhom > /dev/null <<'EOF'
server {
    listen 80;
    server_name your-domain.com;

    root /var/www/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }
}
EOF

# 启用站点
sudo ln -s /etc/nginx/sites-available/nhom /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl restart nginx
```

#### 5. 配置HTTPS（可选）

```bash
# 安装Certbot
sudo apt-get install -y certbot python3-certbot-nginx

# 获取证书
sudo certbot --nginx -d your-domain.com

# 自动续期
sudo systemctl enable certbot.timer
```

## 数据库迁移

### 从SQLite迁移到PostgreSQL

#### 1. 安装PostgreSQL

```bash
sudo apt-get install -y postgresql postgresql-contrib

# 创建数据库和用户
sudo -u postgres psql -c "CREATE DATABASE elderly_care;"
sudo -u postgres psql -c "CREATE USER elderly_user WITH PASSWORD 'your-password';"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE elderly_care TO elderly_user;"
```

#### 2. 更新配置

```bash
# 后端环境变量
export DATABASE_URL="postgresql://elderly_user:your-password@localhost:5432/elderly_care"
```

#### 3. 迁移数据

```bash
cd backend

# 安装psycopg2
pip install psycopg2-binary

# 创建表
python -c "from app.models.base import Base, engine; Base.metadata.create_all(bind=engine)"

# 迁移数据（使用pgloader或手动脚本）
```

## 备份和恢复

### 自动备份脚本

```bash
#!/bin/bash
# backup.sh

BACKUP_DIR="/var/backups/nhom"
DATE=$(date +%Y%m%d_%H%M%S)

# 创建备份目录
mkdir -p $BACKUP_DIR

# 备份数据库
cp /var/www/NHOM/backend/data/elderly_care.db $BACKUP_DIR/db_$DATE.db

# 压缩备份
cd $BACKUP_DIR
tar -czf backup_$DATE.tar.gz db_$DATE.db

# 删除旧备份（保留30天）
find $BACKUP_DIR -name "backup_*.tar.gz" -mtime +30 -delete

echo "Backup completed: backup_$DATE.tar.gz"
```

### Docker 部署备份

```bash
# 将 nhom-data 卷中的数据库导出到当前目录
docker run --rm -v nhom-data:/data -v "$PWD":/backup alpine \
  cp /data/elderly_care.db /backup/elderly_care.db
```

### 恢复数据

```bash
# 停止服务
sudo systemctl stop elderly-care-backend

# 恢复数据库
cp /var/backups/nhom/db_20260403_120000.db /var/www/NHOM/backend/data/elderly_care.db

# 启动服务
sudo systemctl start nhom-backend
```

## 监控和日志

### 查看日志

```bash
# 后端日志
sudo journalctl -u elderly-care-backend -f

# Nginx日志
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### 性能监控

```bash
# 安装监控工具
sudo apt-get install -y htop iotop

# 查看资源使用
htop
```

## 故障排除

### 常见问题

#### 1. 后端无法启动

```bash
# 检查日志
sudo journalctl -u nhom-backend -n 50

# 检查端口占用
sudo lsof -i :8000

# 检查权限
ls -la /var/www/NHOM/backend/data/
```

#### 2. 前端无法访问

```bash
# 检查Nginx配置
sudo nginx -t

# 检查文件权限
ls -la /var/www/html/

# 重启Nginx
sudo systemctl restart nginx
```

#### 3. 数据库连接失败

```bash
# 检查数据库文件
ls -la /var/www/NHOM/backend/data/

# 检查权限
sudo chown -R $USER:$USER /var/www/NHOM/backend/data/
```

## 更新部署

### Docker Compose 部署

```bash
cd /path/to/NHOM
git pull origin main
bash deploy.sh
```

### 手动部署

```bash
cd /var/www/NHOM

# 拉取最新代码
git pull origin main

# 更新后端
cd backend
source venv/bin/activate
pip install -r requirements.txt

# 更新前端
cd ../frontend
npm ci
npm run build
sudo cp -r dist/* /var/www/html/

# 重启服务
sudo systemctl restart nhom-backend
sudo systemctl restart nginx
```

## 安全建议

1. **修改默认密码**：生产环境务必修改所有默认密码
2. **防火墙配置**：只开放必要的端口（80, 443）
3. **定期更新**：及时更新系统和依赖包
4. **数据备份**：定期备份数据并测试恢复
5. **访问控制**：配置Nginx访问控制和速率限制
6. **HTTPS**：生产环境必须使用HTTPS

## 联系支持

如有部署问题，请通过以下方式获取帮助：

- 提交GitHub Issue
- 发送邮件至：3725373@qq.com
- 查看文档：docs/
