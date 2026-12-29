import pytest

import pybloqs.block.colors as colors


@pytest.mark.parametrize(
    "color, expected",
    [
        ("#0011FF", "#0011FF"),
        ("rgb(1, 2, 3)", "rgb(1, 2, 3)"),
        ("rgba(10, 20, 30, 1)", "rgb(10,20,30)"),
        ("rgba(10, 20, 30, 0)", "rgb(255,255,255)"),
        ("rgba(255, 0, 100, 0.5)", "rgb(255,128,178)"),
        ("rgba(255,0,100,.2)", "rgb(255,204,224)"),
        ((1.0, 0.0, 0.0), "rgb(255,0,0)"),
        ((1.0, 0.0, 0.0, 0.0), "rgb(255,255,255)"),
    ],
)
def test_css_color(color, expected):
    assert colors.css_color(color) == expected


@pytest.mark.parametrize(
    "color", ["blue", "rgba(1, 2, 3)", "rgba(1, 2, 3, 50%)", "rgba(1, 2, 3, 4)", "rgba(256, 2, 3, 1)"]
)
def test_css_color_unknown_string(color):
    with pytest.raises(ValueError):
        colors.css_color(color)
