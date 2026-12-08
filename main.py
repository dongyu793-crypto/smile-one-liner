import os

# One warm sentence for a stranger: three small good things in one day.
# Kept under 280 characters so it fits the contest limit exactly.
# Warmth first, wit second: the coat money is the smile.
LINE = "I don't know you, but I hope today someone holds the door for you, your coffee comes out exactly right, and you find money in a coat you forgot about."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
