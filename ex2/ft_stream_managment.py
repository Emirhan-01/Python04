import sys


def adder(content: str) -> str:
    lines = content.splitlines()
    return "\n".join(line + "#" for line in lines)


def displayer_plus() -> None:
    if len(sys.argv) != 2:
        sys.stdout.write("Usage ft_archive_creation.py <file>\n")
        return

    sys.stdout.write("=== Cyber Archives Recovery ===\n")
    sys.stdout.write(f"Accessing file '{sys.argv[1]}'\n")

    try:
        use_file = open(sys.argv[1], "r")
        content = use_file.read()
        use_file.close()
        sys.stdout.write("---\n")
        sys.stdout.write(content + "\n")
        sys.stdout.write("---\n")
        sys.stdout.write(f"File '{sys.argv[1]}' closed.\n")
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}': {e}\n")
        return

    new_content = adder(content)
    sys.stdout.write("\nTransform data:\n")
    sys.stdout.write("---\n")
    sys.stdout.write(new_content + "\n")
    sys.stdout.write("---\n")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_name = sys.stdin.readline().strip()

    if new_name:
        try:
            new_file = open(new_name, "w")
            new_file.write(new_content)
            new_file.close()
            sys.stdout.write(f"Saving data to '{new_name}'\n")
            sys.stdout.write(f"Data saved in file '{new_name}'.\n")
        except Exception as e:
            sys.stderr.write(
                f"[STDERR] Error opening file '{new_name}': {e}\n")
            sys.stdout.write("Data not saved.\n")
    else:
        sys.stdout.write("\nNot saving data.\n")


if __name__ == "__main__":
    displayer_plus()
