# EasyPlotLib

Matplotlib styles and helpers for publication-quality SCI-journal figures
(Nature / Science / Cell / NEJM / Lancet / PNAS / AGU / AMS).

## Install

```
pip install EasyPlotLib
```

Python 3.10+ is required. Install `EasyPlotLib[maps]` for Cartopy helpers or
`EasyPlotLib[stats]` for t-based confidence intervals. Core charts use only
Matplotlib, NumPy, Pillow, and cycler.

## Quick start

```python
import EasyPlotLib as epl
import matplotlib.pyplot as plt
import numpy as np

# Style + journal column width + color palette in one call.
epl.journal_style("nat1", palette="nature", nrows=1, ncols=2)

fig, axs = plt.subplots(1, 2)
x = np.linspace(0, 2 * np.pi, 200)
for n, ax in enumerate(axs):
    for k in range(3):
        ax.plot(x, np.sin(x + k), label=f"series {k}")
    ax.set_xlabel("x")
    ax.set_ylabel("amplitude")
    ax.annotate(**epl.subplot_labels(n, "a"))      # bold panel labels a, b …

# Editable vector (PDF) + 600-dpi raster.
epl.save_pub(fig, "figures/fig1", formats=("pdf", "png"))
```

## Figure proportions

Choose the plotting area according to the data and leave space for tick labels,
titles and colourbars. For a regular grid, `journal_style("nat2", nrows=2,
ncols=3, cell_aspect_ratio=0.8)` starts with nominal cells whose height is 0.8
times their width. Use `Axes.set_box_aspect` when the actual axes frame needs a
specific shape. For a mixed layout, use `inverted_aspect_ratio` to set the whole
figure's height divided by width. Calls without either option retain legacy
golden-ratio sizing.

## API

| Function | Description |
|----------|-------------|
| `journal_style(key, palette=, base_style=, nrows=, ncols=, apply=)` | Apply style + size + palette in one call. Returns the figsize dict. |
| `figsizes(key, ...)` | rcParams dict with a journal column figure size. Keys: `nat1/2`, `aaas1/2`, `pnas1..3`, `agu1..4`, `ams1..4`. |
| `subplot_labels(n, style)` | Args for `ax.annotate(**...)`. Styles: `a`, `A`, `(a)`, `a)`, `a.` |
| `geo_aspect(lon0, lon1, lat0, lat1)` | Display aspect (w/h) of an equal-aspect lon/lat map: `Δlon·cos(lat)/Δlat`. Feed to `row_layout` / `width_ratios`. |
| `row_layout(aspects, vmargin=, decos=)` | For a 1-row map/plot mix: derive `width_ratios` (∝ aspect → equal heights) + a safe `inverted_aspect_ratio` so every panel fills its column. `decos=` budgets a panel's extra vertical stack (e.g. a map's horizontal colourbar ≈ 0.15–0.25) so it never silently goes height-limited. |
| `clamp_colorbars(fig, (ax, cb), ...)` | Clamp each `ax=`-attached colourbar's height to its (equal-aspect) panel instead of the taller cell. |
| `top_align(fig, ref_ax, *axes)` | Top-align row siblings with a reference panel's drawn top (e.g. squares onto a 2:1 map frame). `set_anchor` is a no-op on a colourbar parent, so this moves positions after a freeze-draw, sizes preserved. |
| `set_palette(name, ax=None)` / `get_palette(name, n=)` | Set the color cycle / return raw hex list. |
| `color_mapping(labels, palette="nature", colors=None)` | Bind labels to colours once across reordered/subsetted panels; accepts explicit reference colours and rejects silent colour cycling. |
| `PALETTES` | Qualitative palettes: `nature`, `science`, `nejm`, `lancet`, `jama`, `muted`, `semantic`, `nmi`, `comparison`, `imaging`, `bright`. |
| `SEMANTIC` | Role-based colors (`blue_main`=hero, `green_strong`=gain, `red_strong`=drop, `delta_up/down`, neutrals, accents). |
| `shades(color, n)` | `n` shades of one hue, light→base — related methods (e.g. a baseline trio, stacked-area family). |
| `alpha_ramp(color, n)` | One hue at graduated opacity — the standard ablation encoding. |
| `focal_palette(labels, focal, focal_color, other=)` | Emphasise one focal series (saturated) while comparators recede (`muted`/`grey`/`ordinal`). |
| `COLORMAPS` | Recommended continuous colormaps for heatmaps/images: `sequential`, `sequential_warm`, `diverging`, `grayscale`. |
| `save_pub(fig, path, formats=, dpi=, exact_size=False)` | Save to multiple formats. Set `exact_size=True` to preserve canvas dimensions. |
| `cartopy_plot_tickmarks(ax, gl)` | Clean lon/lat tick labels for cartopy maps. |

### Figure-style toolkit (correctness & legibility helpers)

| Function | Description |
|----------|-------------|
| `set_frame(ax, style)` | Per-axes spine visibility: `open` (bottom+left), `boxed` (all four), `none`. |
| `bar_with_points(ax, x, ymat, labels, colors, ..., rng=)` | Bar = mean; overlay raw points or SD/t-CI intervals. Intervals require at least two observations per group. |
| `strip_with_median(ax, groups, values, ..., rng=)` | Raw points + a median tick per group. A seed or NumPy Generator makes jitter reproducible. |
| `goodness_arrow(ax, text=, loc=, axis=)` | Upright "higher = better" direction-of-goodness cue in the margin. |
| `end_of_line_labels(ax, xs, ys, labels, ...)` | Direct-label each line at its right end instead of a legend box. |
| `two_tier_label(name, meta)` | Two-line `"name\nmetadata"` label string. |
| `panel_crops(fig, dpi=)` | `{letter: (x0,y0,x1,y1)}` pixel crop boxes per lettered panel in the saved png — drive the perceptual QA pass. |

