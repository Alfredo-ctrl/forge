"""Regenerate the Forge hub README table and website from apps.json.

The page layout lives in docs/index.template.html and the filter/copy
script in docs/app.js; this script only fills in the cards and the count.


Usage: python3 scripts/build_site.py
Run it from anywhere; paths resolve from this file's location.
Output is deterministic: running it twice produces identical files.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPS_JSON = os.path.join(ROOT, "apps.json")
README = os.path.join(ROOT, "README.md")
INDEX = os.path.join(ROOT, "docs", "index.html")
TEMPLATE = os.path.join(ROOT, "docs", "index.template.html")

TABLE_START = "<!-- APPS:START -->"
TABLE_END = "<!-- APPS:END -->"
COUNT_RE = re.compile(r"<!-- COUNT -->\d+<!-- /COUNT -->")


def load_apps():
    with open(APPS_JSON, encoding="utf-8") as f:
        return json.load(f)


def readme_table(apps):
    lines = [
        "| | Tool | What it does | Install | Try it |",
        "| --- | --- | --- | --- | --- |",
    ]
    for app in apps:
        logo = '<img src="%s" width="48" alt="%s logo">' % (
            app["logo"], app["name"])
        tool = "[%s](%s)" % (app["name"], app["repo"])
        lines.append("| %s | %s | %s | `%s` | `%s` |" % (
            logo, tool, app["tagline"], app["install"], app["example"]))
    needs_ffmpeg = sorted(a["name"] for a in apps if a["requires"] == "ffmpeg")
    if needs_ffmpeg:
        lines.append("")
        lines.append("%s shell out to ffmpeg — install that first "
                     "(`apt install ffmpeg` / `brew install ffmpeg`)."
                     % " and ".join(needs_ffmpeg))
    return "\n".join(lines)


def card(app):
    name = html.escape(app["name"])
    tagline = html.escape(app["tagline"])
    install = html.escape(app["install"])
    example = html.escape(app["example"])
    return """      <article class="card" data-search="%s %s">
        <div class="card-top">
          <img class="logo" src="%s" alt="%s logo" width="64" height="64">
          <div>
            <h3>%s</h3>
            <p class="tagline">%s</p>
          </div>
        </div>
        <div class="cmd"><code>%s</code><button type="button" class="copy" data-copy="%s" aria-label="Copy install command">Copy</button></div>
        <p class="example"><span>Try it:</span> <code>%s</code></p>
        <a class="btn" style="--accent: %s" href="%s">Get it on GitHub</a>
      </article>""" % (
        html.escape((app["name"] + " " + app["tagline"]).lower()),
        html.escape(app["tagline"].lower()),
        app["logo"], name, name, tagline,
        install, install, example,
        app["color"], app["repo"])




def build_readme(data):
    with open(README, encoding="utf-8") as f:
        text = f.read()
    start = text.index(TABLE_START)
    end = text.index(TABLE_END) + len(TABLE_END)
    new_table = TABLE_START + "\n\n" + readme_table(data["apps"]) + "\n\n" + TABLE_END
    text = text[:start] + new_table + text[end:]
    text = COUNT_RE.sub("<!-- COUNT -->%d<!-- /COUNT -->" % len(data["apps"]), text)
    with open(README, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", README)


def build_index(data):
    with open(TEMPLATE, encoding="utf-8") as f:
        template = f.read()
    cards = "\n".join(card(app) for app in data["apps"])
    page = template.replace("{count}", str(len(data["apps"])))
    page = page.replace("{cards}", cards)
    os.makedirs(os.path.dirname(INDEX), exist_ok=True)
    with open(INDEX, "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote", INDEX)


def main():
    data = load_apps()
    build_readme(data)
    build_index(data)


if __name__ == "__main__":
    main()
