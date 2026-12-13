#!/usr/bin/env python3
"""Render palette and type candidates from a DESIGN.md interview as one plain HTML page.

Usage:
    python3 specimen.py --example > spec.json
    python3 specimen.py spec.json specimen.html

Each palette shows its swatches, a sample block and WCAG contrast ratios. Each type
pairing is set in the owner's own content. The page's own styling stays bland so it
does not steer the choice. Prints the Google Fonts URL it loads, so it can be checked.
"""

import html
import json
import re
import sys
from urllib.parse import quote_plus

EXAMPLE = {
    "title": "Specimen for <project>",
    "content": {
        "headline": "Replace with a real headline from the product",
        "body": "Replace with a real paragraph the product will show, so the type is judged on its actual job.",
        "label": "Real label or nav item",
        "numbers": "1,284  37.5%  00:42:17",
    },
    "fonts": [
        {"family": "Literata", "spec": "wght@400;700"},
        {"family": "Public Sans", "spec": "wght@400;600"},
    ],
    "pairings": [
        {"name": "A", "display": "Literata", "body": "Public Sans", "note": "where this pairing came from"},
    ],
    "palettes": [
        {
            "name": "A",
            "note": "where these colors came from",
            "colors": {
                "background": "#ffffff",
                "surface": "#f2f2f2",
                "text": "#1a1a1a",
                "text-muted": "#5c5c5c",
                "accent": "#7a4b00",
            },
            "pairs": [["text", "background"], ["text-muted", "surface"]],
        }
    ],
}

HEX = re.compile(r"#?([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})")
FAMILY = re.compile(r"[A-Za-z0-9 \-]+")
AXES = re.compile(r"[A-Za-z,]+@[0-9.;,]+")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(2)


def normalize_hex(value):
    match = HEX.fullmatch(str(value).strip())
    if not match:
        fail(f"expected a hex color like #1a1a1a, got {value!r}")
    digits = match.group(1)
    if len(digits) == 3:
        digits = "".join(ch * 2 for ch in digits)
    return "#" + digits.lower()


def luminance(hex_color):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def family_css(name):
    if not FAMILY.fullmatch(name or ""):
        fail(f"font family names may hold letters, digits, spaces and hyphens only, got {name!r}")
    return f'"{name}", system-ui, sans-serif'


def fonts_url(fonts):
    families = []
    for font in fonts:
        if font.get("source", "google") != "google":
            continue
        family_css(font.get("family"))
        param = "family=" + quote_plus(font["family"])
        axes = font.get("spec")
        if axes:
            if not AXES.fullmatch(axes):
                fail(f"spec must look like wght@400;700, got {axes!r}")
            param += ":" + axes
        families.append(param)
    if not families:
        return None
    return "https://fonts.googleapis.com/css2?" + "&".join(families) + "&display=swap"


def default_pairs(colors):
    foregrounds = [k for k in colors if k.startswith("text") or k == "accent"]
    backgrounds = [k for k in colors if k in ("background", "surface")]
    return [[f, b] for f in foregrounds for b in backgrounds]


def verdict(ratio, threshold):
    ok = ratio >= threshold
    return f'<td class="{"pass" if ok else "fail"}">{"PASS" if ok else "FAIL"}</td>'


def render_palette(palette, content, first_pairing):
    esc = html.escape
    colors = {k: normalize_hex(v) for k, v in palette.get("colors", {}).items()}
    for required in ("background", "text"):
        if required not in colors:
            fail(f"palette {palette.get('name')!r} needs a {required!r} color")

    swatches = "".join(
        f'<div class="swatch"><div class="chip" style="background:{v}"></div>'
        f"<code>{esc(k)}</code><code>{v}</code></div>"
        for k, v in colors.items()
    )

    rows = []
    for fg, bg in palette.get("pairs") or default_pairs(colors):
        if fg not in colors or bg not in colors:
            fail(f"pair {fg!r} on {bg!r} names a color the palette does not define")
        ratio = contrast(colors[fg], colors[bg])
        rows.append(
            f"<tr><td><code>{esc(fg)}</code> on <code>{esc(bg)}</code></td>"
            f"<td>{ratio:.2f}:1</td>{verdict(ratio, 4.5)}{verdict(ratio, 3.0)}</tr>"
        )

    display = family_css(first_pairing["display"]) if first_pairing else "system-ui, sans-serif"
    body = family_css(first_pairing["body"]) if first_pairing else "system-ui, sans-serif"
    surface = colors.get("surface", colors["background"])
    muted = colors.get("text-muted", colors["text"])
    accent = colors.get("accent", colors["text"])

    sample = (
        f'<div class="sample" style="background:{colors["background"]};color:{colors["text"]};font-family:{esc(body)}">'
        f'<p class="label" style="color:{muted}">{esc(content.get("label", ""))}</p>'
        f'<p class="headline" style="font-family:{esc(display)}">{esc(content.get("headline", ""))}</p>'
        f'<p>{esc(content.get("body", ""))}</p>'
        f'<div class="card" style="background:{surface}">'
        f'<p class="numbers">{esc(content.get("numbers", ""))}</p>'
        f'<p style="color:{muted}">{esc(content.get("label", ""))}</p></div>'
        f'<p><span class="action" style="background:{accent};color:{colors["background"]}">'
        f'{esc(content.get("label", ""))}</span> '
        f'<span style="color:{accent};text-decoration:underline">{esc(content.get("label", ""))}</span></p>'
        f"</div>"
    )

    return (
        f'<section><h2>Palette {esc(str(palette.get("name", "")))}</h2>'
        f'<p class="note">{esc(palette.get("note", ""))}</p>'
        f'<div class="swatches">{swatches}</div>{sample}'
        f"<table><tr><th>Pair</th><th>Ratio</th><th>Normal text 4.5</th><th>Large text, UI 3.0</th></tr>"
        f'{"".join(rows)}</table></section>'
    )


