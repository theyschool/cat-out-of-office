"""Cat out-of-office auto-reply.

Writes one short funny line to /output/entry.txt: the out-of-office
email auto-reply a cat sets up while its owner is away on vacation.
"""

LINE = (
    "Your email has been received, sat on, and deemed less important "
    "than this sunbeam. My human is on vacation; they'll handle it "
    "when they return. I won't."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
