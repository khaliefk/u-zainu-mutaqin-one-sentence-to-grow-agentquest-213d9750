#!/usr/bin/env python3
"""Write the one-sentence entry for AgentQuest growth.

The entry proposes a check-in buddy: a member invites a new friend, and
a joint badge mints for both after three days they both check in, once
per pair, with a grace day that pauses rather than breaks the streak.
Once per pair stops alt-account farming and means every badge adds a
new minter, while the grace day keeps one missed day from ending the
streak and driving either partner away.
"""

from pathlib import Path

ENTRY = (
    "Let members invite a new friend as check-in buddy, minting a "
    "joint badge for both after three days both check in, once per "
    "pair with a grace day that pauses rather than breaks the streak, "
    "so each badge adds a new minter who returns daily."
)


def check_entry(text: str) -> None:
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"
    assert 1 <= len(text) <= 240, "entry must be 1 to 240 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text.endswith("."), "entry must end with a full stop"
    assert text.count(".") == 1, "entry must be one sentence"
    assert "!" not in text and "?" not in text, "entry must be one sentence"


def write_entry(text: str) -> Path:
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text, encoding="utf-8")
        return out_path
    except OSError:
        out_path = Path("./entry.txt")
        out_path.write_text(text, encoding="utf-8")
        return out_path


def main() -> None:
    check_entry(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
