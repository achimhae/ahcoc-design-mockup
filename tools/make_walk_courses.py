"""서울 근대사 산책 코스 상세 화면(T4)을 만든다. 갑신정변의 길(walk-gapsin.html)은 손으로 그린 동선도가 있어 제외.

- 장소 해설은 Claude 초안이며 실무진 사실 확인을 거쳐 확정함(화면에 '해설 초안' 표시).
- 동선 개략도는 정류점 수에 맞춰 자동으로 그림(실제 거리·방향 아님).
사용: python tools/make_walk_courses.py   (디자인_시안 폴더에서). 만든 뒤 tools/build_colors.py 를 다시 돌림.
"""
from pathlib import Path
from urllib.parse import quote
from html import escape

ROOT = Path(__file__).resolve().parent.parent

ORDER = [
    ("walk-gapsin.html", "갑신정변의 길"),
    ("walk-gabo.html", "갑오개혁의 길"),
    ("walk-daehan.html", "대한제국의 길"),
    ("walk-jaju.html", "민중이 외친 자주의 길"),
    ("walk-chimryak.html", "침략의 길"),
    ("walk-bukchon.html", "북촌 사람들 이야기"),
]

COURSES = {
    "walk-bukchon.html": dict(
        no=6, when="4월 둘째 주 · 요일·시간 추후 안내", start="원서공원", hours="약 2시간",
        lead="창덕궁 담장 옆 원서동에서 정독도서관까지, 개화와 해방, 우리말과 한옥을 지킨 북촌 사람들의 자취를 따라 걷습니다.",
        themes=["개화파 젊은이들은 북촌 어느 사랑방에서 새 세상을 배웠나",
                "해방 직후 새 나라를 준비한 사람들",
                "우리말과 우리 집을 지켜 낸 사람들"],
        hero="원서공원과 창덕궁 서쪽 담장",
        stops=[("원서공원", "창덕궁 서쪽 담장을 따라 난 원서동의 작은 공원. 산책을 시작하는 곳"),
               ("계동 여운형 집터·건국준비위원회 터", "1945년 8월 해방 직후 여운형이 조선건국준비위원회를 이끌며 새 나라를 준비한 계동 일대"),
               ("헌법재판소(박규수 집터·재동 백송)", "개화사상의 스승 박규수의 사랑방에 김옥균·박영효 등 젊은 개화파가 드나들었다. 갑신정변 뒤 홍영식의 집은 서양식 병원 제중원이 되었다"),
               ("가회동 북촌 한옥", "1920~30년대 건양사 정세권이 지은 도시형 한옥. 일본인 주택이 북쪽으로 밀려오던 때 조선인의 터전을 지켰다"),
               ("조선어학회 터", "『우리말 큰사전』을 만들던 자리. 1942년 조선어학회 사건으로 학자들이 붙잡혀 갔다. 회관 건물은 정세권이 내놓았다"),
               ("정독도서관(김옥균·서재필 집터)", "옛 경기고등학교 자리. 갑신정변을 이끈 김옥균과 서재필의 집이 있던 곳")],
        photos=["원서공원", "헌법재판소 재동 백송", "조선어학회 터 표석"],
    ),
    "walk-daehan.html": dict(
        no=3, when="3월 셋째 주 · 요일·시간 추후 안내", start="덕수궁 대한문", hours="약 2시간",
        lead="고종이 아관파천 뒤 돌아온 경운궁(덕수궁)과 정동을 걸으며, 자주 근대국가를 꿈꾼 대한제국의 도전과 좌절을 살펴봅니다.",
        themes=["고종은 왜 경복궁이 아닌 경운궁으로 돌아왔나",
                "대한제국과 광무개혁이 그린 근대국가",
                "을사늑약, 대한제국은 어떻게 주권을 빼앗겼나"],
        hero="덕수궁 중화전",
        stops=[("대한문", "덕수궁(옛 경운궁)의 정문. 산책을 시작하는 곳"),
               ("중화전", "황제국의 위엄을 담아 세운 대한제국의 정전. 1904년 불탄 뒤 다시 지었다"),
               ("석조전", "1910년 완공된 서양식 전각. 해방 뒤 미·소 공동위원회가 열린 곳"),
               ("정동길", "정동제일교회, 배재학당 등 근대 학교·교회와 각국 공사관이 모였던 길"),
               ("옛 러시아공사관", "1896년 아관파천 때 고종이 1년 동안 머문 곳. 지금은 탑만 남았다"),
               ("중명전", "1905년 을사늑약이 강제로 맺어진 곳. 고종이 헤이그 특사를 보내 국제사회에 알리려 했다")],
        photos=["덕수궁", "옛 러시아공사관 탑", "중명전"],
        photo_imgs={0: ("assets/img/walk/walk-2025-deoksugung.jpg", 506, "지난 산책 참가자들이 덕수궁 붉은 벽돌 전각 앞에서 찍은 단체 사진", "덕수궁에서 (지난 산책)")},
    ),
    "walk-gabo.html": dict(
        no=2, when="3월 둘째 주 · 요일·시간 추후 안내", start="경복궁 광화문", hours="약 2시간",
        lead="갑오개혁의 본산 군국기무처가 있던 수정전에서 을미사변의 현장 건청궁까지, 개혁과 경복궁 수난의 역사를 함께 봅니다.",
        themes=["갑오개혁은 누가, 무엇을 바꾸려 했나",
                "일본군의 경복궁 점령과 개혁의 한계",
                "을미사변과 일제강점기 경복궁의 수난"],
        hero="경복궁 수정전",
        stops=[("광화문", "1894년 일본군이 경복궁을 점령하며 들어온 문. 일제강점기에 헐려 옮겨졌다가 다시 세웠다"),
               ("근정전 앞", "조선총독부 청사가 들어서 궁궐 앞을 가렸던 자리(1995년 철거)"),
               ("수정전", "1894년 군국기무처가 자리 잡고 갑오개혁의 법령을 의결한 곳"),
               ("함화당·집경당", "경복궁 북쪽에 남은 전각. 일제강점기 궁궐 전각이 헐리고 팔려 나간 수난을 살펴본다"),
               ("건청궁", "고종이 궁 안에 지은 궁. 1887년 처음 전등을 켠 곳이자 1895년 을미사변으로 명성황후가 시해된 곳")],
        photos=["경복궁", "함화당·집경당", "건청궁 곤녕합"],
        photo_imgs={0: ("assets/img/walk/walk-2025-gyeongbokgung.jpg", 506, "경복궁 전각 앞에서 해설사의 설명을 듣는 산책 참가자들", "경복궁에서 해설 듣기 (지난 산책)")},
        voice=("궁궐만 밝히던 전기는 조선의 앞날을 밝히지 못했습니다. 민중이 진정 바라는 것을 외면한 채, 보여 주기식 ‘개화’에 불과했습니다.",
               "나라가 위기에 빠졌을 때, 타협과 굴종뿐인 외교 앞에서 우리는 어떤 선택을 해야 하는가?"),
    ),
    "walk-chimryak.html": dict(
        no=5, when="4월 첫째 주 · 요일·시간 추후 안내", start="남산골 한옥마을", hours="약 2시간",
        lead="남산 북쪽 기슭에 남은 통감부와 통감관저, 조선신궁의 터를 따라 일제가 식민 지배를 준비하고 굳혀 간 과정을 봅니다.",
        themes=["일제는 왜 남산 기슭에 자리를 잡았나",
                "통감부에서 총독부까지, 식민 지배는 어떻게 준비되었나",
                "아픈 자리를 기억하고 성찰하는 방법"],
        hero="통감관저 터(기억의 터)",
        stops=[("남산골 한옥마을", "산책을 시작하는 곳. 일본인 거리였던 진고개(충무로) 일대를 내려다본다"),
               ("노기신사 터", "러일전쟁 때의 일본 장군 노기 마레스케를 모신 신사가 있던 자리"),
               ("통감관저 터(기억의 터)", "1910년 8월 22일 강제 병합 조약이 조인된 곳. 지금은 일본군 '위안부' 피해자를 기리는 기억의 터"),
               ("통감부 터", "1906년 이토 히로부미가 초대 통감으로 부임해 대한제국의 내정을 장악한 통감부 자리"),
               ("조선신궁 터", "1925년 남산 중턱에 세운 조선신궁 자리. 지금은 안중근의사기념관과 백범광장이 있다")],
        photos=["통감관저 터 기억의 터", "거꾸로 세운 동상 표석", "조선신궁 터"],
        voice=("남산 조선신궁을 오르던 길은 누군가에게는 출세의 길, 누군가에게는 수치스러움의 길이었습니다. 우리는 이제 분노를 더해 이 길을 걷습니다. 수동적인 ‘국치’가 아닌, 주체적으로 분노하는 ‘침략의 길’로 이름 붙였습니다.",
               "기억하지 못하는 역사는 되풀이됩니다. 부끄러운 역사를 잊지 않고 우리 역사의 주인공이 되어야 합니다."),
    ),
    "walk-jaju.html": dict(
        no=4, when="3월 넷째 주 · 요일·시간 추후 안내", start="금화초등학교", hours="약 2시간",
        lead="임오군란의 현장에서 독립문과 독립관, 서대문형무소역사관까지 민중이 외친 자주와 민권의 길을 걷습니다.",
        themes=["임오군란, 군인과 도시 민중은 왜 일어났나",
                "독립협회와 만민공동회가 외친 자주와 민권",
                "서대문형무소에 갇힌 사람들"],
        hero="독립문",
        stops=[("금화초등학교(청수관 터)", "1880년부터 일본공사관으로 쓰인 청수관 자리. 1882년 임오군란 때 군민이 몰려가 불태웠다"),
               ("독립문·영은문 주초", "1897년 독립협회가 청 사신을 맞던 영은문을 헐고 세운 문. 앞에 영은문 기둥돌이 남아 있다"),
               ("독립관", "모화관을 고쳐 독립협회가 토론회를 열던 곳. 지금 건물은 다시 지은 것"),
               ("3·1독립선언기념탑", "독립공원 안, 3·1운동의 뜻을 기리는 탑"),
               ("서대문형무소역사관", "1908년 경성감옥으로 문을 연 뒤 독립운동가들이 갇혔고, 해방 뒤에는 민주화운동가들이 갇혔던 곳")],
        photos=["독립문", "독립관", "서대문형무소역사관"],
        photo_imgs={0: ("assets/img/walk/walk-2025-dongnimmun.jpg", 506, "지난 산책 참가자들이 독립문 앞에서 찍은 단체 사진", "독립문 앞에서 (지난 산책)")},
    ),
}


