#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""정적 사이트 생성기 — 사람이 읽는 HTML만 만든다."""
import re
import html
import pathlib
import datetime

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
BODIES = HERE / "bodies"

SITE = {
    "name": "자본노트",
    "en": "Capital Note",
    "tagline": "숫자와 시장 사이, 오늘의 자본시장 읽기",
    "desc": "자본시장·경제·실물 데이터를 숫자로 뜯어보는 칼럼 노트. 배당과 지배구조, 매크로의 시계, 사모펀드가 보는 산업, AI 시대의 희소성까지.",
    "base": "https://andrewjhshin-debug.github.io/economy-note",
    "author": "신준혁",
    "email": "andrewjhshin@gmail.com",
}

POSTS = [
    {
        "slug": "nps-dividend-vote",
        "title": "배당에 98%가 찬성했는데, 5명 중 4명은 반대했다",
        "dek": "국민연금과 해외 연기금의 표가 갈린 이유는 배당 호불호가 아니라, 배당을 판단할 시간이었습니다.",
        "date": "2026-12-11",
        "tags": ["배당", "주주총회", "연기금", "기업지배구조"],
        "summary": "국민연금 98% 찬성, APG·CalPERS 19%, 알리안츠 22%, L&G·BNP파리바 25%. 같은 안건에 왜 이렇게 다른 답이 나왔을까. 재무제표와 배당이 묶인 안건, 주총 1주 전 감사보고서 공시라는 구조를 뜯어봅니다.",
    },
    {
        "slug": "exports-vs-kospi-sidecar",
        "title": "수출은 83% 늘고 지수는 4% 빠졌다 — 같은 날 두 숫자를 읽는 법",
        "dek": "수출은 지난 열흘의 기록이고, 코스피는 내일의 금리에 대한 답안지입니다.",
        "date": "2026-12-11",
        "tags": ["코스피", "수출", "매크로", "환율"],
        "summary": "12월 11일 코스피 -3.95%, 매도 사이드카. 같은 날 수출은 +83.4%. 미국 CPI 3.7%와 나스닥 -3.03%, 환율 1,328원을 겹쳐놓고 두 숫자가 어긋난 이유를 따라갑니다.",
    },
    {
        "slug": "kpop-lightstick-valuation",
        "title": "응원봉 하나에 2,000억 — 콘서트장에서 사모펀드가 본 것",
        "dek": "팬덤이 사는 건 플라스틱이 아니라 ‘공연의 일부’라는 경험이고, 회사가 파는 건 그 경험을 전달하는 프로토콜입니다.",
        "date": "2026-12-11",
        "tags": ["K-팝", "사모펀드", "굿즈", "플랫폼"],
        "summary": "코팬글로벌의 매출은 2022년 631억에서 2025년 2,195억으로, 영업이익은 48억에서 152억으로 늘었습니다. 매출 3.5배에 마진은 7%대. 사모펀드가 670억, 1,300억을 넣은 이유와 이 사업의 약한 고리를 봅니다.",
    },
    {
        "slug": "dating-app-valuation",
        "title": "직장 인증 붙은 소개팅앱, 200억은 비싼 값일까",
        "dek": "매출 38% 성장에 영업이익 3.6배. 숫자는 좋아 보이는데, 가격표는 다른 이야기를 합니다.",
        "date": "2026-12-11",
        "tags": ["데이팅앱", "M&A", "구독경제", "밸류에이션"],
        "summary": "골드스푼 운영사 트리플콤마의 지분 100% 희망가 200억. 2024년 매출 110.6억·영업이익 18억·순이익 17.6억, PER 약 11배. 성장률 둔화와 일본·결혼 시장 확장 사이에서 이 값을 계산합니다.",
    },
    {
        "slug": "verification-is-scarce",
        "title": "AI가 답을 1초에 쏟는 시대, 비싼 건 ‘틀린 기록’이다",
        "dek": "생성은 싸고 검증은 희소하다. 병목이 옮겨간 자리에서 무엇이 자산이 되는지.",
        "date": "2026-12-11",
        "tags": ["AI", "반도체", "데이터", "R&D"],
        "summary": "소재 후보를 뽑는 비용은 0에 수렴했지만, 팹에서 검증하는 비용은 그대로입니다. 논문에 안 실리는 실패 실험 데이터가 왜 산업의 자산이 되는지, 디스플레이 산화물 박막과 메모리 공정의 연결로 설명합니다.",
    },
]

# 읽기 시간: 공백 제외 글자 수 / 500자(분)
def reading_time(body_html: str) -> int:
    text = re.sub(r"<[^>]+>", " ", body_html)
    text = html.unescape(text)
    chars = len(re.sub(r"\s", "", text))
    return max(3, round(chars / 500))


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def post_date_kr(d: str) -> str:
    dt = datetime.date.fromisoformat(d)
    return f"{dt.year}년 {dt.month}월 {dt.day}일"


