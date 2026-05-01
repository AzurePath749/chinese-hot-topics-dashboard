let currentPlatform = 'all';

async function refreshAll() {
  document.getElementById('hotList').innerHTML = '<div class="loading">加载中...</div>';
  document.getElementById('recommendList').innerHTML = '<div class="loading">分析中...</div>';
  try {
    const [hotRes, recRes] = await Promise.all([
      fetch('/api/hot').then(r => r.json()),
      fetch('/api/recommend').then(r => r.json()),
    ]);
    renderHot(hotRes);
    renderRecommend(recRes.recommendations || []);
    document.getElementById('updateTime').textContent = new Date().toLocaleTimeString('zh-CN');
  } catch(e) {
    document.getElementById('hotList').innerHTML = '<div class="loading">加载失败: ' + e.message + '</div>';
  }
}

function renderHot(data) {
  const container = document.getElementById('hotList');
  const platforms = currentPlatform === 'all' ? ['weibo', 'baidu', 'bilibili', 'zhihu', 'thepaper'] : [currentPlatform];
  let html = '';
  let idx = 1;
  for (const p of platforms) {
    const items = data[p] || [];
    if (!items.length) continue;
    html += '<div class="section-title" style="margin-top:16px;">' + getPlatformName(p) + '</div>';
    for (const item of items.slice(0, 10)) {
      const hot = item.hot ? (typeof item.hot === 'number' ? formatNum(item.hot) : item.hot) : '-';
      html += '<div class="item"><div class="item-left"><div class="item-title">' + idx + '. ' + escapeHtml(item.title) + '</div><div class="item-meta">' + (item.author ? 'UP: ' + escapeHtml(item.author) : '') + '</div></div><div class="item-right"><div class="item-hot">' + hot + '</div></div></div>';
      idx++;
    }
  }
  container.innerHTML = html || '<div class="loading">暂无数据</div>';
}

function renderRecommend(recs) {
  const container = document.getElementById('recommendList');
  if (!recs.length) { container.innerHTML = '<div class="loading">暂无推荐</div>'; return; }
  let html = '';
  for (const item of recs) {
    const levelClass = 'level-' + (item.level || 'c').toLowerCase();
    html += '<div class="item"><div class="item-left"><div class="item-title"><span class="platform-tag">' + getPlatformName(item.platform) + '</span>' + escapeHtml(item.title) + '</div><div class="angle">推荐角度: ' + (item.angles || []).join(' | ') + '</div></div><div class="item-right"><div class="' + levelClass + '">' + (item.level === 'A' ? '⭐⭐' : '⭐') + ' ' + item.level + '</div><div class="score">' + item.score + '分</div></div></div>';
  }
  container.innerHTML = html;
}

function showPlatform(p) {
  currentPlatform = p;
  document.querySelectorAll('.tab').forEach(t => t.classList.toggle('active', t.textContent === (p === 'all' ? '全部' : getPlatformName(p))));
  refreshAll();
}

function getPlatformName(p) { return {weibo:'微博', baidu:'百度', bilibili:'B站', zhihu:'知乎', thepaper:'澎湃'}[p] || p; }
function formatNum(n) { if (n >= 100000000) return (n/100000000).toFixed(1) + '亿'; if (n >= 10000) return (n/10000).toFixed(1) + '万'; return n.toString(); }
function escapeHtml(s) { if (!s) return ''; return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }

refreshAll();
setInterval(refreshAll, 5 * 60 * 1000);
