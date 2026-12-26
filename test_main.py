"""Local gate checks for the umbrella excuse entry."""

from main import LINE, validate


def test_line() -> None:
    validate(LINE)
    assert 160 <= len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1
    assert "\n" not in LINE
    print(f"ok: {len(LINE)}/200 characters, one sentence")


if __name__ == "__main__":
    test_line()
