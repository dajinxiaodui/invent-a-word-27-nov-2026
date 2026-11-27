"""Entry for make.fun 'Invent a Word We Need' (u-deranalabs-invent-a-word-we-need-17a020e0).

Writes one freshly coined English word with a one-line definition to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic,
no network, no randomness. The file holds exactly the line, with no
trailing newline, so the gate counts only the line's characters.
"""

import os

LINE = "tabnesia (n.): opening a new browser tab and forgetting, before it loads, what you meant to search for."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
