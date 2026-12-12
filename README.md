*This project has been created as part of the curriculum by mamatter.*

# Data Archivist

**Digital Preservation in the Cyber Archives**

## Description

Data Archivist is a Python project (version 3.0). It builds on the previous
projects and teaches **file operations** and **data streams**. The goal is to
read, transform, and save data safely, and to handle errors without crashing.

The project is made of four exercises (0 to 3). Each exercise improves the
code of the previous one:

- Read a file given on the command line
- Transform its content and save it to a new file
- Use the standard streams (`stdin`, `stdout`, `stderr`)
- Use a context manager (`with`) for safe file handling

## Requirements

- Python 3.10 or higher
- `flake8` (code style linter)
- `mypy` (static type checker, required for all exercises)

Install the tools with:

```bash
pip install flake8 mypy
```

## Project Structure

```
.
├── README.md
├── ex0/
│   └── ft_ancient_text.py
├── ex1/
│   └── ft_archive_creation.py
├── ex2/
│   └── ft_stream_management.py
└── ex3/
    └── ft_vault_security.py
```

## Exercises Overview

| Ex. | File | Concept Practiced | Authorized |
|-----|------|-------------------|------------|
| 0 | `ft_ancient_text.py` | Reading a file, command-line argument, error handling (missing or inaccessible file) | `import sys`, `sys.argv`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.close()`, `print()` |
| 1 | `ft_archive_creation.py` | Transforming data, writing a new file, user input | Same as ex0, plus `io.write()` and `input()` |
| 2 | `ft_stream_management.py` | Standard streams (`stdin`, `stdout`, `stderr`), input without `input()` | `sys.stdin`, `sys.stdout`, `sys.stderr`, `open()`, `io.read()`, `io.readline()`, `io.write()`, `io.flush()`, `io.close()`, `print()`, ... |
| 3 | `ft_vault_security.py` | Context manager (`with`), function returning a tuple `(success, message)` | `open()`, `read()`, `write()`, `print()` |

## Usage

Run each exercise from its own directory. You need a text file to test the
programs. For example, create a file named `ancient_fragment.txt` with a few
lines of text.

```bash
cd ex0
python3 ft_ancient_text.py ancient_fragment.txt
```

If no file name is given, the program shows a usage message. If the file does
not exist or cannot be read, the program shows an error message and does not
crash.

```bash
cd ex1
python3 ft_archive_creation.py ancient_fragment.txt
```

```bash
cd ex2
python3 ft_stream_management.py ancient_fragment.txt
```

```bash
cd ex3
python3 ft_vault_security.py
```

## Coding Standards

- Python 3.10+ only.
- The code must respect the `flake8` standards.
- All functions and methods must have type hints, checked with `mypy`.
- Each exercise is in its own file and its own directory.
- Handle exceptions gracefully. The programs must not crash.
- The `with` statement must **not** be used before exercise 3.
- Allowed types: `str`, `int`, `float`, `list`, `dict`, `set`, `tuple`.
- The output may be customized, but the main structure and the important
  information must stay the same.

## Checking Your Work

Run the linter on all files:

```bash
flake8 .
```

Run the type checker on all files:

```bash
mypy --strict .
```

## Resources

- [Python tutorial: Reading and Writing Files](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files)
- [Python built-in function `open()`](https://docs.python.org/3/library/functions.html#open)
- [Python `io` module](https://docs.python.org/3/library/io.html)
- [Python `sys` module (`argv`, `stdin`, `stdout`, `stderr`)](https://docs.python.org/3/library/sys.html)
- [Python `with` statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement)
- [Python errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 484 – Type Hints](https://peps.python.org/pep-0484/)
- [flake8 documentation](https://flake8.pycqa.org/)
- [mypy documentation](https://mypy.readthedocs.io/)

### Use of AI

AI was used as a readme assistant only. All code was written, tested, and reviewed by the author, who is
able to explain every line during the evaluation.

## Author

[Matteomttr](https://github.com/Matteomttr) – `mamatter`
