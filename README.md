# 🔥 chinese-hot-topics-dashboard

多平台热搜监控面板 | 微博/百度/抖音/知乎/B站 实时热榜 + 选题评分推荐

## 功能特性

- ✅ 多平台热搜实时采集（微博/百度/抖音/知乎/B站/澎湃新闻）
- ✅ 选题评分系统（公众号写作适合度评估）
- ✅ 热度对比图表
- ✅ 历史热榜存档（7天）
- ✅ Telegram 推送通知（可选）

## 快速开始

```bash
# 克隆项目
git clone https://github.com/AzurePath749/chinese-hot-topics-dashboard.git
cd chinese-hot-topics-dashboard

# 安装依赖
pip install -r requirements.txt

# 启动服务
cd backend
uvicorn main:app --reload --port 8000
```

打开浏览器: http://localhost:8000

## 技术栈

| 层级 | 技术 |
|------|------|
| 后端 | FastAPI + httpx |
| 前端 | 纯 HTML/CSS/JS（零构建） |
| 定时 | APScheduler |
| 部署 | Docker |

## 项目结构

```
chinese-hot-topics-dashboard/
├── backend/
│   ├── main.py              # FastAPI 主程序
│   ├── scorer.py            # 选题评分
│   ├── scheduler.py         # 定时任务
│   └── collectors/          # 各平台采集器
│       ├── weibo.py
│       ├── baidu.py
│       ├── bilibili.py
│       ├── zhihu.py
│       └── thepaper.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── data/                    # 数据存储（自动创建）
├── requirements.txt
└── README.md
```

## API 接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET  | /api/hot | 获取全平台热搜 |
| GET  | /api/hot/weibo | 微博热搜 |
| GET  | /api/hot/baidu | 百度热搜 |
| GET  | /api/hot/bilibili | B站热门 |
| GET  | /api/hot/zhihu | 知乎日报 |
| GET  | /api/recommend | 选题推荐（评分排序） |
| GET  | /api/history/{platform} | 历史存档 |

## License

MIT
