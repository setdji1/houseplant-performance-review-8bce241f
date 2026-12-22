import os

ENTRY = (
    "Rating: Meets Expectations (barely) — survived your three-week holiday "
    "on bathroom humidity, was rotated only for guests, and still "
    "outperformed the succulent you called unkillable. PIP avoided."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
