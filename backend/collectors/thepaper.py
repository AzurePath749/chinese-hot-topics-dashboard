import httpx

async def collect_thepaper():
    url = "https://cache.thepaper.cn/contentapi/wwwIndex/rightSidebar"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url, headers=headers)
        data = resp.json()
        items = data.get("data", []) if isinstance(data, dict) else []
        return [
            {"title": item.get("title", ""), "url": item.get("url", "")}
            for item in items[:20] if item.get("title")
        ]
