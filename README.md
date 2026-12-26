# Member 1 使用说明

这是校园社团系统的 Django 数据库核心起步包。包含 7 个业务模型、迁移、演示数据和数据库测试。尚无完整网站页面，队友需要在同一项目中开发各自模块。

## 运行

建议 Python 3.12 或以上。进入本目录后运行：

    python -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements.txt
    .\.venv\Scripts\python manage.py migrate
    .\.venv\Scripts\python manage.py seed_clubs
    .\.venv\Scripts\python manage.py test clubs

seed_clubs 可重复运行。种子用户没有可用密码，登录功能由 Member 5 接入。默认使用 SQLite 方便本地试跑。简报列举了 MySQL、PostgreSQL 等数据库，建议全组确认课程是否接受 SQLite，若要求服务器数据库则统一切换并重新测试迁移。

## 交接

- clubs/models.py 定义业务字段、关系和约束。
- clubs/migrations/0001_initial.py 是迁移文件，请提交到 Git。
- clubs/management/commands/seed_clubs.py 生成虚构数据。
- clubs/tests.py 验证唯一约束、级联和关联加载。
- database-design.md 提供 ERD、字典和评估草稿。
- Member 2 负责 Club、ClubMember、Announcement 的页面与业务流程。
- Member 3 负责 Inventory。Member 4 负责 Event、EventRegistration。
- Member 5 对接 User.role，完成登录与角色访问控制。

数据库业务规则仍需讨论。活动容量、开放状态、社团负责人归属和并发报名需要由业务流程进一步实现和测试。模型 choices 会参与 Django 表单验证，直接 save() 不自动调用 full_clean()。

不要提交 db.sqlite3、虚拟环境或本地配置。修改模型后运行 makemigrations、migrate、test，并通知队友拉取迁移。已有共享迁移不要随意改写。
