"""The saved canvas must preserve the requested physical width when opted in."""

from xml.etree import ElementTree

import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest
from PIL import Image

import EasyPlotLib as epl


def test_exact_export_preserves_width_and_rc_state(tmp_path):
    epl.journal_style("nat2", inverted_aspect_ratio=0.5)
    fig, ax = plt.subplots()
    ax.plot([0, 1], [1, 2])
    ax.set_xlabel("Time (s)")
    assert fig.get_figwidth() * 25.4 == pytest.approx(183)
    original_bbox = mpl.rcParams["savefig.bbox"]
    paths = epl.save_pub(fig, tmp_path / "figure", formats=("svg", "png"),
                         dpi=100, exact_size=True)
    svg = ElementTree.parse(paths[0]).getroot()
    width_mm = float(svg.attrib["width"].removesuffix("pt")) * 25.4 / 72
    assert width_mm == pytest.approx(183, abs=1e-5)
    assert list(svg.iter("{http://www.w3.org/2000/svg}text"))
    with Image.open(paths[1]) as image:
        assert abs(image.width - 183 / 25.4 * 100) < 1
        assert abs(image.height - 91.5 / 25.4 * 100) < 1
    assert mpl.rcParams["savefig.bbox"] == original_bbox


def test_default_export_still_crops_and_restores_state_on_failure(tmp_path, monkeypatch):
    fig, ax = plt.subplots(figsize=(6, 4), layout="none")
    ax.plot([0, 1], [1, 2])
    path = epl.save_pub(fig, tmp_path / "cropped", formats="png", dpi=100)[0]
    with Image.open(path) as image:
        assert image.width < 600
    mpl.rcParams["savefig.bbox"] = "tight"

    def fail(*args, **kwargs):
        raise OSError("Cannot write")

    monkeypatch.setattr(fig, "savefig", fail)
    with pytest.raises(OSError):
        epl.save_pub(fig, tmp_path / "fail", exact_size=True)
    assert mpl.rcParams["savefig.bbox"] == "tight"
