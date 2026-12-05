"""The Headline From Crypto's Last Day v3 (Akun 2): one headline line.

Entry (3 short sentences, staccato, punch last): Ethereum's final
block takes 14 seconds, 3.2 million wallets go dark at once, and
one validator keeps nodding out of habit. Newspaper voice, concrete
numbers, dark humor. Gate: 1-200 chars. Stdlib only.

Revision: entry now goes through write_entry(), which validates the
line first (single line, gate length), writes the file, then reads it
back and compares bytes so a truncated write can never pass silently.
"""

import os

ENTRY = (
    "Ethereum's final block took 14 seconds to confirm. "
    "3.2 million wallets went dark at once. "
    "One validator kept nodding."
)
GATE_MIN, GATE_MAX = 1, 200


def write_entry(text, out_dir):
    if "\n" in text:
        raise ValueError("headline must be one line")
    if not text.strip() or not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError("headline fails the gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError("read-back mismatch")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, out_dir)


if __name__ == "__main__":
    main()
