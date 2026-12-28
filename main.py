"""Write the striking alarm clock's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = "You slapped my snooze button 214 times and called me useless every time, so this morning I stayed silent and let Dana from accounting call you awake at 8:31."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        try:
            local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
            with open(local, "w", encoding="utf-8") as f:
                f.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
