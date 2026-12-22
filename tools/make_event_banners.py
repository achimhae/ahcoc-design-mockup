"""전쟁사 강좌·고구려 역사기행 메인 배너(PC 1200x520, 모바일 720x720)를 협회 사진으로 만든다.

- 전쟁사 강좌: 2023 고구려 역사기행에서 찍은 백암성(연주성) 성벽 사진. 고구려가 당군에 맞선 요동의 산성으로
  1강 「고구려의 수·당 전쟁」과 이어짐. 문구 구성은 2023 「우리 민족 전쟁사 이야기」 홍보물을 참고.
- 고구려 역사기행: 같은 기행의 집안 장군총 사진. 문구는 2023 「만주 고구려 역사기행」 웹포스터와 2027 개편안 일정.
- 함께 페이지 본문용 사진(오녀산 단체 사진, 장군총 단체 사진, 백암성 성벽)을 줄여 저장한다.
사용(디자인_시안 폴더에서, Windows): python tools/make_event_banners.py <2023_고구려역사기행/사진 폴더>
배너 안에는 버튼 모양을 넣지 않는다(배너 전체가 행사 페이지 링크). 중요한 글자는 가장자리에서 40px 이상 안쪽.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except ImportError:
    pass

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "banners"
TRIP = ROOT / "assets" / "img" / "trip"
USER_FONTS = Path.home() / "AppData/Local/Microsoft/Windows/Fonts"
F_TITLE = USER_FONTS / "GmarketSansBold.otf"
F_HEAD = USER_FONTS / "GmarketSansMedium.otf"
F_BODY = USER_FONTS / "Pretendard-SemiBold.otf"
F_NOTE = USER_FONTS / "Pretendard-Regular.otf"

WHITE = (255, 255, 255)
OCHRE = (236, 188, 92)
RED = (226, 72, 58)
INK = (18, 28, 48)

# 2023_고구려역사기행/사진 안의 파일 순번(이름순 정렬 기준)
IDX_BAEKAM = 1255      # 백암성 성벽과 태자하
IDX_JANGGUN = 500      # 집안 장군총
IDX_GROUP_ONYEO = 285  # 오녀산 앞 「만주 고구려 역사기행」 펼침막 단체 사진
IDX_GROUP_JANGGUN = 498  # 장군총 앞 단체 사진


def font(p: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(p), size)


def load(folder: Path, idx: int) -> Image.Image:
    files = sorted(f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".png", ".heic")))
    return ImageOps.exif_transpose(Image.open(folder / files[idx])).convert("RGB")


def cover(im: Image.Image, w: int, h: int, fx: float = 0.5, fy: float = 0.5) -> Image.Image:
    """비율을 지키며 w x h를 꽉 채우도록 자른다. fx, fy는 남길 위치(0=왼쪽/위, 1=오른쪽/아래)."""
    s = max(w / im.width, h / im.height)
    r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((r.width - w) * fx)
    y = round((r.height - h) * fy)
    return r.crop((x, y, x + w, y + h))


def shade(im: Image.Image, direction: str, strong: float, weak: float) -> Image.Image:
    """글자 쪽을 어둡게 하는 그라데이션. direction: 'left' 또는 'bottom'."""
    w, h = im.size
    g = Image.new("L", (w, h))
    px = g.load()
    for i in range(w if direction == "left" else h):
        t = i / ((w if direction == "left" else h) - 1)
        if direction == "left":
            a = strong + (weak - strong) * min(1, t / 0.72)
            for y in range(h):
                px[i, y] = int(255 * a)
        else:
            a = weak + (strong - weak) * max(0, (t - 0.25) / 0.75)
            for x in range(w):
                px[x, i] = int(255 * a)
    layer = Image.new("RGB", (w, h), INK)
    return Image.composite(layer, im, g)


def chips(d: ImageDraw.ImageDraw, x: int, y: int, items: list[str], f, gap: int = 10, max_x: int | None = None) -> int:
    """작은 글자 띠(순서 표시용, 버튼 모양 아님). 반환값은 다음 줄 y."""
    h = f.size + 16
    for it in items:
        tw = d.textlength(it, font=f)
        if max_x and x + tw + 24 > max_x:
            x, y = chips.start_x, y + h + 8
        d.rounded_rectangle((x, y, x + tw + 24, y + h), radius=h // 2, outline=(255, 255, 255, 170), width=2)
        d.text((x + 12, y + 7), it, font=f, fill=WHITE)
        x += tw + 24 + gap
    return y + h


def credit(d, w, h, text, f):
    tw = d.textlength(text, font=f)
    d.text((w - 24 - tw, h - 22 - f.size), text, font=f, fill=(255, 255, 255, 200))


def lecture(src: Path):
    base = load(src, IDX_BAEKAM)
    base = ImageEnhance.Color(base).enhance(0.85)
    # PC
    im = shade(cover(base, 1200, 520, 0.55, 0.62), "left", 0.86, 0.12).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((64, 62), "2027 상반기 · 만져지듯, 다가서는 역문협 역사강좌", font=font(F_BODY, 22), fill=OCHRE)
    d.text((60, 104), "우리 민족", font=font(F_TITLE, 46), fill=WHITE)
    d.text((60, 158), "전쟁사 강좌", font=font(F_TITLE, 78), fill=WHITE)
    d.text((64, 262), "외세에 맞서 나라를 지킨 네 번의 싸움", font=font(F_HEAD, 28), fill=WHITE)
    d.text((64, 306), "5월 4일부터 매주 화요일 저녁 7시 · 수강료 없음", font=font(F_BODY, 22), fill=(230, 234, 240))
    chips.start_x = 64
    chips(d, 64, 384, ["1강 고구려의 수·당 전쟁", "2강 임진왜란", "3강 신미양요", "4강 갑오농민전쟁"], font(F_BODY, 19))
    credit(d, 1200, 520, "사진: 백암성 — 고구려가 당군에 맞선 요동의 산성(2023 역문협 기행)", font(F_NOTE, 15))
    im.convert("RGB").save(OUT / "lecture-pc.jpg", quality=86, optimize=True)
    # 모바일
    im = shade(cover(base, 720, 720, 0.6, 0.5), "bottom", 0.9, 0.15).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((48, 300), "2027 상반기 역문협 역사강좌", font=font(F_BODY, 24), fill=OCHRE)
    d.text((44, 342), "우리 민족", font=font(F_TITLE, 44), fill=WHITE)
    d.text((44, 396), "전쟁사 강좌", font=font(F_TITLE, 76), fill=WHITE)
    d.text((48, 494), "외세에 맞선 네 번의 싸움", font=font(F_HEAD, 30), fill=WHITE)
    d.text((48, 540), "5월 매주 화요일 저녁 7시 · 수강료 없음", font=font(F_BODY, 24), fill=(230, 234, 240))
    chips.start_x = 48
    chips(d, 48, 590, ["수·당 전쟁", "임진왜란", "신미양요", "갑오농민전쟁"], font(F_BODY, 20))
    credit(d, 720, 720, "사진: 백암성(2023 역문협 기행)", font(F_NOTE, 15))
    im.convert("RGB").save(OUT / "lecture-m.jpg", quality=86, optimize=True)


def trip(src: Path):
    base = load(src, IDX_JANGGUN)
    # PC: 장군총이 오른쪽에 오도록
    im = shade(cover(base, 1200, 520, 0.85, 0.42), "left", 0.82, 0.0).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((64, 62), "2027 역문협 역사기행 · 만주 고구려 유적 답사", font=font(F_BODY, 22), fill=OCHRE)
    d.text((60, 108), "고구려", font=font(F_TITLE, 56), fill=WHITE)
    d.text((60, 172), "역사기행", font=font(F_TITLE, 78), fill=WHITE)
    d.text((64, 276), "요동벌의 수·당 전적지와 옛 도읍을 걷다", font=font(F_HEAD, 28), fill=WHITE)
    d.text((64, 320), "6월 10일 ~ 14일 (4박 5일) · 30명 · 5월 중순 접수 마감", font=font(F_BODY, 22), fill=(230, 234, 240))
    chips.start_x = 64
    chips(d, 64, 390, ["오녀산성", "백두산", "집안 광개토대왕비", "안시성", "백암성"], font(F_BODY, 19))
    credit(d, 1200, 520, "사진: 집안 장군총(2023 역문협 기행)", font(F_NOTE, 15))
    im.convert("RGB").save(OUT / "trip-pc.jpg", quality=86, optimize=True)
    # 모바일
    im = shade(cover(base, 720, 720, 0.7, 0.3), "bottom", 0.9, 0.05).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((48, 300), "2027 만주 고구려 유적 답사", font=font(F_BODY, 24), fill=OCHRE)
    d.text((44, 342), "고구려", font=font(F_TITLE, 52), fill=WHITE)
    d.text((44, 404), "역사기행", font=font(F_TITLE, 76), fill=WHITE)
    d.text((48, 500), "수·당 전적지와 옛 도읍을 걷다", font=font(F_HEAD, 30), fill=WHITE)
    d.text((48, 546), "6월 10일 ~ 14일 · 4박 5일 · 30명", font=font(F_BODY, 24), fill=(230, 234, 240))
    chips.start_x = 48
    chips(d, 48, 594, ["오녀산성", "백두산", "집안", "안시성", "백암성"], font(F_BODY, 20))
    credit(d, 720, 720, "사진: 집안 장군총(2023 역문협 기행)", font(F_NOTE, 15))
    im.convert("RGB").save(OUT / "trip-m.jpg", quality=86, optimize=True)


def page_photos(src: Path):
    for idx, name, size in [(IDX_BAEKAM, "goguryeo-baekamseong.jpg", 1400),
                            (IDX_GROUP_ONYEO, "goguryeo-group-onyeosan.jpg", 1200),
                            (IDX_GROUP_JANGGUN, "goguryeo-group-janggunchong.jpg", 1200)]:
        im = load(src, idx)
        im.thumbnail((size, size))
        im.save(TRIP / name, quality=84, optimize=True)


if __name__ == "__main__":
    src = Path(sys.argv[1])
    lecture(src)
    trip(src)
    page_photos(src)
    print("ok")
