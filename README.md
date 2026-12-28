# sphinx-likec4

[![CI](https://github.com/ckeller42/sphinx-likec4/actions/workflows/ci.yml/badge.svg)](https://github.com/ckeller42/sphinx-likec4/actions/workflows/ci.yml)
[![docs](https://img.shields.io/badge/docs-github%20pages-blue)](https://ckeller42.github.io/sphinx-likec4/)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Embed interactive [LikeC4](https://likec4.dev) architecture views in Sphinx documentation,
including `dynamic view` **sequence diagrams**.

- The extension runs the **pinned** LikeC4 CLI for you. The documentation build needs node ≥ 22.24.
- It caches the LikeC4 build on a content hash.
- It checks the embedded view ids in HTML builds. An unknown id fails the build.
- The viewer uses hash routing, so it works from any subpath.

## Agent skill

An [Agent Skill](https://agentskills.io) in `skills/` documents the directives and the configuration:

```bash
npx skills add ckeller42/sphinx-likec4      # installs into your agent's skills dir
```

An LLM-oriented summary of the whole project is at
[`/llms.txt`](https://ckeller42.github.io/sphinx-likec4/llms.txt).

## Quickstart

```bash
pip install sphinx-likec4
```

```python
# conf.py
extensions = ["sphinx_likec4"]
likec4_source_dir = "model"      # your *.c4 / *.likec4 files
```

```rst
.. likec4-view:: index
```

`index` is a view id from your LikeC4 model.

## Static images and PDF

You can also embed views as static **PNG or JPG** images. Set this for one directive or for an
output format:

```rst
.. likec4-view:: checkout
   :render: png          # static image on an HTML page (iframe is the default there)
   :mode: sequence       # dynamic views: sequence layout, in the iframe and in the image
   :width: 80%
```

PDF and epub builds use images automatically for every `likec4-view`. To build a PDF, run
`sphinx-build -M latexpdf`. If Chromium is missing, the extension installs it once through
Playwright. To change the default for an output format, set `likec4_render`, for example
`{"latex": "jpg"}`.

**Example:** the [PDF of these docs](https://ckeller42.github.io/sphinx-likec4/sphinx-likec4.pdf).
The extension made every diagram in it, including the sequence view.

Docs: https://ckeller42.github.io/sphinx-likec4/ · License: MIT
