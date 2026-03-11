# 你太美 · 篮球数据系统
# 你太美，就像这个完美的压哨三分，让人热血沸腾

import random

# 球员数据（灵感来自 2026-01-28 日记中看的掘金 vs 活塞比赛）
PLAYERS = {
    "掘金": [
        {"名字": "约基奇",  "位置": "中锋",   "得分均值": 26.4, "篮板均值": 12.1, "助攻均值": 9.0},
        {"名字": "穆雷",    "位置": "控卫",   "得分均值": 21.2, "篮板均值": 4.1,  "助攻均值": 6.5},
        {"名字": "波特",    "位置": "小前锋", "得分均值": 14.7, "篮板均值": 6.2,  "助攻均值": 2.1},
        {"名字": "戈登",    "位置": "大前锋", "得分均值": 13.0, "篮板均值": 6.8,  "助攻均值": 2.9},
        {"名字": "布朗",    "位置": "得分后卫","得分均值": 9.5,  "篮板均值": 2.7,  "助攻均值": 1.4},
    ],
    "活塞": [
        {"名字": "卡宁安",  "位置": "控卫",   "得分均值": 23.5, "篮板均值": 4.5,  "助攻均值": 8.0},
        {"名字": "杜伦",    "位置": "中锋",   "得分均值": 15.0, "篮板均值": 10.3, "助攻均值": 2.2},
        {"名字": "斯图尔特","位置": "大前锋", "得分均值": 12.8, "篮板均值": 7.9,  "助攻均值": 1.5},
        {"名字": "哈里斯",  "位置": "小前锋", "得分均值": 11.0, "篮板均值": 5.5,  "助攻均值": 2.0},
        {"名字": "伊万",    "位置": "得分后卫","得分均值": 8.0,  "篮板均值": 2.0,  "助攻均值": 1.0},
    ],
}


def simulate_player_stats(player: dict) -> dict:
    """根据球员均值模拟一场比赛的数据（正态分布随机波动）。"""
    def rand_stat(mean: float, sigma_ratio: float = 0.25) -> int:
        val = random.gauss(mean, mean * sigma_ratio)
        return max(0, round(val))

    return {
        "名字":   player["名字"],
        "位置":   player["位置"],
        "得分":   rand_stat(player["得分均值"]),
        "篮板":   rand_stat(player["篮板均值"]),
        "助攻":   rand_stat(player["助攻均值"]),
    }


def simulate_game(team_a: str, team_b: str) -> None:
    """模拟一场篮球比赛并输出数据。"""
    if team_a not in PLAYERS or team_b not in PLAYERS:
        print(f"未找到球队数据，可用球队：{list(PLAYERS.keys())}")
        return

    print(f"\n{'='*50}")
    print(f"  🏀 你太美·NBA 模拟赛  {team_a} vs {team_b}")
    print(f"{'='*50}")

    score_a, score_b = 0, 0
    stats_a, stats_b = [], []

    for player in PLAYERS[team_a]:
        s = simulate_player_stats(player)
        stats_a.append(s)
        score_a += s["得分"]

    for player in PLAYERS[team_b]:
        s = simulate_player_stats(player)
        stats_b.append(s)
        score_b += s["得分"]

    # 加入底线随机分（替补等）
    score_a += random.randint(15, 35)
    score_b += random.randint(15, 35)

    _print_team_stats(team_a, stats_a, score_a)
    _print_team_stats(team_b, stats_b, score_b)

    print(f"\n{'='*50}")
    print(f"  🏆 最终比分：{team_a} {score_a}  :  {score_b} {team_b}")
    winner = team_a if score_a > score_b else team_b
    print(f"  🎉 获胜球队：{winner}  ——  你太美，{winner}！")
    print(f"{'='*50}\n")


def _print_team_stats(team: str, stats: list, total_score: int) -> None:
    """打印单支球队的数据表格。"""
    print(f"\n  【{team}】  球队得分：{total_score}")
    print(f"  {'姓名':<8} {'位置':<6} {'得分':>4} {'篮板':>4} {'助攻':>4}")
    print(f"  {'-'*32}")
    for s in stats:
        print(f"  {s['名字']:<8} {s['位置']:<6} {s['得分']:>4} {s['篮板']:>4} {s['助攻']:>4}")


def mvp_of_game(team_a: str, team_b: str) -> None:
    """选出本场比赛 MVP（得分最高）。"""
    all_players = PLAYERS.get(team_a, []) + PLAYERS.get(team_b, [])
    if not all_players:
        print("未找到球员数据")
        return

    stats = [simulate_player_stats(p) for p in all_players]
    mvp = max(stats, key=lambda x: x["得分"] * 1.0 + x["篮板"] * 0.5 + x["助攻"] * 0.7)
    print(f"\n🏅 本场 MVP：{mvp['名字']}（{mvp['位置']}）")
    print(f"   得分 {mvp['得分']}  篮板 {mvp['篮板']}  助攻 {mvp['助攻']}")
    print(f"   你太美了，{mvp['名字']}！ 🏀\n")


def show_team_roster(team: str) -> None:
    """展示球队名单。"""
    if team not in PLAYERS:
        print(f"未找到球队 '{team}'，可用球队：{list(PLAYERS.keys())}")
        return
    print(f"\n🏀 {team} 球队名单")
    print(f"  {'姓名':<8} {'位置':<6} {'场均得分':>8} {'场均篮板':>8} {'场均助攻':>8}")
    print(f"  {'-'*44}")
    for p in PLAYERS[team]:
        print(f"  {p['名字']:<8} {p['位置']:<6} {p['得分均值']:>8.1f} {p['篮板均值']:>8.1f} {p['助攻均值']:>8.1f}")
    print()


if __name__ == "__main__":
    random.seed(42)  # 固定随机种子，结果可复现

    print("欢迎使用「你太美·篮球数据系统」🏀")
    print("灵感来源：2026-01-28 日记中看掘金 vs 活塞 NBA 比赛 🎉\n")

    show_team_roster("掘金")
    show_team_roster("活塞")

    simulate_game("掘金", "活塞")
    mvp_of_game("掘金", "活塞")
