"""Generate one SVG logo per Forge tool, all in the same style.

Style: rounded-square tile in the tool's accent color, a white anvil
glyph on top and the tool's two-letter monogram below it.
Run: python3 scripts/make_logos.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANVIL = "M12 20H52V26H40V34H24V26H12Z M28 34H36V40H28Z M22 40H42V46H22Z"

TILE = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
  <rect width="96" height="96" rx="20" fill="{bg}"/>
  <g fill="{fg}" transform="translate(26,10) scale(0.7)"><path d="{anvil}"/></g>
  <text x="48" y="76" font-family="Arial, Helvetica, sans-serif" font-size="30" font-weight="700" fill="{fg}" text-anchor="middle">{letters}</text>
</svg>
"""

HUB = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
  <rect width="96" height="96" rx="20" fill="#212529"/>
  <g fill="#FF922B" transform="translate(16,22) scale(1.0)"><path d="{anvil}"/></g>
</svg>
"""


def main():
    with open(os.path.join(ROOT, "apps.json"), encoding="utf-8") as f:
        data = json.load(f)
    outdir = os.path.join(ROOT, "assets", "logos")
    os.makedirs(outdir, exist_ok=True)
    for app in data["apps"]:
        svg = TILE.format(bg=app["color"], fg="#ffffff",
                          anvil=ANVIL, letters=app["monogram"])
        path = os.path.join(outdir, app["name"] + ".svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", path)
    hub_path = os.path.join(outdir, "forge.svg")
    with open(hub_path, "w", encoding="utf-8") as f:
        f.write(HUB.format(anvil=ANVIL))
    print("wrote", hub_path)


if __name__ == "__main__":
    main()
