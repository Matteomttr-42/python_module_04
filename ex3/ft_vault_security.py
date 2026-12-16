def secure_archive(file_name: str, loot: int, arg: str) -> tuple[bool, str]:
    text: str = ""
    if (loot == 0):
        try:
            with open(file_name, "r+") as file:
                text = file.read()
                return (True, text)
        except (FileExistsError, PermissionError, FileNotFoundError) as error:
            return (False, str(error))
    if (loot == 1):
        try:
            with open(file_name, "w") as file:
                file.write(arg)
                return (True, "Content successfully written to file")
        except (FileExistsError, FileNotFoundError, PermissionError) as error:
            return (False, str(error))
    text = f"Error in value '{loot}': please enter a correct value 0 or 1"
    return (False, text)


def main() -> None:
    print("=== Cyber Archives Security ===")
    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", 0, ""))
    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/passwd", 0, ""))
    print("\nUsing 'secure_archive' to read from a regular file:")
    print(secure_archive("coucou.txt", 0, ""))
    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("coucou.txt", 1,
                         "I write in this file please !"))


if __name__ == "__main__":
    main()
