# Music Website

基于 Django 的音乐网站，支持音乐上传、分类管理、在线播放、互动评论。

## 技术栈

- Django 4.2 + MySQL + Redis
- Python 3.12

## 功能模块

- 用户注册/登录/退出
- 音乐上传与管理
- 分类与标签管理
- 点赞/点踩
- 评论互动
- 个人资料修改（头像）
- 后台管理面板（用户、音乐、分类、标签、评论 CRUD）

## 数据模型

| 模型 | 说明 |
|------|------|
| User | 自定义用户（头像、邮箱、电话） |
| Music | 音乐（歌曲名、音频文件、封面图、点赞/踩/评论计数） |
| Category | 音乐分类 |
| Tag | 音乐标签（多对多） |
| LikeOrDislike | 点赞/点踩记录 |
| Comment | 评论 |

## 环境要求

- Python 3.10+
- MySQL 8.0+
- Redis 6.0+

## 快速开始

```bash
# 1. 创建数据库
mysql -u root -p -e "CREATE DATABASE practise2 DEFAULT CHARACTER SET utf8mb4;"

# 2. 安装依赖
pip install django mysqlclient django-redis Pillow

# 3. 数据库迁移
python manage.py migrate

# 4. 创建管理员
python manage.py createsuperuser

# 5. 启动服务
python manage.py runserver
```

## 配置说明

数据库和 Redis 连接在 `practise2/settings.py` 中配置：

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'practise2',
        'USER': 'root',
        'PASSWORD': '150030',
        'HOST': 'localhost',
        'PORT': 3306,
    }
}

CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

部署时请根据实际环境修改。

## 项目结构

```
practise2/
├── app01/              # 主应用（用户、音乐、分类、标签、评论）
│   ├── models.py       # 数据模型
│   ├── views.py        # 视图逻辑
│   ├── urls.py         # 路由配置
│   ├── forms/          # 表单验证
│   └── migrations/     # 数据库迁移
├── app02/              # 辅助应用（首页展示）
├── practise2/          # 项目配置
│   ├── settings.py
│   └── urls.py
├── templates/          # HTML 模板
├── static/             # 静态资源
├── media/              # 用户上传文件（音频、图片）
└── manage.py
```

## License

Private

## 运行站点

https://music.zouxiang.fun/
