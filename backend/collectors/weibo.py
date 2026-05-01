import httpx

async def collect_weibo():
    url = "https://weibo.com/ajax/side/hotSearch"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Referer": "https://weibo.com",
        "Accept": "application/json",
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url, headers=headers)
        data = resp.json()
        if data.get("ok") != 1:
            return [{"title": "微博接口异常", "hot": 0}]
        items = data.get("data", {}).get("realtime", [])
        return [
            {"title": item.get("word", ""), "hot": item.get("raw_hot", 0)}
            for item in items[:20] if item.get("word")
        ]
