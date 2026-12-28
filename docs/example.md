# Example — cloud-system

This page uses LikeC4's official
[`cloud-system` example](https://github.com/likec4/likec4/tree/main/examples/cloud-system) (MIT).
The docs build downloads it from a pinned upstream commit (see `docs/conf.py`). This repository
contains no copy of it.

## Structural view

```{likec4-view} cloud
:height: 520px
```

## Sequence (dynamic view)

```{likec4-view} cloud-to-amazon
:height: 420px
:mode: sequence
```

The next image is the same dynamic view as a static **sequence** PNG (`:mode: sequence` and
`:render: png`). A PDF build uses this image:

```{likec4-view} cloud-to-amazon
:render: png
:mode: sequence
:width: 100%
:alt: cloud-to-amazon dynamic view, sequence layout as a static PNG
```

## Static image

The next image is the same structural view as a **PNG**. PDF and epub builds use this image by
default. On an HTML page, set `:render: png`:

```{likec4-view} cloud
:render: png
:width: 100%
:alt: cloud-system structural view, static PNG
```

Source: [`model.c4`](https://github.com/likec4/likec4/blob/main/examples/cloud-system/model.c4)
