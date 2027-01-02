import datetime

from pybloqs.util import dt_epoch_msecs


def test_epoch_accounts_for_offsets_and_subsecond_precision():
    offset = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
    instant = datetime.datetime(1970, 1, 1, 5, 30, 0, 123000, tzinfo=offset)
    assert dt_epoch_msecs(instant) == 123
    assert dt_epoch_msecs(instant.astimezone(datetime.timezone.utc)) == 123
    assert dt_epoch_msecs(datetime.datetime(1969, 12, 31, 23, 59, 59, 999000)) == -1
    assert dt_epoch_msecs(datetime.date(1970, 1, 2)) == 86400000


def test_epoch_normalizes_fractional_offsets_before_rounding() -> None:
    offset = datetime.timezone(datetime.timedelta(microseconds=500))
    instant = datetime.datetime(1970, 1, 1, 0, 0, 0, 100, tzinfo=offset)
    assert dt_epoch_msecs(instant) == -1
    assert dt_epoch_msecs(instant.astimezone(datetime.timezone.utc)) == -1