def esc(s):
    return escape(s, quote=True)


def map_svg(title, stops):
    """정류점을 위아래로 엇갈려 놓고 부드러운 선으로 잇는 개략도."""
    n = len(stops)
    w, h = 720, 400
    x0, x1 = 80, 640
    xs = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    ys = [150 if i % 2 == 0 else 250 for i in range(n)]
    d = f"M{xs[0]:.0f} {ys[0]}"
    for i in range(1, n):
        mx = (xs[i - 1] + xs[i]) / 2
        d += f" C{mx:.0f} {ys[i-1]} {mx:.0f} {ys[i]} {xs[i]:.0f} {ys[i]}"
    dots, labels = [], []
    for i, (name, _) in enumerate(stops):
        x, y = xs[i], ys[i]
        if i == 0:
            dots.append(f'<circle cx="{x:.0f}" cy="{y}" r="15" fill="#C58B2C"/><text x="{x:.0f}" y="{y+5}" text-anchor="middle" fill="#fff">{i+1}</text>')
        else:
            dots.append(f'<circle cx="{x:.0f}" cy="{y}" r="15" fill="#fff" stroke="#2E7D6B" stroke-width="4"/><text x="{x:.0f}" y="{y+5}" text-anchor="middle" fill="#22604F">{i+1}</text>')
        short = name.split("(")[0]
        parts = short.split("·") if len(short) > 9 and "·" in short else [short]
        ly = y - 34 - 18 * (len(parts) - 1) if i % 2 == 0 else y + 42
        for k, p in enumerate(parts):
            sep = "·" if k < len(parts) - 1 else ""
            labels.append(f'<text x="{x:.0f}" y="{ly + 18*k}" text-anchor="middle">{esc(p + sep)}</text>')
    desc = " → ".join(s[0] for s in stops)
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-labelledby="map-title map-desc">'
            f'<title id="map-title">{esc(title)} 동선 개략도</title><desc id="map-desc">{esc(desc)} 순서로 걷는다.</desc>'
            f'<rect width="{w}" height="{h}" fill="#FBFBF9"/>'
            f'<path d="M40 330 H680" stroke="#E3E6E1" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#2E7D6B" stroke-width="5" stroke-linecap="round"/>'
            f'<g font-family="Pretendard Variable, sans-serif" font-size="13" font-weight="800">{"".join(dots)}</g>'
            f'<g font-family="Gowun Batang, serif" font-size="15" font-weight="700" fill="#1B2A47">{"".join(labels)}</g>'
            f'<text x="680" y="372" text-anchor="end" font-size="12" fill="#586172" font-family="Pretendard Variable, sans-serif">걷는 순서 개략도(축척 없음)</text>'
            '</svg>')


