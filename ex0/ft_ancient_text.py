import sys
import typing


def print_file(text: str) -> None:
    print("---\n")
    print(text)
    print("\n---")


def main() -> None:
    if (len(sys.argv) < 2):
        print("Usage: ft_ancient_text.py <file>")
        return
    if (len(sys.argv) > 2):
        print("Error: too many arguments")
        return
    print("=== Cyber Archives Recovery ===")
    try:
        print(f"Accessing file '{sys.argv[1]}'")
        file: typing.IO[str] = open(sys.argv[1], "r+")
        text: str = file.read()
        print_file(text)
    except (PermissionError, FileNotFoundError) as error:
        print(f"Error opening file '{sys.argv[1]}': {error}")
    else:
        file.close()
        print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    main()
