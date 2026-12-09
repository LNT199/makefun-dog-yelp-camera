"""A dog's one-line Yelp review of the treat camera on the wall.

Writes exactly one line of text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry = (
        "★★★★★ The camera on the wall watches me all day "
        "and drops a biscuit when I am good. Five stars — "
        "I have never once been good, and it keeps paying."
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
