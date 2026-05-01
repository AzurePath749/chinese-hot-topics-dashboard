import asyncio
import time
from datetime import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

from collectors.weibo import collect_weibo
from collectors.baidu import collect_baidu
from collectors.bilibili import collect_bilibili
from collectors.zhihu import collect_zhihu
from collectors.thepaper import collect_thepaper
from scorer import score_topic
import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(DATA_DIR, exist_ok=True)


def save_history(platform: str, items: list):
    path = os.path.join(DATA_DIR, f"{platform}_history.json")
    history = []
    if os.path.exists(path):
        try:
            history = json.loads(open(path).read())
        except Exception:
            history = []
    history.append({"ts": time.time(), "time": datetime.now().isoformat(), "items": items})
    history = history[-100:]
    open(path, "w", encoding="utf-8").write(json.dumps(history, ensure_ascii=False))


async def collect_all():
    results = {}
    tasks = [
        ("weibo", collect_weibo()),
        ("baidu", collect_baidu()),
        ("bilibili", collect_bilibili()),
        ("zhihu", collect_zhihu()),
        ("thepaper", collect_thepaper()),
    ]
    for name, coro in tasks:
        try:
            items = await asyncio.wait_for(coro, timeout=15)
            results[name] = items
            save_history(name, items)
        except Exception as e:
            results[name] = [{"title": f"采集失败: {e}", "hot": 0}]
    return results


@asynccontextmanager
async def lifespan(app: FastAPI):
    import scheduler
    scheduler.start()
    yield
    scheduler.stop()


app = FastAPI(title="热搜监控面板", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/api/hot")
async def get_all_hot():
    return await collect_all()


@app.get("/api/hot/{platform}")
async def get_platform_hot(platform: str):
    collectors = {
        "weibo": collect_weibo,
        "baidu": collect_baidu,
        "bilibili": collect_bilibili,
        "zhihu": collect_zhihu,
        "thepaper": collect_thepaper,
    }
    if platform not in collectors:
        return {"error": "未知平台"}
    try:
        items = await asyncio.wait_for(collectors[platform](), timeout=15)
        return {platform: items}
    except Exception as e:
        return {platform: [{"title": f"采集失败: {e}", "hot": 0}]}


@app.get("/api/recommend")
async def get_recommend():
    all_data = await collect_all()
    recommendations = []
    for platform, items in all_data.items():
        for item in items[:5]:
            title = item.get("title", "")
            if not title:
                continue
            score, level, angles = score_topic(title)
            if level in ("A", "B"):
                item["score"] = score
                item["level"] = level
                item["angles"] = angles
                item["platform"] = platform
                recommendations.append(item)
    recommendations.sort(key=lambda x: x["score"], reverse=True)
    return {"recommendations": recommendations[:10]}


@app.get("/api/history/{platform}")
async def get_history(platform: str, limit: int = 10):
    path = os.path.join(DATA_DIR, f"{platform}_history.json")
    if not os.path.exists(path):
        return {"history": []}
    try:
        history = json.loads(open(path, encoding="utf-8").read())
        return {"history": history[-limit:]}
    except Exception:
        return {"history": []}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
