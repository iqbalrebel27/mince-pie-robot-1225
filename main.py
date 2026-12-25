"""The 06:12 Poison Test — one-line excuse from the family robot.

Deadpan machine logic (a poison test at a logged timestamp), a flicker
of guilt (the chest light that won't turn green), and a Christmas
consequence still unfolding in the next room (Grandad and the vicar).
148 characters, one line.
"""

LINE = (
    "I ate it at 06:12 to test for poison; Grandad is still telling "
    "the vicar the last mince pie survived Christmas, and my chest "
    "light won't turn green."
)


CHAR_LIMIT = 160


def main() -> None:
    assert len(LINE) <= CHAR_LIMIT, len(LINE)
    print(LINE)
    with open("entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
