import pytest

from EasyPlotLib import figsizes, journal_style


def test_journal_style_respects_regular_grid_cell_shape():
    width, height = journal_style("nat2", nrows=2, ncols=3, cell_aspect_ratio=.8,
                                  apply=False)["figure.figsize"]
    assert width * 25.4 == pytest.approx(183)
    assert height / width == pytest.approx(.8 * 2 / 3)


def test_existing_sizing_behaviour():
    width, height = figsizes("nat2", nrows=1, ncols=2)["figure.figsize"]
    assert height / width == pytest.approx((5 ** .5 - 1) / 4)
    width, height = figsizes("nat2", nrows=1, ncols=2, inverted_aspect_ratio=.73)["figure.figsize"]
    assert height / width == pytest.approx(.73)


def test_cell_and_whole_figure_aspect_are_mutually_exclusive():
    with pytest.raises(ValueError, match="Choose"):
        figsizes("nat2", inverted_aspect_ratio=.73, cell_aspect_ratio=.8)
