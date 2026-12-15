"""A single, serviceable excuse for running behind."""

import os

ENTRY_LINE = "Running late; I used the self-checkout to save time and now need assistance with one banana."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