def subnav(current):
    items = ['<li><a href="walk.html">산책 소개</a></li>']
    for f, name in ORDER:
        cur = ' aria-current="page"' if f == current else ""
        items.append(f'<li><a href="{f}"{cur}>{esc(name)}</a></li>')
    return "\n      ".join(items)


def page(fname, c):
    idx = [f for f, _ in ORDER].index(fname)
    name = ORDER[idx][1]
    prev = ORDER[idx - 1] if idx > 0 else None
    nxt = ORDER[idx + 1] if idx < len(ORDER) - 1 else None
    pager = ""
    pager += (f'<a href="{prev[0]}"><span>이전 코스</span><b>{idx}코스 {esc(prev[1])}</b></a>' if prev
              else '<a href="walk.html"><span>처음으로</span><b>산책 소개</b></a>')
    pager += (f'<a href="{nxt[0]}"><span>다음 코스</span><b>{idx+2}코스 {esc(nxt[1])}</b></a>' if nxt
              else '<a href="walk.html#schedule-h"><span>전체 일정</span><b>여섯 코스 일정 보기</b></a>')
    stops_html = "\n          ".join(
        f'<li class="route__stop{" is-now" if i == 0 else ""}"><span class="route__dot">{i+1}</span>'
        f'<span class="route__name">{esc(s)}</span><span class="route__desc">{esc(d)}</span></li>'
        for i, (s, d) in enumerate(c["stops"]))
    themes_html = "\n          ".join(f"<li>{esc(t)}</li>" for t in c["themes"])
    photos = []
    for i, cap in enumerate(c["photos"]):
        img = c.get("photo_imgs", {}).get(i)
        if img:
            src, w, alt, figcap = img
            photos.append(f'<figure style="margin:0"><img class="photo-row__img" src="{src}" width="{w}" height="220" alt="{esc(alt)}" loading="lazy"><figcaption>{esc(figcap)}</figcaption></figure>')
        else:
            photos.append(f'<figure style="margin:0"><div class="ph"><span>사진 자리</span></div><figcaption>{esc(cap)}</figcaption></figure>')
    start_q = quote(c["start"])
    voice_html = ""
    if c.get("voice"):
        q, ask = c["voice"]
        voice_html = (f'<section class="section section--tight" aria-labelledby="voice-h"><div class="container">'
                      f'<h2 id="voice-h" class="visually-hidden">해설사의 시선</h2>'
                      f'<blockquote class="about-quote">“{esc(q)}”<cite>서울근대유적해설사업단, 해설사의 시선</cite></blockquote>'
                      f'<p class="voice-ask">{esc(ask)}</p></div></section>\n  ')
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{esc(name)} — 서울 근대사 산책 | 남북역사문화교류협회 (디자인 시안 T4)</title>
<link rel="icon" href="assets/img/favicon-180.png">
<link rel="stylesheet" href="assets/site.css?v=24">
<script src="assets/site.js?v=7" defer></script>
</head>
<body data-section="walk">
<div id="site-header"></div>
<!-- tools/make_walk_courses.py 로 만든 화면. 고칠 때는 스크립트의 COURSES 를 고친 뒤 다시 만듦 -->

