# 数据库配置说明

## MySQL配置要求
1. 确保已安装MySQL 5.7+ 或 MySQL 8.0
2. 确保MySQL服务正在运行

## 配置步骤
1. 登录MySQL：
   ```
   mysql -u root -p
   ```

2. 执行SQL脚本初始化数据库：
   ```
   source d:\ShuaiHao\vue-flask-project\sql\init.sql
   ```

## 修改数据库配置（如需要）
如果MySQL用户名/密码/端口不同，请修改：
`backend/config/config.py` 中的以下配置：

- MYSQL_HOST: 数据库主机地址（默认localhost）
- MYSQL_PORT: 数据库端口（默认3306）
- MYSQL_USER: 数据库用户名（默认root）
- MYSQL_PASSWORD: 数据库密码（默认root）
- MYSQL_DB: 数据库名称（默认vue_flask_db）

## 安装Python依赖
进入backend目录执行：
```
pip install flask flask-sqlalchemy flask-cors pymysql
```

## 启动后端服务
```
cd backend
python run.py
```
服务将在 http://localhost:5000 启动