def head(title, desc, canonical, prefix="", og_type="website", extra_head="", jsonld="", keywords=""):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{f'<meta name="keywords" content="{esc(keywords)}">' if keywords else ''}
<meta name="author" content="{esc(SITE['author'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<link rel="alternate" type="application/rss+xml" title="{esc(SITE['name'])} RSS" href="{prefix}feed.xml">
<link rel="stylesheet" href="{prefix}assets/style.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@500;600;700&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard-dynamic-subset.min.css">
<!-- Google AdSense slot: 승인 후 <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXXXXXXXXXX" crossorigin="anonymous"></script> 를 이 자리에 삽입 -->
{extra_head}
{jsonld}
</head>
<body>
<a class="skip" href="#main">본문으로 건너뛰기</a>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="{prefix}index.html">
      <span class="brand-mark">資</span>
      <span class="brand-text"><strong>{esc(SITE['name'])}</strong><em>{esc(SITE['en'])}</em></span>
    </a>
    <nav class="nav" aria-label="주요 메뉴">
      <a href="{prefix}index.html">칼럼</a>
      <a href="{prefix}about.html">소개</a>
      <a href="{prefix}privacy.html">개인정보</a>
      <a class="rss" href="{prefix}feed.xml">RSS</a>
    </nav>
  </div>
</header>
"""


FOOTER = f"""<footer class="site-foot">
  <div class="wrap foot-inner">
    <div>
      <p class="foot-brand">{esc(SITE['name'])} <span>{esc(SITE['en'])}</span></p>
      <p class="foot-desc">{esc(SITE['tagline'])}</p>
    </div>
    <div class="foot-links">
      <a href="{{prefix}}index.html">칼럼 목록</a>
      <a href="{{prefix}}about.html">소개</a>
      <a href="{{prefix}}privacy.html">개인정보처리방침</a>
      <a href="{{prefix}}feed.xml">RSS</a>
    </div>
  </div>
  <div class="wrap foot-note">
    <p>본 사이트의 글은 공개된 수치와 자료를 바탕으로 한 개인적 분석이며, 특정 종목이나 상품의 매수·매도 권유가 아닙니다. 투자 판단과 그 결과는 투자자 본인에게 있습니다.</p>
    <p>&copy; 2026 {esc(SITE['name'])}. All rights reserved.</p>
  </div>
</footer>
</body>
</html>
"""


def ad_slot(label="광고"):
    return f"""<aside class="ad-slot" aria-label="{label}">
  <!-- Google AdSense slot -->
  <span class="ad-label">{label}</span>
