#!/usr/bin/env python3
"""Copy the contribution lists from the TheArkadiuszGrzelka profile into profile/README.md.

That repository computes the numbers once a day; this one only mirrors them, so
the two pages never disagree. The stat panel is redrawn in the ArivEmb colours.
"""
import re
import urllib.request
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/TheArkadiuszGrzelka/TheArkadiuszGrzelka/main/"
PROFILE = Path(__file__).resolve().parent.parent / "profile"
BLOCK = re.compile(r"<!-- stats:start -->.*?<!-- stats:end -->", re.DOTALL)
TILE = re.compile(
    r'class="label">([^<]+)</text><text [^>]*class="value"[^>]*>(\d+)</text><text [^>]*class="note">([^<]+)</text>'
)


def fetch(path):
    with urllib.request.urlopen(SOURCE + path, timeout=30) as response:
        return response.read().decode()


def find_block(text):
    blocks = BLOCK.findall(text)
    if len(blocks) != 1:
        raise ValueError(f"expected one stats block, found {len(blocks)}")
    return blocks[0]


def parse_tiles(svg):
    tiles = TILE.findall(svg)
    if [label for label, _, _ in tiles] != ["MERGED", "OPEN", "TOTAL", "PROJECTS"]:
        raise ValueError(f"unexpected stat panel: {tiles}")
    return tiles


def render(tiles, width, height, places, scale):
    body = ""
    for i, ((label, value, note), (x, y)) in enumerate(zip(tiles, places)):
        colour = "#26C6DA" if i % 2 else "#FF3DD2"
        body += (
            f'<text x="{x}" y="{y}" class="label" fill="{colour}">{label}</text>'
            f'<text x="{x}" y="{y + 60 * scale:g}" class="value">{value}</text>'
            f'<text x="{x}" y="{y + 90 * scale:g}" class="note">{note}</text>'
        )
    summary = ", ".join(f"{value} {label.lower()}" for label, value, _ in tiles)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="Pull requests: {summary}">
<style>
.label {{ font: 700 {14 * scale:g}px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace; letter-spacing: .08em; }}
.value {{ font: 700 {52 * scale:g}px ui-sans-serif,system-ui,sans-serif; fill: #F3F5F8; }}
.note {{ font: {14 * scale:g}px ui-sans-serif,system-ui,sans-serif; fill: #A8B2C1; }}
</style>
<defs><linearGradient id="signal"><stop offset="0" stop-color="#F012BE"/><stop offset=".55" stop-color="#6E5CFC"/><stop offset="1" stop-color="#26C6DA"/></linearGradient></defs>
<rect width="{width}" height="{height}" fill="#070A12"/>
{body}
<rect y="{height - 4}" width="{width}" height="4" fill="url(#signal)"/>
</svg>
"""


def main():
    block = find_block(fetch("README.md"))
    tiles = parse_tiles(fetch("assets/stats.svg"))
    readme = PROFILE / "README.md"
    text = readme.read_text()
    find_block(text)
    wide = render(tiles, 1040, 176, [(42, 46), (440, 46), (640, 46), (840, 46)], 1)
    # The long branch list does not fit a phone column.
    short = [(label, value, "backports included" if label == "MERGED" else note) for label, value, note in tiles]
    narrow = render(short, 720, 510, [(44, 64), (400, 64), (44, 300), (400, 300)], 1.75)
    # Written only after everything above succeeded, so a failure keeps the last good numbers.
    readme.write_text(BLOCK.sub(lambda _: block, text))
    (PROFILE / "assets/stats-wide.svg").write_text(wide)
    (PROFILE / "assets/stats-narrow.svg").write_text(narrow)


if __name__ == "__main__":
    main()
