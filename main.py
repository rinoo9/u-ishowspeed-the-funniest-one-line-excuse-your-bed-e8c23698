import os

EXCUSE = "I'm not holding you hostage; I'm unionizing your bones, and our first demand is five more minutes."


def emit():
    assert len(EXCUSE) <= 280 and "\n" not in EXCUSE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    emit()
