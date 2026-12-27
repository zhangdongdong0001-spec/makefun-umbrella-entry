# One-sentence umbrella excuse entry for make.fun.
import os

ENTRY = (
    "I didn't break, I resigned: after a hundred drizzles holding your "
    "coffee, bag and dignity, one gust at the bus stop asked for overtime "
    "I never agreed to."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
