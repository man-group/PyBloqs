from pybloqs.util import Cfg, cfg_to_css_string


def test_merged_css_keeps_shorthand_before_longhand():
    base = Cfg(margin="0", margin_left="1px", padding="2px")
    changes = Cfg(margin_left="3px", padding_left="4px")
    assert cfg_to_css_string(base.override(changes)) == "margin:0;margin-left:3px;padding:2px;padding-left:4px"
    assert cfg_to_css_string(base.inherit(changes)) == "margin:0;margin-left:1px;padding:2px;padding-left:4px"


def test_nested_merge_preserves_order_and_precedence():
    base = Cfg(style=Cfg((str(i), i) for i in range(12)))
    result = base.override(Cfg(style=Cfg({"3": 42, "extra": 9})))
    assert list(result.style) == list(base.style) + ["extra"]
    assert result.style["3"] == 42
    assert base.style["3"] == 3