### Multi-panel composition (tile panels on a mm column grid)

| Function | Description |
|----------|-------------|
| `figure_outline_schema()` | JSON schema for a `panel_outline` (12-col grid: `claim`, `width_mm`, `ncol`, `row_heights_mm`, `panels[]`). |
| `grid_geom(outline)` / `panel_px(outline, letter)` / `panel_xy(outline, letter)` | Resolve the outline to pixels; `panel_px` is the exact size to render each panel at. |
| `compose_figure(outline, {letter: png}, out_path, letter_case=)` | Tile per-panel PNGs onto the grid and stamp bold panel letters. |
| `compose_crops(outline)` | Per-panel crop boxes in the composed png (perceptual self-QA mirror of `panel_crops`). |
| `apply_outline_revisions(outline, revisions)` | Set of panel letters to regenerate after figure-level review revisions. |

## Color scheme guidance

Every recurring nature-style color pattern is abstracted into one small, shared
API so a whole figure stays consistent:

- **One restrained palette per figure.** Use a unified family across panels
  rather than maximizing hue variety; reduce saturation before adding categories.
- **Assign color by meaning, not by index.** `SEMANTIC` reserves `blue_main`
  for the proposed/hero method and green/red for gains/drops. Never remap the
  same method to a different hue in another panel.
- **Many-method comparison** → `get_palette("comparison")`: soft pastel
  baselines with related methods sharing a hue family, and one saturated hero
  (put your method last).
- **Related methods / one family** → `shades(color, n)`: graduated lightness of
  a single hue (baseline trios, stacked-area bands).
- **Ablations** → `alpha_ramp(color, n)`: one hue, opacity carries the ordering.
- **Continuous data** (heatmaps, density, images) → a perceptual colormap from
  `COLORMAPS` — sequential for magnitude, diverging for signed values.
- **Microscopy** → `imaging` accents (cyan/magenta) on a black background.

Bind the full figure's labels once, then look up by label in every panel:

```python
colors = epl.color_mapping(["Control", "Treatment"], palette="nature")
ax.plot(x, treatment, color=colors["Treatment"], label="Treatment")
# Explicit reference-inspired colours are also supported:
colors = epl.color_mapping(["Control", "Treatment"], colors=["#3C5488", "#E64B35"])
```

Palette names are conventions, not journal requirements or accessibility
certifications. Check contrast at final size and add markers/linestyles when
colour alone is insufficient. `get_palette(n=...)` retains its legacy cycling
behaviour; `color_mapping` rejects exhaustion and duplicate assigned colours.

## Learning from reference figures

The [SCI Figure Gallery](https://github.com/Chutj/sci-figure-gallery) provides
searchable design precedents with separate notes on content, statistics,
encoding, and design. Use a relevant example to choose a visual structure,
then compute the plotted values from your own data. Record the source figure
and the design choices adopted; image-sampled HEX values are approximate.

The `sci-figure` skill loads this workflow only for reference-driven tasks via
`references/gallery-reference.md`. Its `examples/reference_workflow.py` supplies
original synthetic templates for paired observations, ECDFs, prediction versus
observation, and centred anomalies, with editable exports and caption notes.
Worked scripts remain in the skill; the pip package contains callable helpers.

## Style notes

The bundled `nature` style uses 7 pt sans (TeX Gyre Heros / Helvetica) for
axis and legend text and regular 8 pt titles. Neutral open axes and compact
frameless legends give the data more visual emphasis. Box plots use a dark
median and smaller outlier markers. Enable light reference grids where useful,
for example with `ax.grid(axis="y")`. Export defaults are editable PDF/SVG
text (`pdf.fonttype=42`, `svg.fonttype=none`) and 600 dpi rasters.

These choices draw on the [SCI Figure Gallery](https://github.com/Chutj/sci-figure-gallery)
examples for [time series](https://doi.org/10.1038/s41558-024-02234-5) (Fig. 2a–b),
[box plots](https://doi.org/10.1038/s41893-023-01175-9) (Fig. 2a), and
[heatmaps](https://doi.org/10.1038/s41467-023-40226-9) (Fig. 5a–d).

`journal_style` / `figsizes` enable **constrained layout** for every figure.
Never call `fig.subplots_adjust()` or `plt.tight_layout()` on top of it —
matplotlib drops the layout engine and spacing degrades. Tune panel spacing
with `fig.get_layout_engine().set(wspace=..., hspace=...)` instead.

Tight cropping can change the exported width. When the final canvas must have
the exact journal width, preserve it explicitly and check the saved margins:

```python
epl.save_pub(fig, "figures/fig1", exact_size=True)
```

Journal widths retain full precision in millimetres. Raster dimensions are
limited to whole pixels. The default export still crops tightly around content.

For repeatable raw-point positions, pass `rng=42` to `bar_with_points` or
`strip_with_median`. These helpers reject empty, non-finite, or mismatched
groups before drawing. Handle missing observations explicitly in the analysis.
The t-CI assumes independent, normally distributed observations. A single
observation can be shown as a raw point but cannot estimate an SD or CI.

## Scientific-figure skill

A personal `sci-figure` skill provides a compact workflow and loads references
and examples only as needed. Resolve its `references/` and `examples/` relative
to the active skill directory (Codex or Claude Code). This repo ships the core
helper library; chart, map, WRF, layout, and reference-informed worked examples
and their index live in the skill.
