"""Stable category colours across reordered/subsetted panels."""

import pytest

import EasyPlotLib as epl


def test_reordered_panels_keep_series_identity():
    mapping = epl.color_mapping(["Control", "Treatment", "Control"])
    assert list(mapping) == ["Control", "Treatment"]
    panel = [mapping[label] for label in ["Treatment", "Control"]]
    assert panel == [mapping["Treatment"], mapping["Control"]]
    assert len(set(panel)) == 2


def test_custom_reference_colors_and_alpha():
    mapping = epl.color_mapping(["Control", "Treatment"],
                               colors=["navy", (1, 0.5, 0, 0.5)])
    assert mapping == {"Control": "#000080ff", "Treatment": "#ff800080"}


def test_exhaustion_does_not_silently_cycle():
    with pytest.raises(ValueError, match="Need 11"):
        epl.color_mapping(range(11), palette="nature")


@pytest.mark.parametrize("colors", [["red", "#ff0000"], ["bad-colour", "blue"]])
def test_ambiguous_or_invalid_colors_rejected(colors):
    with pytest.raises(ValueError):
        epl.color_mapping(["a", "b"], colors=colors)


def test_empty_and_bare_string_inputs():
    assert epl.color_mapping([]) == {}
    with pytest.raises(TypeError):
        epl.color_mapping("Control")
    with pytest.raises(TypeError):
        epl.color_mapping(["Control"], colors="navy")
