"""색상 비교안 폴더(color-a, color-b, color-c)를 만든다.

루트의 HTML을 그대로 복사하되 다음만 바꾼다.
- assets/ 경로를 ../assets/ 로
- B·C안은 공통 스타일 뒤에 테마 파일(theme-b.css, theme-c.css)을 덧붙임
- 화면 맨 위에 비교안 사이를 오가는 안내 띠를 넣음

루트 HTML이나 assets/ 를 고친 뒤 이 스크립트를 다시 돌리면 세 폴더가 새로 만들어진다.
사용: python tools/build_colors.py   (디자인_시안 폴더에서)
"""
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parent.parent
THEMES = [
    ("color-a", "A안 청자", None),
    ("color-b", "B안 쪽빛", "theme-b.css"),
    ("color-c", "C안 단청", "theme-c.css"),
]
CSS_LINK = re.compile(r'(<link rel="stylesheet" href="assets/site\.css\?v=\d+">)')
BODY_OPEN = re.compile(r"(<body[^>]*>)")


def theme_bar(current_dir: str, page: str) -> str:
    links = []
    for folder, label, _ in THEMES:
        cur = ' aria-current="page"' if folder == current_dir else ""
        links.append(f'<a href="../{folder}/{page}"{cur}>{label}</a>')
    links.append('<a href="../colors.html">세 안 비교</a>')
    return '<div class="theme-bar">색상 비교: ' + " ".join(links) + "</div>"


def convert(html: str, folder: str, theme_css, page: str) -> str:
    if not CSS_LINK.search(html) or not BODY_OPEN.search(html):
        raise ValueError(f"{page}: 스타일 링크나 body 태그를 찾지 못함")
    out = html.replace('href="assets/', 'href="../assets/').replace('src="assets/', 'src="../assets/').replace('srcset="assets/', 'srcset="../assets/')
    if theme_css:
        out = re.sub(
            r'(<link rel="stylesheet" href="\.\./assets/site\.css\?v=\d+">)',
            lambda m: m.group(1) + f'\n<link rel="stylesheet" href="../assets/{theme_css}">',
            out,
            count=1,
        )
    return BODY_OPEN.sub(lambda m: m.group(1) + "\n" + theme_bar(folder, page), out, count=1)


def main() -> None:
    pages = sorted(p for p in ROOT.glob("*.html") if p.name != "colors.html")
    for folder, _, theme_css in THEMES:
        target = ROOT / folder
        if target.exists():
            shutil.rmtree(target)
        target.mkdir()
        for page in pages:
            html = page.read_text(encoding="utf-8")
            (target / page.name).write_text(convert(html, folder, theme_css, page.name), encoding="utf-8")
        print(f"{folder}: {len(pages)}개 화면")


if __name__ == "__main__":
    main()
