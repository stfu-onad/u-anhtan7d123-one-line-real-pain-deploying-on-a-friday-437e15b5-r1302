import os

TEXT = (
    "I deployed on Friday so the bug could spend the weekend meeting "
    "my users before I had to meet it on Monday."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
