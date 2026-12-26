"""Writes the coffee machine note to /output/entry.txt.

Sixteen candidates were drafted and cut over three rounds. Aphorisms,
stock sarcasm and slow two-beat setups lost to a reframing: the two
drops are not generosity, they are a loophole for dodging the refill.
Two wording revisions later the note names the culprit first, quotes
their excuse, lands the verdict after a dash, and keeps a polite
"please" on the surface. 104 of 180 characters.
"""

import os

LINE = 'Whoever emptied this: two drops isn\'t "leaving some" — it\'s a loophole. Please refill what you finished.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