<main id="main">
  <header class="page-head">
    <div class="container">
      <ol class="breadcrumb"><li><a href="index.html">홈</a></li><li><a href="walk.html">서울 근대사 산책</a></li><li aria-current="page">{esc(name)}</li></ol>
      <h1>{esc(name)}</h1>
      <p class="page-head__lead">{esc(c["lead"])}</p>
    </div>
  </header>

  <nav class="subnav" aria-label="서울 근대사 산책 하위 메뉴">
    <div class="container"><ul>
      {subnav(fname)}
    </ul></div>
  </nav>

  <section class="section">
    <div class="container">
      <dl class="facts">
        <div><dt>순서</dt><dd>{c["no"]}코스<small>{esc(c["when"])}</small></dd></div>
        <div><dt>소요 시간</dt><dd>{esc(c["hours"])}</dd></div>
        <div><dt>출발</dt><dd>{esc(c["start"])}</dd></div>
        <div><dt>참가비</dt><dd>5,000원<small>입장료 포함</small></dd></div>
      </dl>
    </div>
  </section>

  <section class="section" style="padding-top:0" aria-labelledby="themes-h">
    <div class="container split">
      <div>
        <h2 id="themes-h" style="font-size:var(--fs-xl);margin-bottom:var(--sp-5)">이 길에서 생각해 볼 것</h2>
        <ol class="themes">
          {themes_html}
        </ol>
      </div>
      <figure class="ph" style="margin:0"><span>사진 자리: {esc(c["hero"])}</span></figure>
    </div>
  </section>

  <section class="section section--paper" aria-labelledby="route-h">
    <div class="container">
      <div class="section-head"><h2 id="route-h">코스와 동선</h2><p>걷는 순서대로 번호를 붙였습니다. <span class="draft-tag">해설 초안 · 실무진 확인 중</span></p></div>
      <div class="split">
        <figure class="map-figure" style="margin:0">
          {map_svg(name, c["stops"])}
          <figcaption><span>개략도이며 실제 거리·방향과 다를 수 있습니다.</span>
            <span class="map-links">출발 장소 {esc(c["start"])}:
              <a href="https://map.kakao.com/?q={start_q}" rel="noopener">카카오맵</a>
              <a href="https://map.naver.com/p/search/{start_q}" rel="noopener">네이버 지도</a></span></figcaption>
        </figure>

        <ol class="route route--v">
          {stops_html}
        </ol>
      </div>
    </div>
  </section>

  {voice_html}<section class="section" aria-labelledby="photos-h">
    <div class="container">
      <div class="section-head"><h2 id="photos-h">장소 사진</h2><p>협회 보유 사진으로 채웁니다.</p></div>
      <div class="photo-row">
        {"".join(photos)}
      </div>
    </div>
  </section>

  <section class="section section--paper section--tight" aria-label="코스 이동">
    <div class="container">
      <nav class="pager-nav" aria-label="이전·다음 코스">
        {pager}
      </nav>
      <div class="btn-row" style="margin-top:var(--sp-5)"><a class="btn btn--primary" href="#">이 코스 신청하기</a><a class="btn btn--line" href="request.html?type=guide">단체로 걷기 문의</a></div>
    </div>
  </section>
</main>

<div id="site-footer"></div>
</body>
</html>
"""


if __name__ == "__main__":
    for fname, c in COURSES.items():
        (ROOT / fname).write_text(page(fname, c), encoding="utf-8")
        print("made", fname)
