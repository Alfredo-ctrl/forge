# Forge

File tools for AI agents. One family, one way to install each: a CLI, a Python API and an MCP server that any agent can drive. No GUI, no account, no vendor lock-in.

**Website:** https://alfredo-ctrl.github.io/forge/

## The tools

<!-- COUNT -->12<!-- /COUNT --> tools. Pick one, install it, use it from the terminal.

<!-- APPS:START -->

| | Tool | What it does | Install | Try it |
| --- | --- | --- | --- | --- |
| <img src="assets/logos/pixelforge.svg" width="48" alt="pixelforge logo"> | [pixelforge](https://github.com/Alfredo-ctrl/pixelforge) | Edit images from the terminal — filters, color, crops, effects. | `pip install pixelforge` | `pixelforge ops` |
| <img src="assets/logos/vidforge.svg" width="48" alt="vidforge logo"> | [vidforge](https://github.com/Alfredo-ctrl/vidforge) | Edit video over ffmpeg — trim, scale, filters, speed. | `pip install vidforge` | `vidforge ops` |
| <img src="assets/logos/audforge.svg" width="48" alt="audforge logo"> | [audforge](https://github.com/Alfredo-ctrl/audforge) | Edit audio over ffmpeg — trim, normalize, fades, filters. | `pip install audforge` | `audforge ops` |
| <img src="assets/logos/docforge.svg" width="48" alt="docforge logo"> | [docforge](https://github.com/Alfredo-ctrl/docforge) | Edit Word and PDF documents — text, headings, metadata. | `pip install docforge` | `docforge describe -i report.docx` |
| <img src="assets/logos/pdfforge.svg" width="48" alt="pdfforge logo"> | [pdfforge](https://github.com/Alfredo-ctrl/pdfforge) | Work with PDF files — merge, split, watermark, read. | `pip install pdfforge` | `pdfforge describe -i report.pdf` |
| <img src="assets/logos/slideforge.svg" width="48" alt="slideforge logo"> | [slideforge](https://github.com/Alfredo-ctrl/slideforge) | Build slide decks from JSON or Markdown. | `pip install slideforge` | `slideforge themes` |
| <img src="assets/logos/chartforge.svg" width="48" alt="chartforge logo"> | [chartforge](https://github.com/Alfredo-ctrl/chartforge) | Draw charts from JSON or CSV — PNG or SVG. | `pip install chartforge` | `chartforge types` |
| <img src="assets/logos/sheetforge.svg" width="48" alt="sheetforge logo"> | [sheetforge](https://github.com/Alfredo-ctrl/sheetforge) | Create, read and edit real .xlsx spreadsheets. | `pip install sheetforge` | `sheetforge sheets -i sales.xlsx` |
| <img src="assets/logos/textforge.svg" width="48" alt="textforge logo"> | [textforge](https://github.com/Alfredo-ctrl/textforge) | Clean, count and summarize text — the prep work before NLP. | `pip install textforge` | `textforge stats --input article.txt` |
| <img src="assets/logos/exifclean.svg" width="48" alt="exifclean logo"> | [exifclean](https://github.com/Alfredo-ctrl/exifclean) | Strip EXIF and metadata out of images, keep the pixels. | `pip install exifclean` | `exifclean photo.jpg --list` |
| <img src="assets/logos/csv2json.svg" width="48" alt="csv2json logo"> | [csv2json](https://github.com/Alfredo-ctrl/csv2json) | Convert CSV and JSON tables, both ways. | `pip install csv2json` | `csv2json describe -i sales.csv` |
| <img src="assets/logos/qrforge.svg" width="48" alt="qrforge logo"> | [qrforge](https://github.com/Alfredo-ctrl/qrforge) | Make QR codes from text, links or Wi-Fi logins. | `pip install qrforge` | `qrforge make "https://example.com" -o link.png` |

audforge and vidforge shell out to ffmpeg — install that first (`apt install ffmpeg` / `brew install ffmpeg`).

<!-- APPS:END -->

## Install

```sh
pip install <tool>
```

Every command prints JSON, so results are easy to parse and chain. Each tool has its own README with the full list of operations.

## Use it from the terminal

```sh
<tool> ops
```

## Add a tool

1. Add the tool to `apps.json` (name, tagline, repo, install command, example, color, logo, monogram).
2. Run `python3 scripts/build_site.py` — it regenerates the table above and `docs/index.html` from `apps.json`.
3. Commit the updated `README.md` and `docs/index.html`.

To add a logo, run `python3 scripts/make_logos.py` after adding the tool to `apps.json`.

## License

MIT — see [LICENSE](LICENSE).
