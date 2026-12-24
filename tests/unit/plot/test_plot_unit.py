from io import StringIO

import pytest
from numpy import datetime64, nan
from pandas import Index, Series

from pybloqs.plot import Plot


@pytest.fixture
def plot():
    return Plot([1, 2, 3])


def test_PlotBase_write_dict_simple(plot):
    chart_buf = StringIO()
    plot._write_dict(chart_buf, {"poof": {"glop": 42}, "moof": 5})
    assert chart_buf.getvalue() == "{poof:{glop:42},moof:5}"


def test_PlotBase_write_value_nan(plot):
    chart_buf = StringIO()
    plot._write_value(chart_buf, nan)
    assert chart_buf.getvalue() == "null"


@pytest.mark.parametrize("unit", ["D", "s", "ms", "us", "ns"])
def test_write_datetime64_in_milliseconds(plot, unit) -> None:
    chart_buf = StringIO()
    plot._write_value(chart_buf, datetime64("1970-01-02", unit))
    assert float(chart_buf.getvalue()) == 86_400_000


def test_write_datetime64_before_epoch(plot) -> None:
    chart_buf = StringIO()
    plot._write_value(chart_buf, datetime64("1969-12-31T23:59:59.999500"))
    assert float(chart_buf.getvalue()) == -0.5


def test_write_datetime64_nat(plot) -> None:
    chart_buf = StringIO()
    plot._write_value(chart_buf, datetime64("NaT"))
    assert chart_buf.getvalue() == "null"


def test_PlotBase_write_value_None(plot):
    chart_buf = StringIO()
    plot._write_value(chart_buf, None)
    assert chart_buf.getvalue() == "null"


def test_PlotBase_write_value_Series(plot):
    chart_buf = StringIO()
    plot._write_value(chart_buf, Series([1, 2, 3]))
    assert chart_buf.getvalue() == "[[0,1],[1,2],[2,3]]"


def test_PlotBase_write_value_Series_with_nan(plot):
    chart_buf = StringIO()
    plot._write_value(chart_buf, Series([nan, 2.0, 3.0]))
    assert chart_buf.getvalue() == "[[0,null],[1,2.0],[2,3.0]]"


def test_PlotBase_write_value_Series_with_None(plot):
    chart_buf = StringIO()
    plot._write_value(chart_buf, Series([None, 2.0, 3.0]))
    assert chart_buf.getvalue() == "[[0,null],[1,2.0],[2,3.0]]"


def test_PlotBase_write_value_Index(plot):
    chart_buf = StringIO()
    plot._write_value(chart_buf, Index([1, 2, 3]))
    assert chart_buf.getvalue() == "[1,2,3]"
