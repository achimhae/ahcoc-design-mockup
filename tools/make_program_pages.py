"""일정이 확정되지 않은 2027 사업 화면(백제사 강좌, 갑오농민전쟁 기행, 강화역사기행)과 찾아오시는 길을 만든다.

- 확정되지 않은 일정·비용·인원은 「추후 안내」로 둠(수행계획서 결정).
- 강의 주제·답사지는 Claude 초안이며 실무진 확인 뒤 확정(화면에 '초안' 표시).
사용: python tools/make_program_pages.py   (디자인_시안 폴더에서). 만든 뒤 tools/build_colors.py 를 다시 돌림.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
TBD = '<span class="pending">추후 안내</span>'

PROGRAM_NAV = [
    ("programs.html", "단체 프로그램 안내"), ("lecture-war.html", "전쟁사 강좌"), ("lecture-baekje.html", "백제사 강좌"),
    ("walk.html", "서울근대사 산책"), ("trip-goguryeo.html", "고구려역사기행"),
    ("trip-donghak.html", "갑오농민전쟁 기행"), ("trip-ganghwa.html", "강화역사기행"),
]
ABOUT_NAV = [
    ("about.html", "남북역사문화교류협회 소개"), ("#", "이사장 인사말"), ("#", "창립선언문"),
    ("#", "역문협 사람들"), ("location.html", "찾아오시는 길"),
]


def esc(s):
    return escape(s, quote=True)


def head(title, section):
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{esc(title)} | 남북역사문화교류협회 (디자인 시안)</title>
<link rel="icon" href="assets/img/favicon-180.png">
<link rel="stylesheet" href="assets/site.css?v=23">
<script src="assets/site.js?v=6" defer></script>
</head>
<body data-section="{section}">
<div id="site-header"></div>
<!-- tools/make_program_pages.py 로 만든 화면 -->
"""


FOOT = """
<div id="site-footer"></div>
</body>
</html>
"""


def subnav(nav, current, label):
    lis = "".join(f'<li><a href="{h}"{' aria-current="page"' if h == current else ""}>{esc(n)}</a></li>' for h, n in nav)
    return f'<nav class="subnav" aria-label="{label}"><div class="container"><ul>{lis}</ul></div></nav>'


def pagehead(crumbs, h1, lead):
    cr = "".join(f'<li><a href="{h}">{esc(n)}</a></li>' for h, n in crumbs)
    return (f'<header class="page-head"><div class="container"><ol class="breadcrumb"><li><a href="index.html">홈</a></li>{cr}'
            f'<li aria-current="page">{esc(h1)}</li></ol><h1>{esc(h1)}</h1><p class="page-head__lead">{esc(lead)}</p></div></header>')


