import httpx

async def collect_bilibili():
    url = "https://api.bilibili.com/x/web-interface/ranking/v2?rid=0&type=all"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
        "Referer": "https://www.bilibili.com",
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url, headers=headers)
        data = resp.json()
        if data.get("code") != 0:
            return [{"title": "B站接口异常", "hot": 0}]
        items = data.get("data", {}).get("list", [])
        return [
            {
                "title": item.get("title", "").strip(),
                "hot": item.get("stat", {}).get("view", 0),
                "author": item.get("owner", {}).get("name", ""),
            }
            for item in items[:20] if item.get("title")
        ]