</aside>"""


def build():
    posts = []
    for p in POSTS:
        body = (BODIES / f"{p['slug']}.html").read_text(encoding="utf-8")
        p = dict(p)
        p["body"] = body
        p["read"] = reading_time(body)
        posts.append(p)

    # ---- 개별 글 ----
    for i, p in enumerate(posts):
        url = f"{SITE['base']}/posts/{p['slug']}.html"
        prev_p = posts[i - 1] if i > 0 else None
        next_p = posts[i + 1] if i + 1 < len(posts) else None
        tags_html = "".join(f'<a class="tag" href="../index.html">{esc(t)}</a>' for t in p["tags"])
        jsonld = f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BlogPosting",
"headline":"{esc(p['title'])}","description":"{esc(p['description'] if 'description' in p else p['summary'])}",
"datePublished":"{p['date']}","dateModified":"{p['date']}",
"inLanguage":"ko","url":"{url}",
"author":{{"@type":"Person","name":"{esc(SITE['author'])}"}},
"publisher":{{"@type":"Organization","name":"{esc(SITE['name'])}"}},
"mainEntityOfPage":{{"@type":"WebPage","@id":"{url}"}}}}
</script>"""

        nav = []
        if prev_p:
            nav.append(f'<a class="pn prev" href="{prev_p["slug"]}.html"><span>이전 글</span><strong>{esc(prev_p["title"])}</strong></a>')
        if next_p:
            nav.append(f'<a class="pn next" href="{next_p["slug"]}.html"><span>다음 글</span><strong>{esc(next_p["title"])}</strong></a>')
        nav_html = f'<nav class="post-nav" aria-label="글 이동">{"".join(nav)}</nav>' if nav else ""

        page = head(
            f"{p['title']} — {SITE['name']}",
            p["summary"],
            url,
            prefix="../",
            og_type="article",
            jsonld=jsonld,
            keywords=", ".join(p["tags"]),
        )
        page += f"""<main id="main">
  <article class="post">
    <div class="wrap narrow">
      <header class="post-head">
        <div class="post-tags">{tags_html}</div>
        <h1>{esc(p['title'])}</h1>
        <p class="dek">{esc(p['dek'])}</p>
        <div class="post-meta">
          <time datetime="{p['date']}">{post_date_kr(p['date'])}</time>
          <span class="dot">·</span>
          <span>읽는 시간 {p['read']}분</span>
        </div>
      </header>
      {ad_slot("광고")}
      <div class="prose">
{p['body']}
      </div>
      <div class="post-foot">
        <a class="back" href="../index.html">← 칼럼 목록으로</a>
      </div>
      {nav_html}
    </div>
  </article>
</main>
"""
        page += FOOTER.replace("{prefix}", "../")
        (ROOT / "posts" / f"{p['slug']}.html").write_text(page, encoding="utf-8")

    # ---- 홈 ----
    cards = []
    for idx, p in enumerate(posts, 1):
        cards.append(f"""    <li class="card">
      <a class="card-link" href="posts/{p['slug']}.html">
        <div class="card-top">
          <span class="num">{idx:02d}</span>
          <div class="card-tags">{' '.join(f'<span class="tag">{esc(t)}</span>' for t in p['tags'][:3])}</div>
        </div>
        <h2>{esc(p['title'])}</h2>
        <p class="card-sum">{esc(p['summary'])}</p>
        <div class="card-meta"><time datetime="{p['date']}">{post_date_kr(p['date'])}</time><span class="dot">·</span><span>읽는 시간 {p['read']}분</span></div>
      </a>
    </li>""")

    home = head(
        f"{SITE['name']} — {SITE['tagline']}",
        SITE["desc"],
        f"{SITE['base']}/",
        keywords="경제 칼럼, 자본시장, 주식 분석, 배당, 매크로, 사모펀드, 반도체",
        jsonld=f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Blog","name":"{esc(SITE['name'])}","url":"{SITE['base']}/","inLanguage":"ko","description":"{esc(SITE['desc'])}"}}
</script>""",
    )
    home += f"""<main id="main">
  <section class="hero">
    <div class="wrap narrow">
      <p class="kicker">자본시장 · 실물경제 · 숫자 읽기</p>
      <h1>{SITE['tagline']}</h1>
      <p class="hero-sub">{esc(SITE['desc'])}</p>
    </div>
  </section>
  {ad_slot("광고")}
  <section class="list">
    <div class="wrap narrow">
      <div class="sec-head"><h2>최근 칼럼</h2><span class="count">전체 {len(posts)}편</span></div>
      <ol class="cards">
{chr(10).join(cards)}
      </ol>
    </div>
  </section>
  <section class="about-strip">
    <div class="wrap narrow">
      <h2>이 노트에 대하여</h2>
      <p>뉴스의 숫자는 대개 결론만 남기고 과정을 지웁니다. 이 노트는 그 과정을 다시 계산해 봅니다. 배당과 지배구조, 금리와 환율의 시계, 사모펀드가 사는 것, AI 시대에 희소해지는 것까지 — 오늘의 시장을 조금 더 길게 읽기 위한 기록입니다.</p>
      <a class="link-arrow" href="about.html">소개 보기 →</a>
    </div>
  </section>
</main>
"""
    home += FOOTER.replace("{prefix}", "")
    (ROOT / "index.html").write_text(home, encoding="utf-8")

    # ---- sitemap ----
    urls = [f"{SITE['base']}/", f"{SITE['base']}/about.html", f"{SITE['base']}/privacy.html"]
    urls += [f"{SITE['base']}/posts/{p['slug']}.html" for p in posts]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lastmod = "2026-12-11"
        pri = "1.0" if u.endswith("/") else ("0.8" if "/posts/" in u else "0.5")
        sm.append(f"  <url><loc>{u}</loc><lastmod>{lastmod}</lastmod><priority>{pri}</priority></url>")
    sm.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")

    # ---- robots ----
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE['base']}/sitemap.xml\n",
        encoding="utf-8",
    )

    # ---- feed ----
    items = []
    for p in posts:
        url = f"{SITE['base']}/posts/{p['slug']}.html"
        pub = f"{p['date']}T09:00:00+09:00"
        items.append(f"""    <item>
      <title>{esc(p['title'])}</title>
      <link>{url}</link>
      <guid isPermaLink="true">{url}</guid>
      <pubDate>{datetime.datetime.fromisoformat(pub).strftime('%a, %d %b %Y %H:%M:%S %z')}</pubDate>
      <description>{esc(p['summary'])}</description>
      <category>{esc(p['tags'][0])}</category>
    </item>""")
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{esc(SITE['name'])}</title>
    <link>{SITE['base']}/</link>
    <atom:link href="{SITE['base']}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>{esc(SITE['desc'])}</description>
    <language>ko</language>
    <lastBuildDate>{datetime.datetime(2026,12,11,9,0).strftime('%a, %d %b %Y %H:%M:%S')} +0900</lastBuildDate>
{chr(10).join(items)}
  </channel>
</rss>
"""
    (ROOT / "feed.xml").write_text(feed, encoding="utf-8")

    for p in posts:
        print(f"posts/{p['slug']}.html  ({p['read']}분)")
    print("index.html, sitemap.xml, robots.txt, feed.xml 생성 완료")


if __name__ == "__main__":
    build()
