import os

LINE = (
    "Sorry, at 7:42 my neighbor Mr. Chen locked himself out in a towel; "
    "I lent him my pants and had to go home for a second pair."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
