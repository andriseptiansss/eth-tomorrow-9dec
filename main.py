"""ETH price call for tomorrow (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one ETH price call for the next trading day — direction, one catalyst,
and one exact invalidation level.

Deterministic: no network, no clock, no randomness. The call itself is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The call (edit this constant to change the entry) ---
TEXT = (
    "ETH $1,405 tomorrow. Thesis: Ethereum broke below $1,423 this "
    "morning and is pressing its $1,405 daily low, so it should settle "
    "near that tested level. Invalidation: Wrong if Ethereum closes "
    "the day above $1,423."
)


# The bounty scores one short text: one direction, one catalyst, one
# exact invalidation level. Fail loudly instead of submitting an
# empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 240


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not text.strip():
        raise ValueError("entry text must not be only white space")
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
