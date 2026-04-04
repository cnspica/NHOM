# GitHub 推送指南

## 仓库信息

- **仓库地址**: https://github.com/cnspica/NHOM
- **项目名称**: 养老机构运营北极星指标系统 Lite版 (NHOM)
- **联系邮箱**: 3725373@qq.com

## 推送步骤

### 1. 初始化Git仓库

```bash
cd C:\Users\TR\WorkBuddy\20260403140712

git init
```

### 2. 添加所有文件

```bash
git add .
```

### 3. 创建初始提交

```bash
git commit -m "Initial commit: 养老机构运营北极星指标系统 Lite版 (NHOM)

- 完整的养老机构运营指标管理系统
- 包含后端FastAPI和前端React
- 支持机构管理、指标录入、数据看板
- 基于真实养老机构数据开发"
```

### 4. 关联远程仓库

```bash
git remote add origin https://github.com/cnspica/NHOM.git
```

### 5. 推送到GitHub

```bash
git branch -M main
git push -u origin main
```

## 验证推送

推送完成后，访问以下链接验证：

- **仓库主页**: https://github.com/cnspica/NHOM
- **README预览**: https://github.com/cnspica/NHOM#readme

## 可选：添加标签

```bash
# 创建版本标签
git tag -a v1.0.0 -m "首次发布 v1.0.0"

# 推送标签到GitHub
git push origin v1.0.0
```

## 生产环境部署提醒

在部署到生产环境前，请务必：

1. **修改SECRET_KEY**
   ```python
   # backend/app/config.py
   SECRET_KEY = "your-production-secret-key-here"
   ```

2. **关闭DEBUG模式**
   ```python
   # backend/app/config.py
   DEBUG = False
   ```

3. **使用环境变量**
   ```bash
   # 创建 .env 文件
   SECRET_KEY=your-production-secret-key
   DATABASE_URL=postgresql://user:pass@localhost/nhom
   DEBUG=False
   ```

## 完成！

项目已成功准备就绪，可以推送到GitHub了！🎉
