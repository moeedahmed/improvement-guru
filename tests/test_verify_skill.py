"""Keep the targeted-tests table in the verify skill aligned with tests/."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
VERIFY_SKILL = ROOT / ".claude" / "skills" / "verify" / "SKILL.md"
TEST_FILE_RE = re.compile(r"tests/test_[a-zA-Z0-9_]+\.py")


def _targeted_table_text() -> str:
    text = VERIFY_SKILL.read_text(encoding="utf-8")
    _, after_heading = text.split("## While working", 1)
    section = after_heading.split("\n## ", 1)[0]
    table_lines = [line for line in section.splitlines() if line.startswith("|")]
    assert table_lines, "targeted-tests table missing from verify skill"
    return "\n".join(table_lines)


def test_verify_skill_targeted_table_lists_every_test_file():
    table = _targeted_table_text()
    listed = set(TEST_FILE_RE.findall(table))
    actual = {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / "tests").glob("test_*.py")
    }

    missing = sorted(actual - listed)
    stale = sorted(listed - actual)

    assert not missing, f"test files missing from verify skill targeted-tests table: {missing}"
    assert not stale, f"stale test files in verify skill targeted-tests table: {stale}"
