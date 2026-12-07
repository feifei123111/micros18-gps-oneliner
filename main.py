import os


def build_entry():
    setup = "In 400 feet, turn left onto a road that does not exist."
    punch = "I am confident. I am always confident."
    return setup + " " + punch


ENTRY = build_entry()


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


def main():
    write_entry()


if __name__ == "__main__":
    main()
