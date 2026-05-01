import httpx
import re

async def collect_baidu():
    url = "https://top.baidu.com/board?tab=realtime"
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    }
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url, headers=headers)
        html = resp.text
        
        hot_pattern = re.findall(r'hot-index__num">(.*?)</span>', html)
        title_pattern = re.findall(r'class="c-single-text-ellipsis">(.*?)</div>', html)
        
        items = []
        for i, title in enumerate(title_pattern[:20]):
            title = title.strip()
            if not title or len(title) < 3:
                continue
            hot = hot_pattern[i] if i < len(hot_pattern) else "0"
            items.append({"title": title, "hot": hot})
        
        if not items:
            return [{"title": "百度热搜需JS渲染，可配置Playwright采集", "hot": 0}]
        return items
