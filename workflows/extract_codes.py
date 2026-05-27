import re
import json
from datetime import datetime

# ---------------------- 配置区（不用改）----------------------
SOURCE_LIST = [
    {
        "file": "source_mihoyo.html",
        "source_name": "米游社公开帖子",
        "source_type": "official_community",
        "url": "https://www.miyoushe.com/ys/article/18424951"
    },
    {
        "file": "source_ys_official.html",
        "source_name": "原神官网公告",
        "source_type": "official_site",
        "url": "https://ys.mihoyo.com/main/news"
    },
    {
        "file": "source_social.html",
        "source_name": "B站官方动态",
        "source_type": "official_social",
        "url": "https://www.bilibili.com/read/cv13992704"
    },
    {
        "file": "source_thirdparty.html",
        "source_name": "第三方游戏资讯站",
        "source_type": "third_party",
        "url": "https://m.3dmgame.com/ol/gl/341713.html"
    }
]

# 正则：匹配原神兑换码（12位大写字母/数字）
CODE_PATTERN = r'[A-Z0-9]{12}'
NOW = datetime.now().strftime("%Y-%m-%dT%H:%M:%S+08:00")

# ---------------------- 提取逻辑 ----------------------
all_results = []

for item in SOURCE_LIST:
    path = f"workflows/{item['file']}"
    try:
        with open(path, "r", encoding="utf-8") as f:
            html = f.read()
    except Exception as e:
        print(f"❌ 无法读取 {path}：{e}")
        continue

    # 提取所有12位兑换码
    codes = re.findall(CODE_PATTERN, html)
    codes = list(set(codes))  # 去重

    for code in codes:
        # 简单判断是否像兑换码（可按实验要求细化）
        status = "active_candidate"
        confidence = "high" if item["source_type"] in ["official_site", "official_community"] else "medium"

        record = {
            "code": code,
            "source_name": item["source_name"],
            "source_type": item["source_type"],
            "source_url": item["url"],
            "published_at": "unknown",
            "valid_from": "unknown",
            "valid_until": "unknown",
            "status": status,
            "confidence": confidence,
            "captured_at": NOW,
            "evidence_text": f"从页面匹配到兑换码 {code}"
        }
        all_results.append(record)

# ---------------------- 保存JSON ----------------------
out_path = "workflows/crawl_result.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(all_results, f, ensure_ascii=False, indent=2)

print(f"✅ 提取完成，共 {len(all_results)} 条，已保存到 {out_path}")