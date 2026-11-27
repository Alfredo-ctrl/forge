# Contributing

Forge grows by adding tools. A tool is one repository in the family, one
entry in `apps.json`, and one card on the site.

Rules:

- One tool does one kind of file well. Keep it focused.
- Every tool ships a CLI, a Python API and an MCP server when it makes sense.
- Every command prints JSON.
- Add a test that exercises the new behavior.
- Add the tool to `apps.json`, run `python3 scripts/make_logos.py` for its
  logo, then `python3 scripts/build_site.py` to rebuild the README and the
  site. Commit the generated files too.

That's it.
