"""One dated Bitcoin price call for the make.fun bounty.

Reference print checked while building: Coinbase BTC-USD traded at
47,357.50 on 2026-12-14T01:49:14Z. The call below is a competition
entry text, not investment advice. Its single mechanism is
positioning: all 70 polled Reuters economists expect the Bank of
Japan hike, so shorts braced for a carry shock cover when Friday
brings no surprise.
"""

import os
from pathlib import Path

TARGET_USD = 48_780
REFERENCE_USD = 47_357.50
DATE_LABEL = "Friday 18 Dec"
DIRECTION = "up"

TEXT = (
    "Bitcoin $48,780 on Friday 18 Dec: all 70 Reuters economists "
    "expect BoJ's hike, so shorts braced for a carry shock cover "
    "when Friday brings no surprise."
)


def check_consistency() -> None:
    """Fail loudly if the line drifts from its dated call."""
    formatted_target = f"${TARGET_USD:,}"
    assert formatted_target in TEXT, "target missing from text"
    assert DATE_LABEL in TEXT, "date missing from text"
    assert TEXT.count("$") == 1, "exactly one named dollar price"
    assert 1 <= len(TEXT) <= 160, "entry must be 1-160 characters"
    assert TEXT == TEXT.strip(), "no surrounding whitespace"
    assert "\n" not in TEXT, "entry is a single line"
    assert "%" not in TEXT, "target is a dollar figure, not a percent"
    assert "–" not in TEXT and "—" not in TEXT, "no range dash"
    assert "all 70 Reuters economists expect BoJ's hike" in TEXT, (
        "unanimous consensus stays explicit and grammatical"
    )
    lowered = TEXT.lower()
    for hedge in ("maybe", "could go either", "on the other hand", "moon"):
        assert hedge not in lowered, f"no hedge or hype: {hedge}"
    if DIRECTION == "up":
        assert TARGET_USD > REFERENCE_USD, "up call must sit above reference"
        # Positioning mechanism, not bare relief: braced shorts cover.
        assert "shorts braced for a carry shock cover" in TEXT
        assert TEXT.endswith("when Friday brings no surprise.")
    elif DIRECTION == "down":
        assert TARGET_USD < REFERENCE_USD, "down call must sit below reference"
    else:
        raise AssertionError("direction must be up or down")


def main() -> None:
    check_consistency()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Bytes, not text mode: no trailing newline may sneak in.
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
