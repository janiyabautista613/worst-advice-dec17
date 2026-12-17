import os

LINE = 'My cousin said, "Charge the couch, future you will handle it" — future me is now in a one-line contest chasing $2 to pay it off.'


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
