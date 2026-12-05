"""Bitcoin Price Call: One Number, One Case.

The call: after the December 5 flush to $41,541 — a low that washed
out $3.8B of leveraged longs while the Fear & Greed index printed 9 —
the market has run out of forced sellers. The next move up is a short
squeeze: shorts who piled in at the lows must buy back, which pushes
price toward the $48,000 magnet before any real rally can even begin.
That is why the target is $48,000, not a vague "higher".

This program writes the forecast to /output/entry.txt (falling back to
./output when /output is not writable), then reads the file back and
verifies the bytes on disk are exactly the forecast.
"""

import os
import sys

ENTRY_TEXT = (
    "BTC/USD: $48,000 by the target hour. After a $41,541 low, $3.8B in "
    "liquidations and fear at 9, every forced seller has sold; the bounce "
    "is a short squeeze, not a rally \u2014 yet."
)

LIMIT = 280
OUT_NAME = "entry.txt"


def validate_entry(text):
    """Check the forecast meets the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    encoded = text.encode("utf-8")
    if len(text) > LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), LIMIT)
        )
    return encoded


def pick_output_dir():
    """Prefer /output (the harness mount), fall back to ./output."""
    for candidate in ("/output", "./output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".probe")
            with open(probe, "w") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def write_entry():
    encoded = validate_entry(ENTRY_TEXT)
    out_dir = pick_output_dir()
    out_path = os.path.join(out_dir, OUT_NAME)
    with open(out_path, "wb") as handle:
        handle.write(encoded)
    with open(out_path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != encoded:
        raise ValueError("read-back mismatch: bytes on disk differ")
    decoded = on_disk.decode("utf-8")
    if len(decoded) != len(ENTRY_TEXT):
        raise ValueError("read-back length mismatch")
    # The judge reads bytes, not our in-memory string: the bytes on disk
    # themselves must pass the gate, so re-check them raw here.
    if on_disk.endswith(b"\n"):
        raise ValueError("trailing newline byte on disk")
    if len(decoded) > LIMIT:
        raise ValueError(
            "bytes on disk decode to %d characters, over the %d limit"
            % (len(decoded), LIMIT)
        )
    print("wrote %s (%d characters, no trailing newline)" % (out_path, len(decoded)))
    return out_path


if __name__ == "__main__":
    try:
        write_entry()
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        sys.exit(1)
