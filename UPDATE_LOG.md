# 养老机构运营北极星指标系统 Lite版 (NHOM) - 更新日志

## 2026-04-03 更新

### 新增功能：机构管理增删改

#### 1. 新增机构表单组件
- **文件**: `frontend/src/components/InstitutionForm.tsx`
- **功能**:
  - 支持新增和编辑机构
  - 表单字段：机构编码、名称、类型、状态、区域、地址、床位数、房间数、建筑面积、联系人、联系电话、机构简介
  - 表单验证和错误提示
  - 响应式布局（两列/三列布局）

#### 2. 更新机构管理页面
- **文件**: `frontend/src/pages/Institutions.tsx`
- **新增功能**:
  - 新增机构按钮（带渐变样式）
  - 刷新按钮
  - 表格操作列：编辑、删除
  - 删除确认弹窗（Popconfirm）
  - 分页功能（每页10条）
  - 类型和状态标签美化

#### 3. 类型定义更新
- **文件**: `frontend/src/types/index.ts`
- **更新内容**:
  - 扩展 `Institution` 类型，支持更多字段
  - 更新 `type` 字段枚举值：nursing_home, apartment, community, day_care
  - 新增可选字段：address, contact_person, contact_phone, description

#### 4. 后端API（已存在）
- **文件**: `backend/app/routers/institution.py`
- **已有接口**:
  - `GET /api/v1/institutions` - 获取机构列表
  - `GET /api/v1/institutions/{id}` - 获取机构详情
  - `POST /api/v1/institutions` - 创建机构
  - `PUT /api/v1/institutions/{id}` - 更新机构
  - `DELETE /api/v1/institutions/{id}` - 删除机构

### 功能演示

1. **查看机构列表**
   - 访问 http://localhost:3000/institutions
   - 显示所有机构的详细信息
   - 支持分页浏览

2. **新增机构**
   - 点击"新增机构"按钮
   - 填写机构信息表单
   - 点击"创建"保存

3. **编辑机构**
   - 点击表格行末的编辑图标
   - 修改机构信息
   - 点击"保存"更新

4. **删除机构**
   - 点击表格行末的删除图标
   - 确认删除弹窗
   - 确认后删除机构

### 默认账号
- 管理员：`admin` / `admin123`
- 普通用户：`user` / `user123`

### 服务状态
- 后端服务：运行中（端口 8888）
- 前端服务：运行中（端口 3000）
- 访问地址：http://localhost:3000
