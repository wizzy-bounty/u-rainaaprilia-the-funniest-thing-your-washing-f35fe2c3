import os

ENTRY = "That isn't a full load; it's another wet family reunion in my drum."


def write_entry() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
