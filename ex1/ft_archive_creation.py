from sys import argv


def adder(content: str) -> str:
    lines = content.splitlines()
    new_content = "\n".join(line + "#" for line in lines)
    return new_content


def displayer_plus() -> None:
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

        print("\nTransform data:")
        print("---\n")
        new_content = adder(content)
        print(new_content)
        print("---")

        new_name = input("Enter new file name (or empty): ")
        if new_name:
            new_file = open(new_name, "w")
            new_file.write(new_content)
            new_file.close()
            print(f"Saving data to '{new_name}'.")
            print(f"Data saved in file '{new_name}'.")
        else:
            print("Not saving data.")
    except EOFError:
        print("\nNot saving data.")
    except Exception as e:
        print(f"Error opening file '{argv[1]}': {e}")


if __name__ == "__main__":
    displayer_plus()
