def score_topic(title: str):
    if not title:
        return 0, "C", []
    score = 0
    angles = []
    
    if any(k in title for k in ["价格", "工资", "养老金", "补贴", "房价", "油价", "收费", "涨价", "免费", "钱", "收入", "医保", "社保"]):
        score += 30
        angles.append("民生利益角度：钱袋子问题")
    if any(k in title for k in ["政策", "规定", "出台", "发布", "通知", "办法", "条例"]):
        score += 25
        angles.append("政策解读角度：政策对普通人影响")
    if any(k in title for k in ["孩子", "教育", "家长", "老师", "学校", "家庭", "婚姻", "离婚", "亲子"]):
        score += 25
        angles.append("家庭情感角度：家长共鸣话题")
    if any(k in title for k in ["维权", "投诉", "曝光", "欺骗", "欺诈", "造假", "黑幕", "内幕", "不公"]):
        score += 20
        angles.append("维权视角：消费者踩坑经历")
    if any(k in title for k in ["争议", "热搜", "引发", "讨论", "怎么看", "如何评价"]):
        score += 15
        angles.append("观点碰撞角度：站队讨论")
    if any(k in title for k in ["AI", "ChatGPT", "人工智能", "机器人", "大模型", "DeepSeek"]):
        score += 20
        angles.append("科技前沿角度：AI改变生活")
    if any(k in title for k in ["明星", "网红", "演员", "歌手", "综艺", "演唱会", "八卦"]):
        score += 10
        angles.append("娱乐角度：粉丝经济")
    if any(k in title for k in ["年轻人", "00后", "90后", "考研", "考公", "求职", "就业", "辞职"]):
        score += 20
        angles.append("年轻人共鸣：求职/职场焦虑")
    if any(k in title for k in ["网友", "热搜", "刷屏", "爆火", "出圈"]):
        score += 15
        angles.append("热点效应：已验证传播力")
    
    if score >= 80:
        return score, "A", angles[:3]
    elif score >= 60:
        return score, "B", angles[:2]
    else:
        return score, "C", angles[:1] if angles else ["一般话题"]
