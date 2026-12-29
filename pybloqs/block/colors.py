import re
from typing import List, Tuple, Union

import numpy as np

# Heatmap colors
HEATMAP_GREEN = (0.5, 0.9, 0.5)
HEATMAP_RED = (0.9, 0.5, 0.5)


# Basic colors
BLACK = (0.00, 0.00, 0.00)
WHITE = (1.00, 1.00, 1.00)
LIGHT_GREY = (0.9, 0.9, 0.9)
GREY = (0.5, 0.5, 0.5)
DARK_GREY = (0.2, 0.2, 0.2)
DARK_BLUE = (0.12, 0.2, 0.49)
YELLOW = (0.9, 0.9, 0.0)
LIGHT_ORANGE = (1.0, 0.647, 0.0)

# Plotting colors
ORANGE = (0.886, 0.29, 0.2)
PURPLE = (0.478, 0.408, 0.651)
BLUE = (0.204, 0.541, 0.741)
TURQUOISE = (0.094, 0.518, 0.529)
RED = (0.651, 0.024, 0.157)
PINK = (0.812, 0.267, 0.341)
GREEN = (0.275, 0.471, 0.129)

DEFAULT_COLOR_SCHEME = [ORANGE, PURPLE, BLUE, TURQUOISE, RED, PINK, GREEN]


def rgb_tuple_from_rgba(color_tuple: Tuple[float, ...]) -> Tuple[float, float, float]:
    """Convert rgba tuple to rgb tuple by converting color value explicitly."""
    assert len(color_tuple) == 4

    color_array = np.array(color_tuple[:3])
    alpha = color_tuple[3]

    blended_color = (1 - alpha) * (1 - color_array) + color_array
    return tuple(blended_color)


def css_color_from_tuple(color_tuple: Tuple[float, ...]) -> str:
    if len(color_tuple) == 4:
        color_tuple = rgb_tuple_from_rgba(color_tuple)
    if len(color_tuple) != 3:
        raise ValueError("Color passed as tuple, but length of tuple is not 3 or 4, but:", len(color_tuple))
    rgb_tuple = ",".join([str(int(i * 255)) for i in color_tuple[0:3]])
    rgb_string = "rgb(" + rgb_tuple + ")"
    return rgb_string


def css_color_from_string(color_string: str) -> str:
    if len(color_string) == 7 and color_string[0] == "#":
        # We got a hex string, no conversion necessary
        return color_string
    elif color_string.startswith("rgba("):
        # Convert rgba to rgb and create new string. Colors are in [0,255] and alpha is in [0,1].
        match = re.fullmatch(r"rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d*\.?\d+)\s*\)", color_string)
        if match is None:
            raise ValueError("Color string format not recognised:", color_string)
        rgb = [int(e) for e in match.groups()[:3]]
        alpha = float(match.group(4))
        if max(rgb) > 255 or alpha > 1:
            raise ValueError("Color string values out of range:", color_string)
        # Blend with a white background, as in rgb_tuple_from_rgba.
        return "rgb(" + ",".join([str(round(255 * (1 - alpha) + alpha * c)) for c in rgb]) + ")"
    elif color_string.startswith("rgb("):
        # Assume we have a valid rgb (not rgba, which was checked before) string. No conversion necessary.
        return color_string
    else:
        raise ValueError("Color string format not recognised:", color_string)


def css_color(color: Union[Tuple[float, float, float], Tuple[float, float, float, float], List[float], str]) -> str:
    """Create CSS color (rgb string or Hex string) from various inputs.

    Digests:
         * tuple(float, float, float)
         * tuple(float, float, float, float)
         * list(float, float, float)
         * list(float, float, float, float)
         * "rgb(int, int, int)" (rgb string)
         * "rgba(int, int, int, float)" (rgba string, alpha is from interval [0,1])
         * "#0011FF" (Hex string)

    Float colors are assumed from interval [0,1].
    Int colots are assumed from interval [0,255].
    """
    if isinstance(color, str):
        return css_color_from_string(color)
    elif isinstance(color, (tuple, list)):
        return css_color_from_tuple(color)
    else:
        raise ValueError("Color definition is neither string, tuple or list:", color)