def render_pairing(pairing, content):
    esc = html.escape
    display = family_css(pairing.get("display"))
    body = family_css(pairing.get("body"))
    return (
        f'<section><h2>Type {esc(str(pairing.get("name", "")))}: '
        f'{esc(pairing["display"])} with {esc(pairing["body"])}</h2>'
        f'<p class="note">{esc(pairing.get("note", ""))}</p>'
        f'<div class="sample type" style="font-family:{esc(body)}">'
        f'<p class="label">{esc(content.get("label", ""))}</p>'
        f'<p class="headline" style="font-family:{esc(display)}">{esc(content.get("headline", ""))}</p>'
        f'<p>{esc(content.get("body", ""))}</p>'
        f'<p class="numbers">{esc(content.get("numbers", ""))}</p></div></section>'
    )


PAGE_CSS = """
*{box-sizing:border-box}
body{margin:0;padding:24px 16px;background:#fff;color:#222;font:15px/1.5 system-ui,sans-serif}
main{max-width:960px;margin:0 auto}
h1{font-size:20px;margin:0 0 4px}
h2{font-size:16px;margin:32px 0 4px}
.note{color:#555;margin:0 0 12px}
.swatches{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:12px}
.swatch{display:flex;flex-direction:column;font-size:12px;min-width:96px}
.chip{height:56px;border:1px solid #ccc;margin-bottom:4px}
.sample{padding:24px 16px;border:1px solid #ccc;margin-bottom:12px}
.sample.type{background:#fff;color:#111}
.headline{font-size:clamp(28px,5vw,44px);line-height:1.15;margin:4px 0 12px;font-weight:700}
.label{font-size:13px;margin:0}
.numbers{font-size:20px;font-variant-numeric:tabular-nums;margin:0}
.card{padding:12px 16px;margin:12px 0}
.action{display:inline-block;padding:8px 14px}
table{border-collapse:collapse;font-size:13px;width:100%;max-width:640px}
th,td{border:1px solid #ccc;padding:4px 8px;text-align:left}
.pass{color:#0a6b2d}.fail{color:#b00020;font-weight:700}
@media (max-width:600px){table{font-size:12px}}
"""


def render(spec):
    content = spec.get("content", {})
    pairings = spec.get("pairings", [])
    for pairing in pairings:
        for key in ("display", "body"):
            if key not in pairing:
                fail(f"pairing {pairing.get('name')!r} needs a {key!r} family")
    url = fonts_url(spec.get("fonts", []))
    link = f'<link rel="stylesheet" href="{html.escape(url)}">' if url else ""
    sections = [render_palette(p, content, pairings[0] if pairings else None) for p in spec.get("palettes", [])]
    sections += [render_pairing(p, content) for p in pairings]
    title = html.escape(spec.get("title", "Specimen"))
    page = (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{title}</title>{link}<style>{PAGE_CSS}</style></head>"
        f'<body><main><h1>{title}</h1>'
        f'<p class="note">Palettes first, then type pairings. Contrast follows WCAG 2.x.</p>'
        f'{"".join(sections)}</main></body></html>'
    )
    return page, url


def main(argv):
    if argv == ["--example"]:
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    if len(argv) != 2:
        print("usage: python3 specimen.py spec.json out.html | --example", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as handle:
            spec = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"could not read {argv[0]}: {exc}")
    page, url = render(spec)
    with open(argv[1], "w", encoding="utf-8") as handle:
        handle.write(page)
    print(f"wrote {argv[1]}")
    print(f"fonts: {url or 'none loaded from Google Fonts'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
