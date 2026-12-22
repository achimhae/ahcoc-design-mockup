/* 역문협 홈페이지 디자인 시안 — 공통 헤더·푸터와 화면 동작
   시안은 빌드 없이 파일로 열어 보므로 공통 영역을 스크립트로 넣음.
   실제 구축 시에는 WordPress 블록 테마의 header/footer 파트로 옮김. */
(function () {
  "use strict";

  // 색상 비교안(color-a/ 등 하위 폴더)에서도 같은 파일을 쓰도록, 이 스크립트 위치를 기준으로 경로를 만듦
  var SCRIPT = document.currentScript;
  var BASE = SCRIPT ? SCRIPT.src.replace(/assets\/site\.js(\?.*)?$/, "") : "";

  var NAV = [
    { label: "역문협 소개", href: "about.html", key: "about", sub: [
      ["남북역사문화교류협회 소개", "about.html"], ["이사장 인사말", "#"], ["창립선언문", "#"],
      ["역문협 사람들", "#"], ["찾아오시는 길", "location.html"] ] },
    { label: "사업소개(2027)", href: "lecture-war.html", key: "program", sub: [
      ["단체 프로그램 안내", "programs.html"], ["전쟁사 강좌(상반기)", "lecture-war.html"], ["백제사 강좌(하반기)", "lecture-baekje.html"],
      ["서울근대사 산책", "walk.html"], ["고구려역사기행", "trip-goguryeo.html"],
      ["갑오농민전쟁 기행", "trip-donghak.html"], ["강화역사기행", "trip-ganghwa.html"] ] },
    { label: "서울 근대사 산책", href: "walk.html", key: "walk", sub: [
      ["산책 소개", "walk.html"], ["갑신정변의 길", "walk-gapsin.html"], ["갑오개혁의 길", "walk-gabo.html"],
      ["대한제국의 길", "walk-daehan.html"], ["민중이 외친 자주의 길", "walk-jaju.html"], ["침략의 길", "walk-chimryak.html"], ["북촌 사람들 이야기", "walk-bukchon.html"] ] },
    { label: "기행 해설사 양성", href: "guide-training.html", key: "guide", sub: [
      ["해설사 양성과정 안내", "guide-training.html"], ["근대사 산책 해설사", "#"],
      ["항쟁사 기행 해설사", "#"], ["문화사 기행 해설사", "#"] ] },
    { label: "역사 돋보기", href: "index.html#col-lens", sub: [
      ["조선500년(민플러스 연재)", "https://www.minplusnews.com/news/articleList.html?sc_sub_section_code=S2N108&view_type=sm"],
      ["과학문화사(민플러스 연재)", "https://www.minplusnews.com/news/articleList.html?sc_sub_section_code=S2N113&view_type=sm"] ] },
    { label: "커뮤니티", href: "news.html", key: "community", sub: [
      ["공지사항", "#"], ["활동소식", "news.html"], ["지역활동", "#"], ["문의사항", "request.html"] ] },
    { label: "공고", href: "notice.html", key: "notice" }
  ];

  /* 기존 홈페이지 로고 그대로 사용(ahcoc.org/wp-content/uploads/2020/10/463logo.png) */
  var LOGO =
    '<img class="brand__logo" src="' + BASE + 'assets/img/logo-463.png" width="231" height="34" alt="남북역사문화교류협회">';

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]; }); }

  function buildNav(current) {
    return NAV.map(function (item) {
      var isCur = item.key && item.key === current;
      var sub = item.sub ? '<ul class="gnb__sub">' + item.sub.map(function (s) {
        var pending = s[1] === "#";
        var ext = /^https?:/.test(s[1]);
        return '<li><a href="' + esc(s[1]) + '"' + (ext ? ' rel="noopener"' : "") + (pending ? ' class="is-pending" title="시안에서 만들지 않은 화면"' : "") + ">" + esc(s[0]) + "</a></li>";
      }).join("") + "</ul>" : "";
      return '<li class="gnb__item"><a class="gnb__link" href="' + item.href + '"' + (isCur ? ' aria-current="page"' : "") + ">" + esc(item.label) + "</a>" + sub + "</li>";
    }).join("");
  }

  function header(current) {
    return '<a class="skip-link" href="#main">본문 바로가기</a>' +
      '<div class="draft-ribbon">디자인 시안입니다. 사진은 협회 보유 사진으로, 「추후 안내」 항목은 확정 내용으로 바뀝니다. <a href="index.html">메인</a> · <a href="design-system.html">디자인 기준·화면 목록</a> · <a href="' + BASE + 'colors.html">색상 비교안</a></div>' +
      '<header class="site-header"><div class="container site-header__inner">' +
      '<a class="brand" href="index.html">' + LOGO + '</a>' +
      '<nav class="gnb" aria-label="주 메뉴"><ul class="gnb__list" id="gnb-list">' + buildNav(current) + "</ul>" +
      '<button class="header-search" type="button" aria-label="사이트 검색"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></button>' +
      '<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="gnb-list"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><span>메뉴</span></button>' +
      "</nav></div></header>";
  }

  function footer() {
    return '<footer class="site-footer"><div class="container">' +
      '<div class="footer-grid">' +
      '<div><p class="footer-brand"><img class="footer-brand__mark" src="' + BASE + 'assets/img/favicon-180.png" width="36" height="36" alt="">남북역사문화교류협회</p>' +
      '<dl class="footer-info">' +
      "<dt>주소</dt><dd>(03131) 서울 종로구 율곡로6길 36(운니동 65-1) 월드오피스텔 206호</dd>" +
      '<dt>전화</dt><dd><a href="tel:0220882026">02-2088-2026</a> · 팩스 02-2088-2029</dd>' +
      '<dt>이메일</dt><dd><a href="mailto:ahcoc2018@gmail.com">ahcoc2018@gmail.com</a></dd>' +
      "<dt>후원 계좌</dt><dd>우리은행 1005-903-528782 남북역사문화교류협회</dd>" +
      "</dl></div>" +
      '<div><h2>바로가기</h2><ul class="footer-links">' +
      '<li><a href="notice.html">공고(결산서류·기부금 활용실적)</a></li>' +
      '<li><a href="request.html">해설사 파견·교육 문의</a></li>' +
      '<li><a href="location.html">찾아오시는 길</a></li>' +
      '<li><a href="#">개인정보 처리방침</a></li></ul></div>' +
      '<div><h2>역문협 채널</h2><ul class="footer-links">' +
      '<li><a href="https://blog.naver.com/ahcoc2018" rel="noopener">블로그(자료실·소식지 「우리역사산책」)</a></li>' +
      '<li><a href="https://www.youtube.com/@ahcoc/videos" rel="noopener">역문협 TV(유튜브)</a></li>' +
      '<li><a href="https://www.facebook.com/foronecorea/" rel="noopener">페이스북</a></li>' +
      '<li><a href="https://www.instagram.com/foronecorea/" rel="noopener">인스타그램</a></li></ul></div>' +
      "</div>" +
      '<div class="footer-bottom"><span>© 남북역사문화교류협회</span><span>사단법인 남북역사문화교류협회</span></div>' +
      "</div></footer>";
  }

  function initNavToggle() {
    var hdr = document.querySelector(".site-header");
    var btn = document.querySelector(".nav-toggle");
    if (!hdr || !btn) return;
    btn.addEventListener("click", function () {
      var open = hdr.classList.toggle("is-open");
      document.body.classList.toggle("nav-open", open);
      btn.setAttribute("aria-expanded", String(open));
      btn.querySelector("span").textContent = open ? "닫기" : "메뉴";
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && hdr.classList.contains("is-open")) { btn.click(); btn.focus(); }
    });
  }

  /* 메인 집중 홍보: 탭 전환(자동 넘김 없음 — 사용자가 고름) */
  function initPromoTabs() {
    var tabs = Array.prototype.slice.call(document.querySelectorAll('.promo-tabs [role="tab"]'));
    if (!tabs.length) return;
    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { select(t); });
      t.addEventListener("keydown", function (e) {
        var n = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (!n) return;
        var next = tabs[(i + n + tabs.length) % tabs.length];
        select(next); next.focus();
      });
    });
  }

  /* 문의 양식: 시안이므로 전송하지 않고 결과 화면만 보여줌 */
  function initRequestForm() {
    var form = document.getElementById("request-form");
    if (!form) return;
    var params = new URLSearchParams(location.search);
    var type = params.get("type");
    if (type) {
      var radio = form.querySelector('input[name="type"][value="' + CSS.escape(type) + '"]');
      if (radio) radio.checked = true;
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var status = document.getElementById("form-status");
      if (!form.checkValidity()) { form.reportValidity(); return; }
      status.hidden = false;
      status.textContent = "문의가 접수되었습니다. 담당자가 확인한 뒤 남겨 주신 연락처로 답변드립니다. (시안 화면이라 실제로 전송되지 않았습니다.)";
      status.focus();
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    var current = document.body.getAttribute("data-section") || "";
    var h = document.getElementById("site-header");
    var f = document.getElementById("site-footer");
    if (h) h.outerHTML = header(current);
    if (f) f.outerHTML = footer();
    initNavToggle();
    initPromoTabs();
    initRequestForm();
  });
})();
