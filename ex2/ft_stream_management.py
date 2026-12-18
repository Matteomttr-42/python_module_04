import sys
import typing


def print_file(text: str) -> None:
    print("---\n")
    print(text)
    print("\n---")


def get_data() -> str:
    text: str = ""
    try:
        print(f"Accessing file '{sys.argv[1]}'")
        file: typing.IO[str] = open(sys.argv[1], 'r')
        text = file.read()
        print_file(text)
    except (FileNotFoundError, PermissionError) as error:
        print(f"[STDERR] Error opening file '{sys.argv[1]}': {error}",
              file=sys.stderr)
        text = ""
    else:
        file.close()
        print(f"File '{sys.argv[1]}' closed.")
    return text


def push_data(text: str) -> None:
    file_name: str = ""
    try:
        print("Enter new file name (or empty): ", end=' ', flush=True)
        file_name = sys.stdin.readline().strip()
        if not file_name:
            print("Not saving data.")
            return
        print(f"Saving data to '{file_name}'")
        file: typing.IO[str] = open(file_name, 'w')
        file.write(text)
    except (FileNotFoundError, PermissionError) as error:
        print(f"[STDERR] Error opening file '{file_name}': {error}",
              file=sys.stderr)
        print("Data not saved.")
    else:
        print(f"Data saved in file '{file_name}'.")


def main() -> None:
    if (len(sys.argv) < 2):
        print("Usage: ft_ancient_text.py <file>")
        return
    if (len(sys.argv) > 2):
        print("Error: too many arguments")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    data: str = get_data()
    if (data == ""):
        print(f"[STDERR] Error read file '{sys.argv[1]}':"
              "No data in this file.")
        return
    data = "\n".join(line + "#" for line in data.splitlines())
    print("\nTransform data:")
    print_file(data)
    push_data(data)


if __name__ == "__main__":
    main()
