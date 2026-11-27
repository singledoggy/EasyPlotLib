from math import isfinite
from typing import Final, Tuple, Union

import string

_MILLIMETERS_PER_INCH: Final = 25.4
_GOLDEN_RATIO: Final = (5.0**0.5 - 1.0) / 2

_PAD_INCHES: Final = 0.2


def mm_to_inch(mm):
    return mm / _MILLIMETERS_PER_INCH


_JOURNAL_SIZES = {
    "aaas1": mm_to_inch(55),
    "aaas2": mm_to_inch(120),
    "agu1": (mm_to_inch(95), mm_to_inch(115)),
    "agu2": (mm_to_inch(195), mm_to_inch(115)),
    "agu3": (mm_to_inch(95), mm_to_inch(230)),
    "agu4": (mm_to_inch(195), mm_to_inch(230)),
    "ams1": 3.2,
    "ams2": 4.5,
    "ams3": 5.5,
    "ams4": 6.5,
    "nat1": mm_to_inch(89),
    "nat2": mm_to_inch(183),
    "pnas1": mm_to_inch(87),
    "pnas2": mm_to_inch(114),
    "pnas3": mm_to_inch(178),
}


def figsizes(
    journal_key,
    inverted_aspect_ratio=None,
    nrows=None,
    ncols=None,
    constrained_layout=True,
    autolayout=False,
    tight_layout="tight",
    pad_inches=_PAD_INCHES,
    gold_ratio=_GOLDEN_RATIO,
    ratio=1,
    *,
    cell_aspect_ratio=None,
) -> dict:
    """Return journal-width rcParams for a whole figure or a regular grid.

    Both aspect parameters are height divided by width. For a regular grid,
    ``cell_aspect_ratio`` describes the nominal cells before axes labels,
    spacing and colourbars. Omitted grid dimensions are treated as one.
    For a mixed layout, specify the whole-figure ``inverted_aspect_ratio``.
    Omitting both keeps the legacy golden-ratio sizing.
    """
    if cell_aspect_ratio is not None:
        if inverted_aspect_ratio is not None:
            raise ValueError("Choose cell_aspect_ratio or inverted_aspect_ratio")
        if not isfinite(cell_aspect_ratio) or cell_aspect_ratio <= 0:
            raise ValueError("cell_aspect_ratio must be finite and positive")
        rows = 1 if nrows is None else nrows
        cols = 1 if ncols is None else ncols
        if rows <= 0 or cols <= 0:
            raise ValueError("Grid dimensions must be positive")
        inverted_aspect_ratio = cell_aspect_ratio * rows / cols
    if inverted_aspect_ratio is None:
        if nrows and ncols:
            inverted_aspect_ratio = gold_ratio * nrows / ncols
        else:
            inverted_aspect_ratio = gold_ratio
    width = _JOURNAL_SIZES[journal_key]
    if isinstance(width, tuple):  # handle case where width is a tuple
        width = width[0]
    height = width * inverted_aspect_ratio
    figsize = (width * ratio, height * ratio)
    return {
        "figure.figsize": figsize,
        "figure.constrained_layout.use": constrained_layout,
        "figure.autolayout": autolayout,
        "savefig.bbox": tight_layout,
        "savefig.pad_inches": pad_inches,
    }


def style_label(n, style="A"):
    labels = string.ascii_uppercase if style.isupper() else string.ascii_lowercase
    if style in ["A", "a"]:
        return labels[n]
    elif style in ["(A)", "(a)"]:
        return f"({labels[n]})"
    elif style in ["A)", "a)"]:
        return f"{labels[n]})"
    elif style in ["A.", "a."]:
        return f"{labels[n]}."
    else:
        raise ValueError("Unsupported style format")


def subplot_labels(
    n: int,
    style: str = "A",
    xy: Tuple[float, float] = (0, 1),
    xycoords: str = "axes fraction",
    xytext: Tuple[float, float] = (+0.5, +1),
    textcoords: str = "offset fontsize",
    # Journals (Nature/Science/Cell) set panel letters a, b, c to 8 pt bold —
    # the one figure element allowed to exceed the 5-7 pt body text. Default to
    # 8 pt rather than "medium" (= body size), which made labels too small.
    fontsize: Union[str, int] = 8,
    verticalalignment: str = "top",
    family: str = "sans-serif",
    weight: str = "bold",
) -> dict:
    return {
        "text": style_label(n, style),
        "xy": xy,
        "xycoords": xycoords,
        "xytext": xytext,
        "textcoords": textcoords,
        "fontsize": fontsize,
        "verticalalignment": verticalalignment,
        "family": family,
        "weight": weight,
    }
