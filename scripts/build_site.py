"""Regenerate the Forge hub README table and website from apps.json.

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
          <img class="logo" src="../%s" alt="%s logo" width="64" height="64">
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


INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Forge — file tools for AI agents</title>
<meta name="description" content="Forge is a family of file tools for AI agents: image, video, audio, docs, PDF, slides, charts, sheets, text and more. One way to install each.">
<link rel="stylesheet" href="style.css">
<link rel="icon" href="../assets/logos/forge.svg" type="image/svg+xml">
</head>
<body>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="#"><img src="../assets/logos/forge.svg" alt="Forge logo" width="36" height="36"><span>Forge</span></a>
    <nav>
      <a href="#tools">Tools</a>
      <a href="#how">How it works</a>
      <a href="https://github.com/Alfredo-ctrl/forge">GitHub</a>
    </nav>
  </div>
</header>

<main>
  <section class="hero">
    <div class="wrap">
      <p class="eyebrow">File tools for AI agents</p>
      <h1>One suite.<br>Every file type.</h1>
      <p class="lede">Forge is a family of small, sharp tools that let any AI agent work with files: edit an image, cut a video, build a deck, read a spreadsheet. No GUI, no account, no vendor lock-in — a CLI, a Python API and an MCP server in each one.</p>
      <p class="hero-cta">
        <a class="btn btn-dark" href="#tools">Browse the <!-- COUNT -->{count}<!-- /COUNT --> tools</a>
        <a class="btn btn-ghost" href="https://github.com/Alfredo-ctrl/forge">View on GitHub</a>
      </p>
      <p class="hero-note">Install any tool with one command: <code>pip install &lt;tool&gt;</code></p>
    </div>
  </section>

  <section id="tools" class="tools">
    <div class="wrap">
      <div class="tools-head">
        <h2>The tools</h2>
        <input id="filter" type="search" placeholder="Filter tools…" aria-label="Filter tools">
      </div>
      <div class="grid">
{cards}
      </div>
      <p id="no-results" class="no-results" hidden>No tool matches that filter.</p>
    </div>
  </section>

  <section id="how" class="how">
    <div class="wrap">
      <h2>How it works</h2>
      <ol class="steps">
        <li><strong>Install it.</strong><span><code>pip install &lt;tool&gt;</code> — that is the whole setup. Video and audio tools need ffmpeg installed too.</span></li>
        <li><strong>Run it.</strong><span>Every tool works from the terminal and prints JSON, so results are easy to parse and chain.</span></li>
        <li><strong>Drive it from any agent.</strong><span>CLI, Python API or MCP server — any AI agent can drive it, from the cloud or a local model.</span></li>
      </ol>
    </div>
  </section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <p><strong>Forge</strong> — file tools for AI agents. Built by Alfredo Ramos.</p>
    <p><a href="https://github.com/Alfredo-ctrl/forge">github.com/Alfredo-ctrl/forge</a></p>
  </div>
</footer>

<script>
(function () {
  var filter = document.getElementById("filter");
  var cards = Array.prototype.slice.call(document.querySelectorAll(".card"));
  var empty = document.getElementById("no-results");
  filter.addEventListener("input", function () {
    var q = filter.value.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var hit = !q || card.getAttribute("data-search").indexOf(q) !== -1;
      card.style.display = hit ? "" : "none";
      if (hit) shown++;
    });
    empty.hidden = shown !== 0;
  });
  document.querySelectorAll(".copy").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var text = btn.getAttribute("data-copy");
      if (navigator.clipboard) {
        navigator.clipboard.writeText(text).then(function () {
          btn.textContent = "Copied";
          setTimeout(function () { btn.textContent = "Copy"; }, 1500);
        });
      }
    });
  });
})();
</script>
</body>
</html>
"""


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
    cards = "\n".join(card(app) for app in data["apps"])
    page = INDEX_TEMPLATE.replace("{count}", str(len(data["apps"])))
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
