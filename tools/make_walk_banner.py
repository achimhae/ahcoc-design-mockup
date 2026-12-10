"""서울 근대사 산책 메인 배너(PC 1200x520, 모바일 720x720)를 협회 홍보물을 바탕으로 만든다.

홍보물 위쪽 그림(궁궐, 독립문, 태극기를 든 사람들, 남산)을 종이 바탕에서 떼어 내
한지 느낌 바탕 위에 다시 놓고, 제목과 일정을 새로 쓴다.
사용: python tools/make_walk_banner.py <홍보물 이미지 경로>   (디자인_시안 폴더에서)
"""
from __future__ import annotations

import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(__file__).resolve().parent.parent / "assets" / "img" / "banners"
USER_FONTS = Path.home() / "AppData/Local/Microsoft/Windows/Fonts"
FONT_TITLE = USER_FONTS / "GmarketSansBold.otf"
FONT_HEAD = USER_FONTS / "GmarketSansMedium.otf"
FONT_BODY = USER_FONTS / "Pretendard-SemiBold.otf"
FONT_NOTE = USER_FONTS / "Pretendard-Regular.otf"

PAPER = (236, 234, 229)
BROWN = (52, 38, 30)
RED = (190, 52, 40)
GRAY = (84, 78, 72)

# 홍보물(860x1100) 안의 그림 띠와, 그 안에 겹쳐 있는 소개 글 자리
ART_BOX = (0, 146, 860, 356)
TEXT_IN_ART = (270, 160, 790, 230)
TITLE_REST = (190, 146, 720, 166)
TITLE_LINE = ("새로운 ", "시선", "으로 바라보는")
TITLE = "서울 근대사 산책"
WHEN = "10월 15일 ~ 25일 · 여섯 개의 길"
NOTE = "서울근대유적해설사와 함께 걷는 역사 산책"


def paper(w: int, h: int, seed: int = 7) -> Image.Image:
    """옅은 섬유 결이 있는 한지 바탕."""
    rnd = random.Random(seed)
    base = Image.new("RGB", (w, h), PAPER)
    fib = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(fib)
    for _ in range(w * h // 260):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        dx, dy = rnd.uniform(-14, 14), rnd.uniform(-6, 6)
        d.line((x, y, x + dx, y + dy), fill=rnd.randint(18, 46), width=1)
    fib = fib.filter(ImageFilter.GaussianBlur(0.6))
    shade = Image.new("RGB", (w, h), (205, 200, 190))
    return Image.composite(shade, base, fib)


def cut_art(poster: Image.Image) -> Image.Image:
    """그림 띠를 잘라 종이색 부분을 투명하게 만든다."""
    art = poster.crop(ART_BOX).convert("RGBA")
    px = art.load()
    w, h = art.size
    tx0, ty0 = TEXT_IN_ART[0] - ART_BOX[0], TEXT_IN_ART[1] - ART_BOX[1]
    tx1, ty1 = TEXT_IN_ART[2] - ART_BOX[0], TEXT_IN_ART[3] - ART_BOX[1]
    rx0, ry0 = TITLE_REST[0] - ART_BOX[0], TITLE_REST[1] - ART_BOX[1]
    rx1, ry1 = TITLE_REST[2] - ART_BOX[0], TITLE_REST[3] - ART_BOX[1]
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            dist = abs(r - PAPER[0]) + abs(g - PAPER[1]) + abs(b - PAPER[2])
            in_text = (tx0 <= x < tx1 and ty0 <= y < ty1) or (rx0 <= x < rx1 and ry0 <= y < ry1)
            if in_text or dist < 34:
                px[x, y] = (r, g, b, 0)
            elif dist < 60:
                px[x, y] = (r, g, b, int(255 * (dist - 34) / 26))
    return art


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size)


def draw_center(d: ImageDraw.ImageDraw, cx: float, y: float, parts, size: int, path: Path) -> None:
    f = font(path, size)
    widths = [d.textlength(t, font=f) for t, _ in parts]
    x = cx - sum(widths) / 2
    for (t, color), wd in zip(parts, widths):
        d.text((x, y), t, font=f, fill=color)
        x += wd


def compose(art: Image.Image, w: int, h: int, art_crop: tuple[int, int, int, int], art_h: int, sizes: dict) -> Image.Image:
    img = paper(w, h)
    piece = art.crop(art_crop)
    scale = art_h / piece.height
    piece = piece.resize((round(piece.width * scale), art_h), Image.LANCZOS)
    img.paste(piece, ((w - piece.width) // 2, h - art_h), piece)
    d = ImageDraw.Draw(img)
    cx = w / 2
    line = [(TITLE_LINE[0], BROWN), (TITLE_LINE[1], RED), (TITLE_LINE[2], BROWN)]
    draw_center(d, cx, sizes["y_head"], line, sizes["head"], FONT_HEAD)
    draw_center(d, cx, sizes["y_title"], [(TITLE, BROWN)], sizes["title"], FONT_TITLE)
    draw_center(d, cx, sizes["y_when"], [(WHEN, RED)], sizes["when"], FONT_BODY)
    draw_center(d, cx, sizes["y_note"], [(NOTE, GRAY)], sizes["note"], FONT_NOTE)
    mark = f"배너 이미지 예시 {w}×{h}"
    fm = font(FONT_NOTE, 14)
    d.text((w - 18 - d.textlength(mark, font=fm), 14), mark, font=fm, fill=(120, 114, 106))
    return img.convert("RGB")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("사용: python tools/make_walk_banner.py <홍보물 이미지 경로>")
    poster = Image.open(sys.argv[1]).convert("RGB")
    if poster.size != (860, 1100):
        sys.exit(f"홍보물 크기가 예상과 다름: {poster.size}")
    art = cut_art(poster)
    OUT.mkdir(parents=True, exist_ok=True)
    full = (0, 0, art.width, art.height)
    pc = compose(art, 1200, 520, full, round(1200 * art.height / art.width),
                 {"y_head": 22, "head": 30, "y_title": 62, "title": 76,
                  "y_when": 154, "when": 24, "y_note": 190, "note": 19})
    pc.save(OUT / "walk-pc.jpg", quality=86, optimize=True, progressive=True)
    m = compose(art, 720, 720, (0, 0, 440, art.height), round(720 * art.height / 440),
                {"y_head": 70, "head": 34, "y_title": 120, "title": 76,
                 "y_when": 228, "when": 27, "y_note": 272, "note": 21})
    m.save(OUT / "walk-m.jpg", quality=86, optimize=True, progressive=True)
    print("walk-pc.jpg, walk-m.jpg ->", OUT)


if __name__ == "__main__":
    main()
