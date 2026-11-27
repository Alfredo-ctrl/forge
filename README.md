# Forge

Twelve small tools, one per kind of file. Each installs with pip, runs from the terminal and prints JSON, so scripts and agents can chain them. Pick one below.

**Website:** https://alfredo-ctrl.github.io/forge/

## The tools

<!-- COUNT -->12<!-- /COUNT --> tools. Pick one, install it, use it from the terminal.

<!-- APPS:START -->

| | Tool | What it does | Install | Try it |
| --- | --- | --- | --- | --- |
| <img src="assets/logos/pixelforge.svg" width="48" alt="pixelforge logo"> | [pixelforge](https://github.com/Alfredo-ctrl/pixelforge) | Filters, color and crops for images, from the terminal. | `pip install git+https://github.com/Alfredo-ctrl/pixelforge.git` | `pixelforge ops` |
| <img src="assets/logos/vidforge.svg" width="48" alt="vidforge logo"> | [vidforge](https://github.com/Alfredo-ctrl/vidforge) | Trim, resize and filter video without writing ffmpeg flags. | `pip install git+https://github.com/Alfredo-ctrl/vidforge.git` | `vidforge ops` |
| <img src="assets/logos/audforge.svg" width="48" alt="audforge logo"> | [audforge](https://github.com/Alfredo-ctrl/audforge) | Trim, normalize and convert audio; transcribes with local Whisper. | `pip install git+https://github.com/Alfredo-ctrl/audforge.git` | `audforge ops` |
| <img src="assets/logos/docforge.svg" width="48" alt="docforge logo"> | [docforge](https://github.com/Alfredo-ctrl/docforge) | Edit Word documents — text, headings, metadata. Read and convert PDF. | `pip install git+https://github.com/Alfredo-ctrl/docforge.git` | `docforge describe -i report.docx` |
| <img src="assets/logos/pdfforge.svg" width="48" alt="pdfforge logo"> | [pdfforge](https://github.com/Alfredo-ctrl/pdfforge) | Merge, split, watermark and read PDF files. | `pip install git+https://github.com/Alfredo-ctrl/pdfforge.git` | `pdfforge describe -i report.pdf` |
| <img src="assets/logos/slideforge.svg" width="48" alt="slideforge logo"> | [slideforge](https://github.com/Alfredo-ctrl/slideforge) | Slide decks from JSON or Markdown, no presentation app needed. | `pip install git+https://github.com/Alfredo-ctrl/slideforge.git` | `slideforge themes` |
| <img src="assets/logos/chartforge.svg" width="48" alt="chartforge logo"> | [chartforge](https://github.com/Alfredo-ctrl/chartforge) | Charts from JSON or CSV, saved as PNG or SVG. | `pip install git+https://github.com/Alfredo-ctrl/chartforge.git` | `chartforge types` |
| <img src="assets/logos/sheetforge.svg" width="48" alt="sheetforge logo"> | [sheetforge](https://github.com/Alfredo-ctrl/sheetforge) | Read, edit and build real .xlsx spreadsheets. | `pip install git+https://github.com/Alfredo-ctrl/sheetforge.git` | `sheetforge sheets -i sales.xlsx` |
| <img src="assets/logos/textforge.svg" width="48" alt="textforge logo"> | [textforge](https://github.com/Alfredo-ctrl/textforge) | Count, clean and cut text down before it goes into a model. | `pip install git+https://github.com/Alfredo-ctrl/textforge.git` | `textforge stats --input article.txt` |
| <img src="assets/logos/exifclean.svg" width="48" alt="exifclean logo"> | [exifclean](https://github.com/Alfredo-ctrl/exifclean) | Strips location and camera data from photos, pixels untouched. | `pip install git+https://github.com/Alfredo-ctrl/exifclean.git` | `exifclean photo.jpg --list` |
| <img src="assets/logos/csv2json.svg" width="48" alt="csv2json logo"> | [csv2json](https://github.com/Alfredo-ctrl/csv2json) | CSV to JSON and back, keeping the table shape. | `pip install git+https://github.com/Alfredo-ctrl/csv2json.git` | `csv2json describe -i sales.csv` |
| <img src="assets/logos/qrforge.svg" width="48" alt="qrforge logo"> | [qrforge](https://github.com/Alfredo-ctrl/qrforge) | QR codes for links, text and Wi-Fi logins. | `pip install git+https://github.com/Alfredo-ctrl/qrforge.git` | `qrforge make "https://example.com" -o link.png` |

audforge and vidforge shell out to ffmpeg — install that first (`apt install ffmpeg` / `brew install ffmpeg`).

<!-- APPS:END -->

## Install

```sh
pip install git+https://github.com/Alfredo-ctrl/<tool>.git
```

Every command prints JSON, so results are easy to parse and chain. Each tool has its own README with the full list of operations.

## Use it from the terminal

```sh
<tool> ops
```

## Add a tool

1. Add the tool to `apps.json` (name, tagline, repo, install command, example, color, logo, monogram).
2. Run `python3 scripts/build_site.py` — it regenerates the table above and `docs/index.html` from `apps.json`. The page layout lives in `docs/index.template.html` and the filter/copy script in `docs/app.js`; the script only fills in the cards and the count.
3. Commit the updated `README.md` and `docs/index.html`.

To add a logo, run `python3 scripts/make_logos.py` after adding the tool to `apps.json`.

## License

MIT — see [LICENSE](LICENSE).
