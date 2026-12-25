---
name: sphinx-likec4
description: Use when embedding LikeC4 architecture views or dynamic-view sequence diagrams in Sphinx documentation, or when configuring the sphinx-likec4 extension. Also use when its build fails with unknown view id, npx/node missing, or likec4 CLI errors.
---

# sphinx-likec4: embed LikeC4 views in Sphinx

The extension builds the LikeC4 viewer from your `.c4`/`.likec4` sources during `sphinx-build`.
It runs a pinned LikeC4 CLI through npx (node ≥ 22.24 required) and caches the result.
HTML pages show views as iframes. PDF and epub builds show views as images.
Do not guess directive names. The two directives below are the only ones.

## Setup

```python
# conf.py
extensions = ["sphinx_likec4"]
likec4_source_dir = "model"          # REQUIRED: dir of .c4/.likec4 files, relative to conf.py
likec4_render = {"latex": "jpg"}     # optional: default render mode for each output format
```

Install the package from PyPI: `pip install sphinx-likec4`.
To install the development version, use `pip install "sphinx-likec4 @ git+https://github.com/ckeller42/sphinx-likec4"`.

## Directives

Replace `cloud-to-amazon` and `cloud` with view ids from your model. For `:mode: sequence`, use
the id of a dynamic view.

```rst
.. likec4-view:: cloud-to-amazon
   :height: 420px
   :title: Upload flow
   :mode: sequence

.. likec4-view:: cloud
   :render: png
   :width: 80%

.. likec4-model::
   :height: 600px

.. likec4-model::
   :link-only:
```

All options are optional. Do not write a comment after an option value. It becomes part of the value.

| directive | option | meaning |
|---|---|---|
| `likec4-view` | `height` | default `460px` for iframes, none for images |
| `likec4-view` | `title` | iframe title, for accessibility |
| `likec4-view` | `mode` | `diagram` (default) or `sequence`. For dynamic views only |
| `likec4-view` | `render` | `iframe` (HTML default), `png` (PDF and epub default), `jpg` or `text` |
| `likec4-view` | `width`, `alt`, `align`, `scale` | images only |
| `likec4-model` | `height` | default `600px` |
| `likec4-model` | `link-only` | flag without a value. Gives a link, not an iframe |

MyST Markdown form:

````markdown
```{likec4-view} cloud-to-amazon
:mode: sequence
```
````

- The argument of `likec4-view` is the view id. This is the name in a `view <id>` or `dynamic view <id>` block of your model.
- `:mode: sequence` shows a dynamic view in sequence layout, in the iframe and in the image.
- An **unknown view id fails the build**. The error lists the known ids. Correct the id before
  you build again.
- A build that gives plain text by default does not check the ids. A build without npx and with
  `likec4_missing = "warn"` does not check them. To check the ids, use an HTML build
  with npx. Do not set `"html": "text"` in `likec4_render` for that build.
- `:render: jpg` needs `"jpg"` as a value in `likec4_render`. Without it, a build with image export
  fails. A build without image export uses its default render mode.
- `:render: iframe` has no effect in PDF and epub builds. They use the default image format.
- `likec4-model` gives plain text in PDF and epub builds. Use `likec4-view` there.
- Builders without image support (text, man, linkcheck) give plain text for both directives.

## Configuration

| conf.py | default | meaning |
|---|---|---|
| `likec4_source_dir` | none, required | directory of the model sources |
| `likec4_version` | pinned in the package's `package.json` | exact CLI version. Never use a version range |
| `likec4_missing` | `error` | build without npx: `error` fails the build, `warn` shows placeholders |
| `likec4_build_args` | `[]` | extra arguments for `likec4 build` |
| `likec4_render` | `{}` | default render mode for each output format. Keys: `"html"`, `"latex"`, `"epub"`. Values: `iframe`, `png`, `jpg`, `text` |
| `likec4_export_images` | `True` | `False` turns off the image export. PDF and epub builds then give plain text |

## Troubleshooting

- `unknown view id 'X' (known: …)`: use an id from the list. Check the `views {}` blocks.
- `npx not found`: install node ≥ 22.24. For a build with placeholders, set `likec4_missing = "warn"`.
- `likec4 failed: …`: read the CLI output below the message. The usual cause is a `.c4` syntax
  error. To check the model, run `npx -y likec4@<version> validate <source_dir>`.
- `':render: jpg' needs "jpg" in likec4_render`: add `"jpg"` to `likec4_render`, or use `:render: png`.
- Old output after a model change: delete the `likec4/` directory in the Sphinx doctree directory.
  Then build again.
- Links to the viewer: do not write viewer URLs by hand. Use the directives. The viewer is at
  `<output>/_likec4/` and uses hash routes (`_likec4/#/view/<id>/`).

Full docs: https://ckeller42.github.io/sphinx-likec4/ (LLM summary: /llms.txt)
