"""Keep publication styles from leaking into unrelated figure tests."""

import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest


@pytest.fixture(autouse=True)
def isolated_plot_style():
    # Some legacy test modules apply a style at import/collection time too.
    with mpl.rc_context(mpl.rcParamsDefault):
        yield
    plt.close("all")
