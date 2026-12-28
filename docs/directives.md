# Directives

## likec4-view

Embeds one view as an interactive iframe. **Dynamic views (sequences) share the same id
space**, so you embed them in the same way.

```rst
.. likec4-view:: cloud-to-amazon
   :height: 420px
   :title: Upload flow
```

MyST form:

````markdown
```{likec4-view} cloud-to-amazon
:height: 420px
```
````

| option | default | meaning |
|---|---|---|
| `height` | iframe: `460px`, image: none | height of the iframe or the image |
| `title` | `LikeC4 view <id>` | iframe title, for accessibility |
| `mode` | `diagram` | `sequence` opens a **dynamic view** in its sequence layout |
| `render` | `iframe` in HTML, `png` in PDF and epub | see [Static images](#static-images) |
| `width`, `alt`, `align`, `scale` | none | images only, see [Static images](#static-images) |

```rst
.. likec4-view:: cloud-to-amazon
   :mode: sequence
```

An unknown view id **fails the build**, with or without `-W`. Two types of build do not check the
ids:

- a build that gives plain text by default, for example `text`, `man` or `linkcheck`
- a build without npx when `likec4_missing` is `"warn"`

### Static images

`render` sets how the directive embeds the view: `iframe`, `png`, `jpg`, or `text`.
It is a **preference, not a demand**, so the same source builds for every output format:

```rst
.. likec4-view:: cloud
   :render: png
   :width: 80%
   :alt: Cloud, structural view
```

- PDF and epub builds use images by default. `:render: iframe` has no effect there.
- Builders without image support (`text`, `man`, `linkcheck`) give plain text. They do not run the
  image export.
- `:render: jpg` needs `"jpg"` as a value in `likec4_render`. Without it, a build with image export
  fails. A build without image export uses its default render mode.
- For images, `width`, `height`, `alt`, `align` and `scale` work as in the docutils `image`
  directive. The default for `alt` is the `title`.
- `:mode: sequence` also works for images. The extension then exports the dynamic view in sequence
  layout (`--seq`). The option has no effect on other views.

## likec4-model

Embeds the whole viewer, or only a link to it. The default `height` is `600px`.

```rst
.. likec4-model::
   :height: 600px

.. likec4-model::
   :link-only:
```

This directive needs an HTML build. PDF, epub and all other builders give plain text, because the
viewer has no single-image form. Use `likec4-view` for views that must appear in a PDF.
