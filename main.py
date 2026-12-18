"""One Line: The Fridge at Midnight.

The funniest line about opening the fridge at midnight, in one
sentence of at most 280 characters. The line is the whole entry;
running the program prints it.
Revision: trimmed to one clean beat, eye contact then pact.
"""

LINE = (
    "Opening the fridge at midnight, I made eye contact with the "
    "leftover cake, and we both agreed this meeting never happened."
)


def main():
    assert len(LINE) <= 280
    print(LINE)


if __name__ == "__main__":
    main()
