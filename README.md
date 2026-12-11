# 자본노트 (Capital Note)

자본시장·경제·실물 데이터를 숫자로 뜯어보는 정적 칼럼 블로그입니다.
GitHub Pages로 배포됩니다.

## 구조

- `index.html` — 칼럼 목록
- `posts/*.html` — 개별 칼럼
- `about.html`, `privacy.html` — 소개, 개인정보처리방침(AdSense 대비)
- `sitemap.xml`, `robots.txt`, `feed.xml`
- `assets/style.css` — 스타일
- `_build/` — 생성 스크립트(사이트에 노출되지 않음)

## 글 추가

1. `_build/bodies/{slug}.html` 에 본문 작성
2. `_build/build.py` 의 `POSTS` 목록에 항목 추가
3. `python3 _build/build.py` 실행 후 커밋
