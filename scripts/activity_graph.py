#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""최근 기여 활동 그래프(SVG)를 직접 만든다.

외부 그래프 서비스(github-readme-activity-graph.vercel.app)가 응답하지 않아 프로필에 이미지 대신 대체 텍스트만 보였다.
그래서 GitHub Actions(.github/workflows/snake.yml)에서 이 스크립트로 SVG를 만들고, 스네이크 이미지와 함께 output 브랜치에 올린다.
README는 build_readme.py가 output 브랜치의 raw 주소로 이 파일들을 연결한다.

사용법:
  GITHUB_TOKEN=... python3 scripts/activity_graph.py dist          # GraphQL로 실제 기여 데이터를 받아 그린다
  python3 scripts/activity_graph.py preview --demo                 # 토큰 없이 임의 데이터로 모양만 확인한다

만드는 파일: activity-graph.svg(밝은 테마), activity-graph-dark.svg(어두운 테마)
"""
import datetime as dt
import json
import os
import random
import sys
import urllib.request
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "jinw00ch01")
DAYS = 31
FILES = {"light": "activity-graph.svg", "dark": "activity-graph-dark.svg"}

THEMES = {
    "light": {
        "bg": "#ffffff", "border": "#d0d7de", "title": "#6439F7", "text": "#57606a",
        "grid": "#eaeef2", "line": "#6439F7", "area": "#A371F7", "point_fill": "#ffffff",
    },
    "dark": {
        "bg": "#0d1117", "border": "#30363d", "title": "#bd93f9", "text": "#8b949e",
        "grid": "#21262d", "line": "#bd93f9", "area": "#A371F7", "point_fill": "#0d1117",
    },
}

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch_days(user, token):
    """GraphQL 기여 달력에서 날짜별 기여 수를 받아 날짜순으로 돌려준다."""
    body = json.dumps({"query": QUERY, "variables": {"login": user}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-activity-graph"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        payload = json.load(res)
    if payload.get("errors"):
        raise RuntimeError(payload["errors"])
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    days.sort()
    return [(dt.date.fromisoformat(d), c) for d, c in days]


def demo_days():
    today = dt.date.today()
    rnd = random.Random(7)
    return [(today - dt.timedelta(days=i), rnd.choice([0, 0, 1, 2, 3, 5, 8, 12]))
            for i in range(DAYS - 1, -1, -1)]


def nice_step(top):
    """눈금 간격을 1·2·5 × 10^k 중에서 고른다(대략 4칸)."""
    raw = max(top / 4, 1)
    mag = 10 ** (len(str(int(raw))) - 1)
    for m in (1, 2, 5, 10):
        if m * mag >= raw:
            return m * mag
    return 10 * mag


def render(days, theme):
    c = THEMES[theme]
    w, h = 1000, 380
    left, right, top, bottom = 64, 32, 70, 74
    pw, ph = w - left - right, h - top - bottom
    counts = [n for _, n in days]
    step = nice_step(max(counts) if counts else 0)
    ymax = max(step * 2, ((max(counts or [0]) + step - 1) // step) * step)
    n = len(days)

    def x(i):
        return left + (pw * i / (n - 1) if n > 1 else pw / 2)

    def y(v):
        return top + ph - ph * v / ymax

    font = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
    title = f"{USER}'s Contribution Graph"
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">',
        f"<title>{escape(title)}</title>",
        "<defs>",
        f'  <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{c["area"]}" stop-opacity="0.45"/>'
        f'<stop offset="1" stop-color="{c["area"]}" stop-opacity="0.02"/></linearGradient>',
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="10" fill="{c["bg"]}" stroke="{c["border"]}"/>',
        f'<text x="{w / 2}" y="40" text-anchor="middle" font-family="{font}" font-size="20" '
        f'font-weight="600" fill="{c["title"]}">{escape(title)}</text>',
    ]
    # 가로 눈금선과 값
    v = 0
    while v <= ymax:
        yy = y(v)
        o.append(f'<line x1="{left}" y1="{yy:.1f}" x2="{w - right}" y2="{yy:.1f}" stroke="{c["grid"]}" stroke-width="1"/>')
        o.append(f'<text x="{left - 10}" y="{yy + 4:.1f}" text-anchor="end" font-family="{font}" '
                 f'font-size="11" fill="{c["text"]}">{v}</text>')
        v += step
    # 날짜(일)와 달 이름
    for i, (d, _) in enumerate(days):
        o.append(f'<text x="{x(i):.1f}" y="{top + ph + 20}" text-anchor="middle" font-family="{font}" '
                 f'font-size="11" fill="{c["text"]}">{d.day}</text>')
        if i == 0 or d.day == 1:
            o.append(f'<text x="{x(i):.1f}" y="{top + ph + 36}" text-anchor="middle" font-family="{font}" '
                     f'font-size="11" font-weight="600" fill="{c["text"]}">{d.strftime("%b")}</text>')
    o.append(f'<text x="{left + pw / 2}" y="{h - 12}" text-anchor="middle" font-family="{font}" '
             f'font-size="12" fill="{c["text"]}">Days</text>')
    o.append(f'<text transform="translate(18 {top + ph / 2}) rotate(-90)" text-anchor="middle" '
             f'font-family="{font}" font-size="12" fill="{c["text"]}">Contributions</text>')
    if n:
        pts = [(x(i), y(cnt)) for i, (_, cnt) in enumerate(days)]
        line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        area = f"M{pts[0][0]:.1f},{y(0):.1f} L" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts) + \
               f" L{pts[-1][0]:.1f},{y(0):.1f} Z"
        o.append(f'<path d="{area}" fill="url(#area)"/>')
        o.append(f'<polyline points="{line}" fill="none" stroke="{c["line"]}" stroke-width="2.5" '
                 'stroke-linejoin="round" stroke-linecap="round"/>')
        for px, py in pts:
            o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{c["point_fill"]}" '
                     f'stroke="{c["line"]}" stroke-width="2"/>')
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0] if args else "dist"
    if "--demo" in sys.argv:
        days = demo_days()
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            sys.exit("GITHUB_TOKEN이 없습니다. 모양만 보려면 --demo를 붙이세요.")
        days = fetch_days(USER, token)
    today = dt.datetime.now(dt.timezone.utc).date()
    days = [(d, c) for d, c in days if d <= today][-DAYS:]
    os.makedirs(out, exist_ok=True)
    for theme, name in FILES.items():
        with open(os.path.join(out, name), "w", encoding="utf-8") as f:
            f.write(render(days, theme))
    print(f"wrote {', '.join(FILES.values())} to {out} ({days[0][0]} ~ {days[-1][0]})")


if __name__ == "__main__":
    main()
