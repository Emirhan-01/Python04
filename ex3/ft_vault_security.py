
def secure_archive(
        filename: str, action: str = "read", content: str | None = None
        ) -> tuple[bool, str]:
    try:
        if action == "read":
            with open(filename, "r") as f:
                data = f.read()
            return (True, data)
        elif action == "write":
            if content is None:
                return (False, "No content provided to write")
            with open(filename, "w") as f:
                f.write(content)
            return (True, "Content successfully written to file")
        else:
            return (False, f"Unknown action: {action}")
    except Exception as e:
        return (False, str(e))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("none_file.txt"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("lockfile.txt"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    print(secure_archive("test.txt"))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("test.txt", "write", "\nWriting Success!!!"))