def facts(rows):
    return '<section class="section"><div class="container"><dl class="facts">' + "".join(
        f"<div><dt>{esc(k)}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl></div></section>"


def upcoming_box(kind, apply_label):
    return f"""<section class="section section--paper" aria-labelledby="apply-h">
    <div class="container split">
      <div class="notice-box" style="background:var(--white)">
        <h2 id="apply-h" style="font-size:var(--fs-lg);margin-bottom:var(--sp-4)">참가 안내</h2>
        <dl>
          <dt>신청</dt><dd>{TBD} — 일정이 확정되면 이 화면과 메인 배너로 알립니다.</dd>
          <dt>비용</dt><dd>{TBD}</dd>
          <dt>문의</dt><dd><a href="tel:0220882026">02-2088-2026</a> · <a href="mailto:ahcoc2018@gmail.com">ahcoc2018@gmail.com</a></dd>
        </dl>
        <div class="btn-row" style="margin-top:var(--sp-5)"><span class="btn btn--line" aria-disabled="true" style="opacity:.55;cursor:default">{esc(apply_label)} (확정 후 열림)</span></div>
      </div>
      <aside>
        <h2 style="font-size:var(--fs-lg)">단체로 {kind}을 원하시면</h2>
        <p style="margin-top:var(--sp-3);color:var(--muted)">단체 일정에 맞춰 따로 진행할 수 있습니다. 문의 양식에 희망 일정과 인원을 남겨 주세요.</p>
        <a class="link-more" href="request.html?type={'lecture' if kind == '강좌' else 'guide'}" style="display:inline-block;margin-top:var(--sp-4)">단체 {kind} 문의</a>
      </aside>
    </div>
  </section>"""


def route_section(title, sub, stops, anchor):
    lis = "".join(
        f'<li class="route__stop" id="{anchor}-{i+1}"><span class="route__dot">{i+1}</span>'
        + (f'<span class="route__when">{esc(w)}</span>' if w else "")
        + f'<span class="route__name">{esc(n)}</span><span class="route__desc">{esc(d)}</span></li>'
        for i, (w, n, d) in enumerate(stops))
    return f"""<section class="section" style="padding-top:0" aria-labelledby="{anchor}-h">
    <div class="container">
      <div class="section-head"><h2 id="{anchor}-h">{esc(title)}</h2><p>{esc(sub)} <span class="draft-tag">초안 · 실무진 확인 중</span></p></div>
      <ol class="route route--v route--cols">{lis}</ol>
    </div>
  </section>"""


def baekje():
    stops = [("1강", "한성 백제 — 한강 유역에서 일어선 나라", "풍납토성·몽촌토성과 석촌동 고분으로 본 초기 백제"),
             ("2강", "웅진 시대 — 위기를 딛고 다시 일어서다", "고구려에 한성을 잃은 뒤 공주 공산성과 무령왕릉"),
             ("3강", "사비 시대 — 백제 문화의 절정", "부여 정림사지, 익산 미륵사지와 금동대향로"),
             ("4강", "백제의 멸망과 부흥운동", "660년 사비성 함락과 백강 전투까지 이어진 부흥운동")]
    body = (pagehead([("lecture-war.html", "사업소개(2027)")], "백제사 강좌",
                     "하반기 시민 강좌. 한성에서 웅진, 사비까지 백제 700년을 네 번의 강의로 살펴봅니다.")
            + subnav(PROGRAM_NAV, "lecture-baekje.html", "사업소개 하위 메뉴")
            + facts([("기간", f"2027년 10월 무렵<small>전 4강</small>"), ("시간", TBD), ("수강료", TBD), ("장소", TBD)])
            + route_section("강의 주제", "회차별 제목은 강사와 협의해 확정합니다.", stops, "session")
            + upcoming_box("강좌", "강좌 신청서 작성하기"))
    return head("백제사 강좌", "program") + '<main id="main">' + body + "</main>" + FOOT


def donghak():
    stops = [("1894년 1월", "정읍 고부 — 만석보 터·말목장터", "군수 조병갑의 수탈에 맞서 고부 농민이 처음 일어선 곳"),
             ("1894년 3월", "고창 무장기포지", "전봉준이 포고문을 내걸고 농민군이 전면 봉기한 곳"),
             ("1894년 4월", "정읍 황토현 전적지", "농민군이 관군을 크게 이긴 첫 싸움터. 동학농민혁명기념관"),
             ("1894년 4~5월", "전주 풍남문(전주성)", "농민군이 전주성에 들어가고 전주화약을 맺어 집강소를 연 곳"),
             ("1894년 12월", "장흥 석대들", "농민군의 마지막 큰 싸움터")]
    body = (pagehead([("lecture-war.html", "사업소개(2027)")], "갑오농민전쟁 기행",
                     "고부 봉기에서 장흥 석대들까지, 1894년 반봉건·반외세를 외친 농민군의 길을 따라 걷습니다.")
            + subnav(PROGRAM_NAV, "trip-donghak.html", "사업소개 하위 메뉴")
            + facts([("일정", TBD), ("기간", TBD), ("인원", TBD), ("참가비", TBD)])
            + route_section("답사지", "농민군이 움직인 순서대로 놓았습니다. 실제 이동 순서는 일정 확정 때 정합니다.", stops, "stop")
            + upcoming_box("기행", "기행 신청하기"))
    return head("갑오농민전쟁 기행", "program") + '<main id="main">' + body + "</main>" + FOOT


def ganghwa():
    stops = [("", "강화 고인돌(부근리 지석묘)", "고조선 시대의 탁자식 고인돌. 세계유산 강화 고인돌 유적"),
             ("", "고려궁지", "몽골의 침략에 맞서 고려가 39년 동안 도읍을 옮겨 온 강도의 궁궐 터"),
             ("", "고려 왕릉(석릉·가릉·곤릉)", "강도 시기의 왕과 왕비가 묻힌 무덤"),
             ("", "초지진", "1871년 신미양요 때 미군이 처음 상륙한 곳"),
             ("", "덕진진", "미군 함대와 포격을 주고받은 진지"),
             ("", "광성보", "어재연 장군과 조선군이 끝까지 싸운 신미양요 최대의 격전지")]
    body = (pagehead([("lecture-war.html", "사업소개(2027)")], "강화역사기행",
                     "고인돌에서 고려의 강도, 신미양요의 광성보까지. 섬 전체가 우리 역사의 박물관인 강화를 하루에 걷습니다.")
            + subnav(PROGRAM_NAV, "trip-ganghwa.html", "사업소개 하위 메뉴")
            + facts([("일정", TBD), ("기간", "하루<small>당일 기행</small>"), ("인원", TBD), ("참가비", TBD)])
            + route_section("답사지", "신미양요 현장(초지진·덕진진·광성보)을 중심으로 고인돌과 고려 유적을 함께 봅니다.", stops, "stop")
            + '<section class="section" style="padding-top:0"><div class="container"><figure class="ph ph--wide" style="margin:0;max-width:720px"><span>웹 포스터 자리(확정 후 게시)</span></figure></div></section>'
            + upcoming_box("기행", "기행 신청하기"))
    return head("강화역사기행", "program") + '<main id="main">' + body + "</main>" + FOOT


def location():
    addr = "서울 종로구 율곡로6길 36"
    q = "%EC%84%9C%EC%9A%B8%20%EC%A2%85%EB%A1%9C%EA%B5%AC%20%EC%9C%A8%EA%B3%A1%EB%A1%9C6%EA%B8%B8%2036"
    body = (pagehead([("about.html", "역문협 소개")], "찾아오시는 길", "종로구 운니동, 운현궁 남쪽 월드오피스텔 206호입니다.")
            + subnav(ABOUT_NAV, "location.html", "역문협 소개 하위 메뉴")
            + f"""<section class="section"><div class="container split">
      <figure class="map-figure" style="margin:0">
        <div class="ph ph--wide" style="border:0"><span>지도 자리(카카오맵 지도 퍼가기로 넣음)</span></div>
        <figcaption><span>(03131) {addr}(운니동 65-1) 월드오피스텔 206호</span>
          <span class="map-links"><a href="https://map.kakao.com/?q={q}" rel="noopener">카카오맵</a>
          <a href="https://map.naver.com/p/search/{q}" rel="noopener">네이버 지도</a></span></figcaption>
      </figure>
      <div class="notice-box" style="background:var(--white)">
        <h2 style="font-size:var(--fs-lg);margin-bottom:var(--sp-4)">연락처</h2>
        <dl>
          <dt>주소</dt><dd>(03131) {addr}(운니동 65-1) 월드오피스텔 206호</dd>
          <dt>전화</dt><dd><a href="tel:0220882026">02-2088-2026</a></dd>
          <dt>팩스</dt><dd>02-2088-2029</dd>
          <dt>이메일</dt><dd><a href="mailto:ahcoc2018@gmail.com">ahcoc2018@gmail.com</a></dd>
        </dl>
      </div>
    </div></section>
    <section class="section section--paper"><div class="container">
      <div class="section-head"><h2>오시는 방법</h2><p>주차 공간이 없으니 대중교통을 이용해 주세요.</p></div>
      <ul class="prog-cards">
        <li><h3>지하철</h3><p>3호선 안국역에서 운현궁 쪽으로 걸어서 5분 안팎. 1·3·5호선 종로3가역에서도 걸어올 수 있습니다. <span class="draft-tag">출구 번호 확인 중</span></p></li>
        <li><h3>버스</h3><p>운현궁·낙원상가 정류장 이용. 노선 번호는 <span class="pending">추후 안내</span></p></li>
        <li><h3>방문 전 연락</h3><p>상근 인원이 적어 자리를 비울 때가 있습니다. 방문 전에 전화로 알려 주세요.</p></li>
      </ul>
    </div></section>""")
    return head("찾아오시는 길", "about") + '<main id="main">' + body + "</main>" + FOOT


if __name__ == "__main__":
    for name, fn in [("lecture-baekje.html", baekje), ("trip-donghak.html", donghak),
                     ("trip-ganghwa.html", ganghwa), ("location.html", location)]:
        (ROOT / name).write_text(fn(), encoding="utf-8")
        print("made", name)
