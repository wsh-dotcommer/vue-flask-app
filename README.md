# Vue + Flask 全栈项目

一个简单的前后端分离全栈应用，使用 Vue 3 构建前端界面，Flask 提供 RESTful API，MySQL 存储数据。

## 功能特性

- **用户认证**：用户注册、登录、退出
- **笔记管理**：创建、查看、编辑、删除笔记
- **待办事项**：添加、完成、删除待办任务
- **权限控制**：基于 Session 的登录验证

## 技术栈

| 层   | 技术                                        |
| --- | ----------------------------------------- |
| 前端  | Vue 3 + Vue Router + Element Plus + Axios |
| 后端  | Flask + Flask-SQLAlchemy + Flask-CORS     |
| 数据库 | MySQL + PyMySQL                           |

## 项目结构

```
├── backend/                  # Flask 后端
│   ├── app/
│   │   ├── __init__.py       # Flask 应用初始化
│   │   ├── models.py         # 数据库模型
│   │   ├── routes.py         # API 路由
│   │   └── utils.py          # 工具函数（登录验证）
│   ├── config/
│   │   └── config.py         # 数据库配置
│   ├── run.py                # 启动入口
│   └── requirements.txt      # Python 依赖
├── vue-frontend/             # Vue 前端
│   ├── src/
│   │   ├── api/              # Axios 封装与 API 调用
│   │   ├── router/           # Vue Router 路由配置
│   │   └── views/            # 页面组件
│   └── ...
└── sql/
    └── init.sql              # 数据库初始化脚本
```

## 快速开始

### 环境要求

- Node.js >= 16
- Python >= 3.8
- MySQL >= 5.7

### 1. 初始化数据库

```bash
mysql -u root -p < sql/init.sql
```

如需修改数据库配置，编辑 `backend/config/config.py`。

### 2. 启动后端

```bash
cd backend
pip install -r requirements.txt
python run.py
```

后端服务运行在 <http://localhost:5000>

### 3. 启动前端

```bash
cd vue-frontend
npm install
npm run dev
```

前端服务运行在 <http://localhost:5173>

### 4. 访问应用

打开浏览器访问 http://localhost:5173，注册账号后即可使用所有功能。

## 运行截图

### 登录页面

![Login Page](./RunImage/login.png)

### 注册页面

![Register Page](./RunImage/register.png)

### 首页

![Home Page](./RunImage/home.png)

### 笔记管理

![Notes Management](./RunImage/notes.png)

### 待办事项

![Todo Management](./RunImage/todos.png)

## API 接口

| 方法     | 路径             | 说明     | 是否需要登录 |
| ------ | -------------- | ------ | :----: |
| POST   | /api/register  | 用户注册   |    否   |
| POST   | /api/login     | 用户登录   |    否   |
| POST   | /api/logout    | 退出登录   |    否   |
| GET    | /api/user/info | 获取用户信息 |    是   |
| GET    | /api/notes     | 获取笔记列表 |    是   |
| POST   | /api/notes     | 创建笔记   |    是   |
| PUT    | /api/notes/:id | 更新笔记   |    是   |
| DELETE | /api/notes/:id | 删除笔记   |    是   |
| GET    | /api/todos     | 获取待办列表 |    是   |
| POST   | /api/todos     | 创建待办   |    是   |
| PUT    | /api/todos/:id | 更新待办   |    是   |
| DELETE | /api/todos/:id | 删除待办   |    是   |

## License

MIT
