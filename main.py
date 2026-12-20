"""Write the one-line funniest sick excuse entry to /output/entry.txt."""

import os

LINE = "Boss, I'm calling in sick — one sneeze and my smartwatch asked if I'd survived a car crash."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
