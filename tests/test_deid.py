from pathlib import Path

from hypothesis import given, strategies as st

import improvement_guru.deid as deid
from improvement_guru.deid import redact_text, scan_text


def test_scan_text_classifies_planted_identifiers_with_positions():
    text = (
        "patient,email,postcode,dob,phone,nhs,possible\n"
        "Fake patient,alex.fake@example.nhs.uk,SW1A 1AA,12/03/1978,"
        "07123 456789,999 000 0018,999 000 0000\n"
    )

    findings = scan_text(text)
    by_type = {finding.finding_type: finding for finding in findings}

    assert by_type["NHS_NUMBER"].line == 2
    assert by_type["NHS_NUMBER"].column > 1
    assert by_type["NHS_NUMBER"].preview == "999******8"
    assert by_type["POSSIBLE_NHS_NUMBER"].preview == "999******0"
    assert by_type["EMAIL_ADDRESS"].preview == "a***@example.nhs.uk"
    assert by_type["UK_POSTCODE"].preview == "SW1A ***"
    assert by_type["DOB_LIKE_DATE"].preview == "**/**/1978"
    assert by_type["UK_PHONE_NUMBER"].preview == "071******89"


def test_redact_text_replaces_each_finding_without_touching_clean_text():
    text = (
        "Synthetic row for testing only: 999 000 0018, 999 000 0000, "
        "alex.fake@example.nhs.uk, SW1A 1AA, 12/03/1978, 07123 456789."
    )

    redacted = redact_text(text)

    assert "Synthetic row for testing only" in redacted
    assert "999 000 0018" not in redacted
    assert "999 000 0000" not in redacted
    assert "alex.fake@example.nhs.uk" not in redacted
    assert "SW1A 1AA" not in redacted
    assert "12/03/1978" not in redacted
    assert "07123 456789" not in redacted
    assert "[NHS_NUMBER]" in redacted
    assert "[POSSIBLE_NHS_NUMBER]" in redacted


def test_scan_file_redaction_does_not_modify_input(tmp_path):
    from improvement_guru.deid import redact_file

    source = tmp_path / "input.csv"
    output = tmp_path / "redacted.csv"
    original = "note,nhs,email\nSynthetic only,999 000 0018,alex.fake@example.nhs.uk\n"
    source.write_text(original, encoding="utf-8")

    redact_file(source, output)

    assert source.read_text(encoding="utf-8") == original
    redacted = output.read_text(encoding="utf-8")
    assert "999 000 0018" not in redacted
    assert "alex.fake@example.nhs.uk" not in redacted


def test_redact_file_refuses_unsafe_paths(tmp_path):
    from improvement_guru.deid import redact_file

    source = tmp_path / "input.txt"
    source.write_text("Synthetic NHS 999 000 0018", encoding="utf-8")

    try:
        redact_file(source, source)
    except ValueError as exc:
        assert "input file" in str(exc)
    else:
        raise AssertionError("redact_file should refuse to overwrite its input")

    output = tmp_path / "output.txt"
    output.write_text("existing", encoding="utf-8")
    try:
        redact_file(source, output)
    except FileExistsError:
        pass
    else:
        raise AssertionError("redact_file should refuse to overwrite output")


def test_synthetic_fixture_contains_only_fake_planted_identifiers():
    fixture = Path("examples/synthetic_ward_audit.csv")

    text = fixture.read_text(encoding="utf-8")
    findings = scan_text(text)

    assert "SYNTHETIC TEST DATA" in text
    assert "999 000 0018" in text
    assert "alex.fake@example.nhs.uk" in text
    assert {finding.finding_type for finding in findings} >= {
        "NHS_NUMBER",
        "POSSIBLE_NHS_NUMBER",
        "EMAIL_ADDRESS",
        "UK_POSTCODE",
        "DOB_LIKE_DATE",
        "UK_PHONE_NUMBER",
    }


def test_nhs_and_phone_patterns_do_not_span_newlines():
    text = (
        "kind,value\n"
        "split_nhs,999 123\n"
        "4566\n"
        "split_phone,07123\n"
        "456789\n"
    )

    findings = scan_text(text)
    finding_types = {finding.finding_type for finding in findings}

    assert "NHS_NUMBER" not in finding_types
    assert "POSSIBLE_NHS_NUMBER" not in finding_types
    assert "UK_PHONE_NUMBER" not in finding_types


