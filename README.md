# 자본노트 (Capital Note)

자본시장·경제·실물 데이터를 숫자로 뜯어보는 정적 칼럼 블로그입니다. GitHub Pages로 배포됩니다.

- 라이브: https://andrewjhshin-debug.github.io/Economy-note/
- 저장소: https://github.com/andrewjhshin-debug/Economy-note
- 배포 소스: `gh-pages` 브랜치 `/` (legacy build). `main`과 내용을 항상 같게 유지합니다.

## 구조

- `index.html` — 칼럼 목록(최신순, 요약·날짜·태그·읽는 시간)
- `posts/*.html` — 개별 칼럼(오픈그래프, JSON-LD BlogPosting, 이전/다음 글)
- `about.html`, `privacy.html` — 소개, 개인정보처리방침(AdSense·쿠키 안내 포함)
- `sitemap.xml`, `robots.txt`, `feed.xml` — 검색·구독용
- `assets/style.css` — 스타일(Pretendard + Noto Serif KR, 모바일 우선, 다크모드)
- `_build/` — 생성 스크립트와 본문 원본. Jekyll이 `_`로 시작하는 폴더를 제외하므로 사이트에 노출되지 않습니다.

## 글 추가·수정

1. `_build/bodies/{slug}.html` 에 본문 조각 작성 (`<p class="lead">`, `<h2>`, `<div class="callout">` 사용)
2. `_build/build.py` 의 `POSTS` 목록에 `slug, title, dek, date, tags, summary` 추가
3. `python3 _build/build.py` 실행
4. 커밋 후 두 브랜치에 푸시

```bash
git push origin main
git push origin main:gh-pages
```

## 도메인·URL

- `SITE["base"]`(build.py)와 `about.html`·`privacy.html`의 canonical/og:url에 사이트 주소가 들어 있습니다.
- 커스텀 도메인(예: `blog.ibod.co.kr`)을 연결하면 위 주소들을 새 도메인으로 바꾸고 다시 빌드해야 합니다.

## 애드센스

- 각 페이지 `<head>`의 `<!-- Google AdSense slot -->` 주석 자리에 승인 후 스크립트를 넣습니다.
- 본문 상단·홈 상단의 `.ad-slot` 은 광고가 게재될 자리입니다.
