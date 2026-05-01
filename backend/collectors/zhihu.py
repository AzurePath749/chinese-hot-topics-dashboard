import httpx

async def collect_zhihu():
    url = "https://news-at.zhihu.com/api/4/news/latest"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url, headers=headers)
        data = resp.json()
        stories = data.get("stories", [])
        return [
            {"title": item.get("title", ""), "url": item.get("url", ""), "id": item.get("id", "")}
            for item in stories[:20] if item.get("title")
        ]
