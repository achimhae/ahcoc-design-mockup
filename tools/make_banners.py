"""메인 홍보 배너 예시 이미지(SVG)를 만든다.

실제 배너 이미지가 나오기 전까지 자리를 보여 주는 예시다.
PC용 1200x520, 모바일용 720x720 두 가지를 사업마다 만든다.
사용: python tools/make_banners.py   (디자인_시안 폴더에서)
"""
from dataclasses import dataclass
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "img" / "banners"
SERIF = "'Gowun Batang','Noto Serif KR','Nanum Myeongjo','Batang',serif"
SANS = "'Pretendard','Malgun Gothic','Apple SD Gothic Neo',sans-serif"
INK = "#1B2A47"


@dataclass(frozen=True)
class Banner:
    slug: str
    label: str
    title: str
    sub: str
    cta: str
    bg_from: str
    bg_to: str
    accent: str
    stops: tuple[str, ...]


BANNERS = (
    Banner("walk", "2027 봄 · 3월 첫째 주부터 매주 한 코스", "서울 근대사 산책",
           "근대사가 바뀐 자리를 해설사와 함께 걷습니다", "일정과 신청 보기",
           "#DCE7F0", "#F5F8FB", "#2E7D6B",
           ("갑신정변", "갑오개혁", "대한제국", "자주", "반일", "북촌")),
    Banner("lecture", "5월 매주 화요일 저녁 7시 · 수강료 없음", "전쟁사 강좌",
           "외세에 맞선 네 번의 싸움을 저녁 강의로", "강좌 안내 보기",
           "#F1E6D6", "#FBF7F1", "#A9672A",
           ("수당 전쟁", "임진왜란", "신미양요", "갑오농민전쟁")),
    Banner("trip", "6월 10일 ~ 14일 · 4박 5일 · 30명", "고구려 역사기행",
           "고구려의 도읍과 국경 산성을 찾아갑니다", "기행 일정 보기",
           "#D9E9E1", "#F3F8F5", "#2E6B5E",
           ("오녀산성", "백두산", "집안", "안시성", "귀국")),
    Banner("exhibit", "4월 1일 ~ 30일 · 관람 무료", "북녘 문화유산 사진전",
           "남북 공동 조사로 기록한 문화유산을 사진으로 봅니다", "전시 안내 보기",
           "#E6E3EF", "#F7F6FA", "#5B5486",
           ("고구려 고분", "개성 만월대", "평양 대동문", "묘향산")),
)


def route(b: Banner, x0: float, x1: float, y: float, r: int, fs: int) -> str:
    n = len(b.stops)
    step = (x1 - x0) / (n - 1)
    parts = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{b.accent}" stroke-width="4" stroke-linecap="round" opacity="0.55"/>']
    for i, name in enumerate(b.stops):
        cx = x0 + step * i
        fill = "#C58B2C" if i == 0 else "#FFFFFF"
        stroke = "#C58B2C" if i == 0 else b.accent
        parts.append(f'<circle cx="{cx:.1f}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="4"/>')
        parts.append(f'<text x="{cx:.1f}" y="{y + r + fs + 10}" font-family="{SANS}" font-size="{fs}" fill="{INK}" text-anchor="middle">{name}</text>')
    return "\n  ".join(parts)


def scenery(b: Banner, w: int, h: int, top: float) -> str:
    """사업마다 다른 배경 무늬: 산책은 성곽선, 강좌는 책 줄, 기행은 산 능선."""
    if b.slug == "trip":
        return (f'<path d="M0 {h} L0 {top+90} L{w*.18} {top+20} L{w*.32} {top+80} L{w*.5} {top} L{w*.68} {top+70} '
                f'L{w*.84} {top+30} L{w} {top+85} L{w} {h} Z" fill="{b.accent}" opacity="0.10"/>'
                f'<path d="M0 {h} L0 {top+130} L{w*.25} {top+70} L{w*.45} {top+120} L{w*.7} {top+60} L{w} {top+125} L{w} {h} Z" '
                f'fill="{b.accent}" opacity="0.10"/>')
    if b.slug == "lecture":
        lines = "".join(f'<rect x="{w-60-i*46}" y="{top+i*6}" width="30" height="{h-top-i*6}" fill="{b.accent}" opacity="{0.06+i*0.015}"/>' for i in range(6))
        return lines
    wall = " ".join(f"L{x} {top + (0 if (x // 40) % 2 else 18)}" for x in range(0, w + 40, 40))
    return f'<path d="M0 {h} L0 {top} {wall} L{w} {h} Z" fill="{b.accent}" opacity="0.07"/>'


def svg(b: Banner, w: int, h: int) -> str:
    wide = w > h
    pad = 64 if wide else 56
    t_size, l_size, s_size = (62, 22, 26) if wide else (64, 24, 25)
    y_label, y_title, y_sub = (118, 204, 256) if wide else (130, 230, 290)
    cta_y = 296 if wide else 336
    cta_w = 230 if wide else 250
    route_y = 410 if wide else 540
    bg = scenery(b, w, h, 300 if wide else 450)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{b.title}">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{b.bg_from}"/><stop offset="1" stop-color="{b.bg_to}"/></linearGradient></defs>
  <rect width="{w}" height="{h}" fill="url(#g)"/>
  {bg}
  <text x="{pad}" y="{y_label}" font-family="{SANS}" font-size="{l_size}" font-weight="600" fill="{b.accent}">{b.label}</text>
  <text x="{pad}" y="{y_title}" font-family="{SERIF}" font-size="{t_size}" font-weight="700" fill="{INK}">{b.title}</text>
  <text x="{pad}" y="{y_sub}" font-family="{SANS}" font-size="{s_size}" fill="#3A4558">{b.sub}</text>
  <rect x="{pad}" y="{cta_y}" width="{cta_w}" height="54" fill="{b.accent}"/>
  <text x="{pad + cta_w / 2}" y="{cta_y + 35}" font-family="{SANS}" font-size="21" font-weight="700" fill="#FFFFFF" text-anchor="middle">{b.cta}</text>
  {route(b, pad + 14, w - pad - 14, route_y, 13, 18 if wide else 17)}
  <text x="{w - 18}" y="{h - 16}" font-family="{SANS}" font-size="14" fill="#5A6476" text-anchor="end" opacity="0.8">배너 이미지 예시 {w}×{h}</text>
</svg>
'''


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for b in BANNERS:
        (OUT / f"{b.slug}-pc.svg").write_text(svg(b, 1200, 520), encoding="utf-8")
        (OUT / f"{b.slug}-m.svg").write_text(svg(b, 720, 720), encoding="utf-8")
    print(f"{len(BANNERS) * 2} files -> {OUT}")


if __name__ == "__main__":
    main()
