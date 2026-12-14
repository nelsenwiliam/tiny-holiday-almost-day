"""Almost Day: a tiny invented holiday, written to /output/entry.txt."""

import os

HOLIDAY = (
    "Almost Day: finish the last two minutes of something you've been "
    "almost done with for weeks, then take a bow."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
