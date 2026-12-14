#!/usr/bin/env python3
"""Offline checks: local assets, formula index counts, and brand token contrast."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import sys

ROOT = Path(__file__).resolve().parent.parent


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ("href", "src") and value:
                self.links.append(value)


def luminance(hex_color):
    rgb = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgb = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return sum(v * w for v, w in zip(rgb, (0.2126, 0.7152, 0.0722)))


def main():
    errors = []
    files = list(ROOT.rglob("*.html"))
    count = 0
    for page in files:
        parser = References()
        parser.feed(page.read_text(encoding="utf-8"))
        for link in parser.links:
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path:
                continue
            path = unquote(url.path)
            target = ROOT / path.lstrip("/") if path.startswith("/") else page.parent / path
            if target.is_dir():
                target /= "index.html"
            count += 1
            if not target.is_file():
                errors.append(f"{page.relative_to(ROOT)}: missing {link}")

    index = (ROOT / "formulas/index.html").read_text(encoding="utf-8")
    sections = index.split('<section class="formula-category">')[1:]
    if not sections:
        errors.append("Formula index: no categories found")
    total = 0
    for section in sections:
        cards = re.findall(r'<li class="formula-card">(.*?)</li>', section, re.S)
        free = sum("· Free</span>" in card for card in cards)
        pro = sum("· Pro</span>" in card for card in cards)
        expected = f"{len(cards)} 篇（{free} Free / {pro} Pro）"
        label = re.search(r'formula-category-count">([^<]+)', section)
        if not label or label[1] != expected or not cards or free + pro != len(cards):
            errors.append(f"Formula category count mismatch: expected {expected}")
        total += len(cards)
    if f"Formula Library · {total} 篇完整解析" not in index:
        errors.append("Formula index total differs from linked article count")

    css = (ROOT / "styles.css").read_text(encoding="utf-8")
    tokens = dict(re.findall(r"(--[\w-]+):\s*(#[0-9a-fA-F]{6});", css))
    pairs = [(fg, bg, 4.5) for fg in ("--text-primary", "--text-secondary", "--text-terracotta", "--accent-mist-blue", "--text-twilight") for bg in ("--bg-canvas", "--bg-surface")]
    pairs += [("--ink", "--accent-terracotta", 4.5)]
    pairs += [(fg, bg, 3) for fg in ("--border-control", "--accent-sand-yellow") for bg in ("--bg-canvas", "--bg-surface")]
    for fg, bg, minimum in pairs:
        if fg not in tokens or bg not in tokens:
            errors.append(f"Missing color token: {fg}/{bg}")
            continue
        light, dark = sorted((luminance(tokens[fg]), luminance(tokens[bg])), reverse=True)
        ratio = (light + 0.05) / (dark + 0.05)
        if ratio < minimum:
            errors.append(f"Contrast {fg}/{bg}: {ratio:.2f} < {minimum}")
    print(f"HTML pages: {len(files)}; local file references: {count}; formula articles: {total}; color pairs: {len(pairs)}")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"Site check: {'FAIL' if errors else 'PASS'}")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(main())
