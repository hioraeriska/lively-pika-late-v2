"""Write the one-line funniest-excuse entry to entry.txt."""

import os

LINE = (
    "Sorry I'm late: at 8:04 my cat sat on my laptop, emailed my boss "
    "'qqqq', and he replied 'promoted' — HR is drafting the paperwork. "
    "For the cat."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
