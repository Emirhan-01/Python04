from sys import argv


def displayer() -> None:
    if len(argv) != 2:
        print("Usage ft_ancient_text.py <file>")
        return

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{argv[1]}'")

    try:
        use_file = open(argv[1], "r")
        content = use_file.read()
        use_file.close()
        print("---\n")
        print(content)
        print("---")
        print(f"File '{argv[1]}' closed.")
    except Exception as e:
        print(f"Error opening file '{argv[1]}: {e}'")

displayer()