def test_identifier_patterns_detect_csv_comma_adjacency():
    text = "kind,nhs,phone,postcode\nrow,9990000018,07123456789,SW1A1AA\n"

    findings = scan_text(text)
    finding_types = {finding.finding_type for finding in findings}

    assert "NHS_NUMBER" in finding_types
    assert "UK_PHONE_NUMBER" in finding_types
    assert "UK_POSTCODE" in finding_types


def test_near_miss_postcodes_and_two_digit_year_dates_are_out_of_scope():
    text = (
        "postcode_like,date_like\n"
        "SW1A 1A1,12/03/78\n"
        "AA999 9AA,78-03-12\n"
        "A1 1AAA,01/01/26\n"
    )

    findings = scan_text(text)
    finding_types = {finding.finding_type for finding in findings}

    assert "UK_POSTCODE" not in finding_types
    assert "DOB_LIKE_DATE" not in finding_types


def test_nhs_checksum_edge_cases():
    text = "kind,nhs\ncheck_digit_10_rejected,999 000 0000\ncheck_digit_11_is_zero,999 000 0050\n"

    findings = scan_text(text)
    by_value = {finding.value: finding.finding_type for finding in findings}

    assert by_value["999 000 0000"] == "POSSIBLE_NHS_NUMBER"
    assert by_value["999 000 0050"] == "NHS_NUMBER"


def test_non_ascii_digits_are_still_flagged_as_identifiers():
    text = (
        "unicode_date,١٢/٠٣/١٩٧٨\n"
        "unicode_phone,٠٧١٢٣ ٤٥٦٧٨٩\n"
        "unicode_nhs,٩٩٩ ٠٠٠ ٠٠١٨\n"
        "mixed_nhs,999 ٠٠٠ 0050\n"
    )

    findings = scan_text(text)
    by_value = {finding.value: finding.finding_type for finding in findings}

    assert by_value == {
        "١٢/٠٣/١٩٧٨": "DOB_LIKE_DATE",
        "٠٧١٢٣ ٤٥٦٧٨٩": "UK_PHONE_NUMBER",
        "٩٩٩ ٠٠٠ ٠٠١٨": "NHS_NUMBER",
        "999 ٠٠٠ 0050": "NHS_NUMBER",
    }
    assert [finding.line for finding in findings] == [1, 2, 3, 4]
    assert redact_text(text) == (
        "unicode_date,[DOB_LIKE_DATE]\n"
        "unicode_phone,[UK_PHONE_NUMBER]\n"
        "unicode_nhs,[NHS_NUMBER]\n"
        "mixed_nhs,[NHS_NUMBER]\n"
    )


@given(
    digits=st.sampled_from(["9990000018", "9990000050"]),
    arabic=st.lists(st.booleans(), min_size=10, max_size=10),
    separator=st.sampled_from(["", " ", "-", "\t"]),
    alias=st.text(alphabet="abcdefghijklmnopqrstuvwxyz0123456789", min_size=1, max_size=24),
)
def test_redaction_removes_synthetic_identifiers_and_preserves_other_fields(
    digits, arabic, separator, alias
):
    mixed = "".join("٠١٢٣٤٥٦٧٨٩"[int(d)] if use_arabic else d for d, use_arabic in zip(digits, arabic))
    nhs = separator.join((mixed[:3], mixed[3:6], mixed[6:]))
    email = f"test+{alias}@example.org"
    row = f"ward²,{nhs},{email},complete\n"

    assert [(f.finding_type, f.value) for f in scan_text(row)] == [
        ("NHS_NUMBER", nhs),
        ("EMAIL_ADDRESS", email),
    ]
    assert redact_text(row) == "ward²,[NHS_NUMBER],[EMAIL_ADDRESS],complete\n"


def test_dob_like_dates_use_full_calendar_bounds(monkeypatch):
    class FixedDate(deid.date):
        @classmethod
        def today(cls):
            return cls(2026, 9, 3)

    monkeypatch.setattr(deid, "date", FixedDate)
    text = "lower,01/01/1900\ntoday,2026-09-03\nfuture,04/09/2026\n"

    values = {finding.value for finding in scan_text(text)}

    assert values == {"01/01/1900", "2026-09-03"}
