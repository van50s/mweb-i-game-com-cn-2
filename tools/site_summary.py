import json
import sys
from datetime import datetime

SITE_DATA = {
    "mweb_i_game": {
        "url": "https://mweb-i-game.com.cn",
        "keywords": ["爱游戏", "游戏平台", "移动游戏", "网页游戏"],
        "tags": ["休闲", "策略", "RPG", "动作"],
        "description": "爱游戏是一个专注于提供高品质移动和网页游戏体验的平台，涵盖多种类型游戏，界面简洁，上手容易。",
        "last_updated": "2025-03-15"
    },
    "example_gamesite": {
        "url": "https://example-gamesite.com",
        "keywords": ["游戏社区", "玩家互动", "游戏资讯"],
        "tags": ["社区", "资讯", "攻略"],
        "description": "一个虚构的游戏社区站点，用于演示数据格式。"
    }
}

def generate_summary_entry(entry_id: str, entry: dict) -> str:
    """根据单条站点数据生成格式化的摘要段落"""
    lines = []
    lines.append(f"站点标识: {entry_id}")
    lines.append(f"主  页: {entry['url']}")
    lines.append(f"关键词: {', '.join(entry['keywords'])}")
    lines.append(f"标签:   {', '.join(entry['tags'])}")
    lines.append(f"简介:   {entry['description']}")
    lines.append(f"更新日: {entry.get('last_updated', '未知')}")
    return "\n".join(lines)

def generate_full_summary(data: dict) -> str:
    """生成包含所有站点的完整摘要"""
    parts = []
    parts.append("=" * 56)
    parts.append(" 站点资料结构化摘要")
    parts.append(f" 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    parts.append(f" 统计站点数: {len(data)}")
    parts.append("=" * 56)
    parts.append("")
    for site_id, site_info in data.items():
        parts.append(generate_summary_entry(site_id, site_info))
        parts.append("-" * 40)
    parts.append("=" * 56)
    parts.append("摘要结束")
    return "\n".join(parts)

def filter_site_data(data: dict, keyword: str = "") -> dict:
    """根据关键词过滤站点数据（忽略大小写）"""
    if not keyword:
        return data
    filtered = {}
    kw_lower = keyword.lower()
    for site_id, site_info in data.items():
        all_text = " ".join([
            site_info["url"],
            " ".join(site_info["keywords"]),
            " ".join(site_info["tags"]),
            site_info["description"]
        ]).lower()
        if kw_lower in all_text:
            filtered[site_id] = site_info
    return filtered

def main():
    # 默认输出全部摘要
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        print("用法: python site_summary.py [关键词]")
        print("示例: python site_summary.py 爱游戏")
        print("      python site_summary.py  # 输出全部摘要")
        sys.exit(0)

    keyword = sys.argv[1] if len(sys.argv) > 1 else ""
    filtered = filter_site_data(SITE_DATA, keyword)
    if not filtered:
        print(f"未找到包含关键词 '{keyword}' 的站点。")
        sys.exit(1)

    summary = generate_full_summary(filtered)
    print(summary)

    # 额外输出 JSON 格式供程序使用
    print("\n--- JSON 格式 ---")
    print(json.dumps(filtered, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()