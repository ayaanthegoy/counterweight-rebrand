#!/usr/bin/env python3
"""Checks an HTML, CSS or SVG file against the Counterweight brand rules."""
import re, sys
COLOURS = {"#f4b9c4", "#4b0f1c", "#d12e12", "#fffdfb", "#c9cdd0"}
WORDS = ["seamless", "solutions", "elevate ", "cutting-edge", "state-of-the-art",
         "peace of mind", "world-class", "unlock", "any inconvenience"]

def check(text):
    out = []
    css = text.lower()
    for c in sorted(set(re.findall(r"#[0-9a-f]{6}\b|#[0-9a-f]{3}\b(?=[;\s\"',)}])", css)) - COLOURS):
        out.append(f"colour {c} is not in the palette")
    if re.search(r"\b(rgba?|hsla?)\(", css): out.append("rgb() or hsl() colour used: use the five tokens")
    if "gradient(" in css or "<lineargradient" in css: out.append("gradient used: colour must be flat")
    if re.search(r"(box|text)-shadow\s*:\s*(?!none)", css): out.append("shadow used")
    for r in set(re.findall(r"border-radius\s*:\s*([^;}]+)", css)):
        if r.strip() not in ("0", "0px"): out.append(f"rounded corner ({r.strip()}): corners are square")
    for f in set(re.findall(r"font-family\s*:\s*([^;}]+)", css)):
        if not re.match(r"[\"']?archivo|var\(--font\)|inherit", f.strip()): out.append(f"font {f.strip()[:40]}: use Archivo")
    body = re.sub(r"<(style|script).*?</\1>|<[^>]+>", " ", css, flags=re.S)
    for w in WORDS:
        if w in body: out.append(f"banned wording: {w.strip()}")
    if re.search("[\U0001F300-\U0001FAFF\u2600-\u27BF]", body): out.append("emoji or symbol icon used")
    return out

if __name__ == "__main__":
    bad = 0
    for path in sys.argv[1:]:
        found = check(open(path, encoding="utf-8").read())
        print(f"{path}: " + ("passes" if not found else f"{len(found)} to fix"))
        for f in found: print("  -", f)
        bad += len(found)
    sys.exit(1 if bad else 0)
