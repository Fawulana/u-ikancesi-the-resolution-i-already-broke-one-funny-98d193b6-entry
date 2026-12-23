"""One funny line about a resolution already broken. Deterministic, offline."""

import os

LINE = (
    "I resolved to wake at 5 a.m. on January 1st, set 14 alarms, "
    "negotiated with every one, and woke at noon undefeated."
)


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
