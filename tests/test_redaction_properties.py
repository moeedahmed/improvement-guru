"""Independent calendar and overlap checks using only synthetic inputs."""
from datetime import date

from hypothesis import given, settings, strategies as st

from improvement_guru.deid import redact_text, scan_text


@settings(derandomize=True)
@given(st.dates(min_value=date(1900, 1, 1), max_value=date(2025, 12, 31)),
       st.sampled_from(["%d/%m/%Y", "%Y-%m-%d"]), st.integers(1, 5))
def test_dated_rows(day, pattern, count):
    value = day.strftime(pattern)
    source = f"test,{value},ok\n" * count
    masked = redact_text(source)
    assert masked == "test,[DOB_LIKE_DATE],ok\n" * count
    assert [(f.line, f.column) for f in scan_text(source)] == [(i + 1, 6) for i in range(count)]
    assert redact_text(masked) == masked


@settings(derandomize=True)
@given(st.text("0123456789", min_size=7, max_size=7), st.sampled_from(["", "x", "test+"]))
def test_email_with_embedded_test_number(tail, prefix):
    # The ten-digit test number is itself a match. Neither part of the
    # enclosing address should survive the overlap resolution.
    value = f"{prefix}999{tail}@example.invalid"
    row = f"note,{value},keep"
    assert redact_text(row) == "note,[EMAIL_ADDRESS],keep"
    assert [f.value for f in scan_text(row)] == [value]
