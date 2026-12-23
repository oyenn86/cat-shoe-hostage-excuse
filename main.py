"""Write the one-line late excuse to the grader's output file."""

import os

EXCUSE = (
    "Sorry I'm late: my cat turned my warm shoes into a heated throne, "
    "and her unblinking stare just adjourned our 9 a.m. meeting until nap time ends."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
