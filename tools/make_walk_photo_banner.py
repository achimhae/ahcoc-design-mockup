"""서울 근대사 산책 메인 배너(PC 1200x520, 모바일 720x720)를 실제 산책 사진으로 만든다.

사진: 2025 「조선 근대사 산책」 웹포스터 아래쪽의 경복궁 해설 장면. 원본 사진이 협회 폴더에 없어 포스터에서 잘라 쓴다.
해상도가 낮아(464x448) 화면 전체로 늘리지 않고 오른쪽(모바일은 위쪽)에만 놓고, 나머지는 같은 사진을 흐려 잇는다.
원본 사진을 구하면 PHOTO_BOX를 빼고 load_photo만 바꾸면 된다.
일정은 개편안(개요) 9장의 주 단위 일정. 요일·시간은 미정이라 넣지 않는다.
사용(디자인_시안 폴더에서): python tools/make_walk_photo_banner.py <2025_조선_근대사_산책_웹포스터.jpg>
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

from make_event_banners import (F_BODY, F_HEAD, F_NOTE, F_TITLE, INK, OCHRE, OUT, WHITE,
                                chips, credit, font, shade)

POSTER_SIZE = (1602, 2048)
PHOTO_BOX = (1108, 1570, 1572, 2018)  # 포스터 속 사진에서 장식 테두리 안쪽만
SOFT = (230, 234, 240)
LEAD = "새로운 시선으로 바라보는"
TITLE = "서울 근대사 산책"
CREDIT = "사진: 경복궁 해설 현장(2025 산책)"
WHEN = "3월 첫째 주 ~ 4월 둘째 주 · 매주 한 길"
COURSES = ["갑신정변의 길", "갑오개혁의 길", "대한제국의 길", "민중이 외친 자주의 길", "침략의 길", "북촌 사람들 이야기"]


def load_photo(path: Path) -> Image.Image:
    poster = Image.open(path).convert("RGB")
    if poster.size != POSTER_SIZE:
        sys.exit(f"포스터 크기가 예상과 다름: {poster.size}")
    # 포스터에서 옅게 깔린 사진이라 명암을 되살린다
    return ImageOps.autocontrast(poster.crop(PHOTO_BOX), cutoff=1)


def fit_width(photo: Image.Image, width: int) -> Image.Image:
    big = photo.resize((width, round(photo.height * width / photo.width)), Image.LANCZOS)
    return big.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=3))


def ramp(size: tuple[int, int], start: int, end: int, vertical: bool) -> Image.Image:
    """start에서 0, end에서 255가 되는 마스크."""
    length = size[1] if vertical else size[0]
    line = [max(0, min(255, round(255 * (i - start) / (end - start)))) for i in range(length)]
    strip = Image.new("L", (1, length) if vertical else (length, 1))
    strip.putdata(line)
    return strip.resize(size)


def pc(photo: Image.Image) -> Image.Image:
    w, h, x0, top = 1200, 520, 520, 88
    big = fit_width(photo, w - x0).crop((0, top, w - x0, top + h))
    canvas = Image.new("RGB", (w, h), INK)
    canvas.paste(ImageOps.mirror(big).crop((big.width - x0, 0, big.width, h)), (0, 0))
    canvas = canvas.filter(ImageFilter.GaussianBlur(22))
    sharp = canvas.copy()
    sharp.paste(big, (x0, 0))
    canvas = Image.composite(sharp, canvas, ramp((w, h), x0, x0 + 170, False))
    im = shade(canvas, "left", 0.96, 0.0).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((64, 62), "2027 봄 · 서울근대유적해설사와 함께 걷는 역사 산책", font=font(F_BODY, 22), fill=OCHRE)
    d.text((62, 106), LEAD, font=font(F_TITLE, 38), fill=WHITE)
    d.text((60, 160), TITLE, font=font(F_TITLE, 70), fill=WHITE)
    d.text((64, 262), "여섯 개의 길에서 만나는 우리 근대사", font=font(F_HEAD, 28), fill=WHITE)
    d.text((64, 304), WHEN, font=font(F_BODY, 22), fill=SOFT)
    chips.start_x = 64
    y = 358
    for row in (COURSES[:3], COURSES[3:]):
        y = chips(d, 64, y, row, font(F_BODY, 18)) + 10
    # 오른쪽 아래는 밝은 마당이라 사진 설명을 어두운 왼쪽에 둔다
    d.text((64, 468), CREDIT, font=font(F_NOTE, 15), fill=SOFT)
    return im.convert("RGB")


def mobile(photo: Image.Image) -> Image.Image:
    w = h = 720
    big = fit_width(photo, w)
    top = 130
    canvas = Image.new("RGB", (w, h), INK)
    canvas.paste(big, (0, -top))
    solid = Image.new("RGB", (w, h), INK)
    im = Image.composite(solid, canvas, ramp((w, h), 260, 450, True)).convert("RGBA")
    d = ImageDraw.Draw(im)
    d.text((48, 416), "2027 봄 · " + LEAD, font=font(F_BODY, 26), fill=OCHRE)
    d.text((44, 456), TITLE, font=font(F_TITLE, 76), fill=WHITE)
    d.text((48, 554), "여섯 개의 길에서 만나는 우리 근대사", font=font(F_HEAD, 30), fill=WHITE)
    d.text((48, 602), WHEN, font=font(F_BODY, 24), fill=SOFT)
    credit(d, w, h, CREDIT, font(F_NOTE, 15))
    return im.convert("RGB")


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("사용: python tools/make_walk_photo_banner.py <2025 웹포스터 경로>")
    photo = load_photo(Path(sys.argv[1]))
    pc(photo).save(OUT / "walk-pc.jpg", quality=88, optimize=True, progressive=True)
    mobile(photo).save(OUT / "walk-m.jpg", quality=88, optimize=True, progressive=True)
    print("walk-pc.jpg, walk-m.jpg ->", OUT)


if __name__ == "__main__":
    main()
