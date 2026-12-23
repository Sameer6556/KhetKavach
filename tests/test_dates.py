import time

import pytest

import app  # noqa: F401  (sets the time zone)


@pytest.mark.skipif(not hasattr(time, "tzset"), reason="Windows has no tzset")
def test_today_is_the_indian_date():
    assert time.strftime("%z") == "+0530"
