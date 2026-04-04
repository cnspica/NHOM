# 项目名称更新汇总

## 更新信息

- **原名称**: 养老机构经营北极星指标系统 / elderly-care-metrics
- **新名称**: 养老机构运营北极星指标系统 Lite版 (NHOM)
- **英文名称**: Nursing Home Operation North Star Metrics System
- **GitHub仓库**: https://github.com/cnspica/NHOM

## 更新的文件列表

### 核心文件
| 文件 | 更新内容 |
|------|----------|
| README.md | 标题、副标题、GitHub链接、项目结构目录名 |
| UPDATE_LOG.md | 标题 |
| SECURITY.md | （邮箱已更新，无需修改名称） |

### 后端文件
| 文件 | 更新内容 |
|------|----------|
| backend/app/config.py | APP_NAME |
| backend/app/main.py | API描述 |
| backend/init_db.py | 初始化脚本标题 |

### 前端文件
| 文件 | 更新内容 |
|------|----------|
| frontend/package.json | name字段: nhom-frontend |
| frontend/index.html | title和meta description |
| frontend/src/pages/Login.tsx | 页面标题 |
| frontend/src/App.tsx | 侧边栏标题 |

### 启动脚本
| 文件 | 更新内容 |
|------|----------|
| start_backend.py | 启动标题 |
| start_frontend.py | 启动标题 |
| start_server.py | 启动标题 |
| test_backend.py | 测试标题 |

### 文档文件
| 文件 | 更新内容 |
|------|----------|
| docs/DEPLOYMENT.md | 标题、所有部署路径、服务名称、GitHub链接 |
| docs/USER_GUIDE.md | 标题、欢迎语、GitHub Issue链接 |
| docs/API.md | 标题 |
| docs/architecture.md | 标题、项目结构目录名 |

## 主要变更详情

### GitHub仓库链接
- 旧: `https://github.com/cnspica/elderly-care-metrics`
- 新: `https://github.com/cnspica/NHOM`

### 部署路径变更
- 旧: `/var/www/elderly-care-metrics`
- 新: `/var/www/NHOM`

### 服务名称变更
- 旧: `elderly-care-backend`
- 新: `nhom-backend`

### Docker容器名称
- 旧: `elderly-care-backend`, `elderly-care-frontend`
- 新: `nhom-backend`, `nhom-frontend`

### Nginx配置
- 旧: `/etc/nginx/sites-available/elderly-care-metrics`
- 新: `/etc/nginx/sites-available/nhom`

### 备份目录
- 旧: `/var/backups/elderly-care-metrics`
- 新: `/var/backups/nhom`

## 待办事项

发布到GitHub前需要完成：

1. ✅ 项目名称更新完成
2. ✅ GitHub仓库链接更新完成 (cnspica/NHOM)
3. ✅ 联系邮箱更新完成 (3725373@qq.com)
4. ⏳ **创建GitHub仓库**: 访问 https://github.com/new 创建 `NHOM` 仓库
5. ⏳ **修改SECRET_KEY**: 建议修改 `backend/app/config.py` 中的默认密钥

## 上传到GitHub命令

```bash
cd C:\Users\TR\WorkBuddy\20260403140712

git init
git add .
git commit -m "Initial commit: 养老机构运营北极星指标系统 Lite版 (NHOM)"
git remote add origin https://github.com/cnspica/NHOM.git
git branch -M main
git push -u origin main
```
