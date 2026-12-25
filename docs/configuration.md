# Configuration

| `conf.py` value | default | meaning |
|---|---|---|
| `likec4_source_dir` | none, required | directory of `.c4`/`.likec4` sources, relative to `conf.py` |
| `likec4_version` | pinned in `src/sphinx_likec4/package.json` (Dependabot updates it) | exact CLI version, run with `npx -y likec4@<version>` |
| `likec4_missing` | `"error"` | build without npx: `error` fails the build, `warn` shows placeholders |
| `likec4_build_args` | `[]` | extra arguments for `likec4 build` |
| `likec4_render` | `{}` | default render mode for each output format, for example `{"latex": "jpg", "epub": "png"}`. Keys are builder formats (`"html"`, `"latex"`, …), and epub uses `"epub"`. Values: `iframe`, `png`, `jpg`, `text` |
| `likec4_export_images` | `True` | `False` turns off the image export, so the build does not need Chromium. HTML then uses only iframes, and other builders give plain text |

Node ≥ 22.24 must be on `PATH` when you build the documentation.

The extension **caches** the LikeC4 build on a content hash of the sources, the version and the
arguments. An incremental Sphinx build without changes does not run the CLI again. The extension
copies the viewer to `_likec4/` in the output. The viewer uses hash routing, so it works from any
subpath.

With `likec4_missing = "warn"`, the warning has the type `likec4`. To hide it, also under `-W`, set
`suppress_warnings = ["likec4"]` in `conf.py`.

## Static images and PDF

To build a PDF, run `sphinx-build -M latexpdf docs docs/_build`. LikeC4 needs no extra
configuration for this. These docs use `latex_engine = "xelatex"` because the text contains Unicode
arrows.

### When the export runs

- The extension exports only the views that a page embeds. It does this when it reads the page
  (`likec4 export png --flat -f <id>`).
- A plain HTML build starts no browser, unless a page has `:render: png` or `:render: jpg`.
- The first image build runs the CLI once for each new view.
- After a change to the sources, the next build exports all known views again, in one run for each
  format and layout.
- Parallel builds (`-j`) are safe.

The images are in the doctree directory (`likec4/images-<fmt>/`). They use the same kind of content
hash as the viewer.

### When the export fails

- If a page requests an image and its export fails, the build fails.
- There is one exception: the repeated export after a source change, in an HTML build that uses
  iframes by default. If this export fails, the build continues with a `likec4` warning.
  `:render: png` and `:render: jpg` then use the iframe.

### Chromium

The export uses headless Chromium through Playwright. If there is no browser, the extension
installs one **once**. It uses the Playwright of the LikeC4 CLI, so the browser revision matches:

```bash
npx -y --package likec4@<pinned version> -c 'playwright install chromium'   # the extension runs this
```

The download is about 150 MB. Playwright stores it in its cache in your home directory. On a minimal
Linux CI image, Chromium can report missing shared libraries. In that case, run the command yourself
with `--with-deps`.

```{warning}
The export opens your model in Chromium with the network access of the build machine. Build
documentation only from LikeC4 sources and icon URLs that you trust.
```
