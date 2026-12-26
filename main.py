"""One sentence: the excuse a houseplant gives for dying on holiday."""

import os

ENTRY = (
    "I only meant to wilt theatrically so you'd come home feeling guilty, "
    "but you added two extra days in Lisbon and my dramatic pause became "
    "my obituary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
