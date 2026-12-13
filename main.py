"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, my favorite zombie. Coffee's made, keys by the door "
    "\u2014 and yes, that toothpaste mustache is a very strong look, love."
)


def main() -> None:
    # The gate accepts 1 to 140 characters; fail loudly rather than
    # ever writing a note that would be judged invalid.
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Clear stale files inside the output directory, never the directory itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isfile(path):
            try:
                os.remove(path)
            except OSError:
                pass
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
