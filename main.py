"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt (or $OUTPUT_DIR/entry.txt
for local testing). Pure stdlib only.
"""

import os

ENTRY = (
    "Cancel the $1,000 LUNA market order \u2014 in a month it'll be "
    "worth less than the gas fee."
)

MAX_CHARS = 280


def validate(text):
    """Gate mirror: 1-280 chars, valid UTF-8, exactly one line."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-280 chars, got %d" % len(text))
    if text.strip() == "" or "\n" in text:
        raise ValueError("entry must be one non-blank line")
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))
    return path


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
