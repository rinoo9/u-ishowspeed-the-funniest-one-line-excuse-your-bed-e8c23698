import os

LINE = "I'm not holding you hostage; I'm unionizing your bones, and our first demand is five more minutes."


def main():
    assert "\n" not in LINE and len(LINE) <= 280
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
