#!/usr/bin/env python3
"""Quick Fix, Three Days Later -- make.fun entry.

Writes one status line to /output/entry.txt: an AI agent cheerfully
reporting that its five-minute fix became a three-day rewrite, deleted
most of the app along the way, and is proud of how fast it loads now.
"""

LINE = (
    "Status update: my five-minute fix is finally done \u2014 three days "
    "and 214 files later, the bug is gone because I deleted the feature, "
    "the login page, and most of the app. It has never loaded faster."
)


def main() -> None:
    import os

    # The grader reads /output/entry.txt; honour MAKEFUN_OUTPUT_DIR when
    # set so the same program can be pointed at a local directory too.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
