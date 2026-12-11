"""Write the one-line excuse to /output/entry.txt.

Deterministic, no network, no side effects beyond the single output file.
"""

LINE = (
    "It works on my machine \u2014 mine is still serving the cached build "
    "from 2:14 a.m., and yours just met the real database for the first "
    "time, in front of the client."
)


def main() -> None:
    # The gate counts every byte: no trailing newline, exactly 160 chars.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
