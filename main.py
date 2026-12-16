"""Write the bed's one-line excuse to entry.txt in the output directory."""

import os

ENTRY = (
    "You hit snooze at 6:42, so I renewed your lease for nine minutes "
    "and I'm collecting the rent in drool."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
