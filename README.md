# Python File Integrity Checker

A beginner-friendly Python cybersecurity project that calculates the **SHA-256 hash** of a file. A file's hash can help you notice unexpected changes when you compare it with a previously recorded, trusted hash.

## Features

- Calculates a file's SHA-256 hash.
- Reads files in small chunks, so it can handle large files.
- Handles missing files and common access errors.
- Uses only Python's standard library.

## Requirements

- Python 3
- No external packages required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python file_integrity_checker.py
   ```

4. Enter the path to the file you want to check.

## Example output

```text
Enter the file path: notes.txt

File Integrity Check
--------------------
File: notes.txt
SHA-256: <64-character SHA-256 hash>
```

The hash shown above is an illustrative placeholder; your file will produce its own hash.

## How it works

The program reads the file as bytes, passes the data to Python's SHA-256 hashing function, and prints the resulting hexadecimal digest.

**Important:** This version calculates and displays a hash. It does not automatically store a trusted original hash or compare two versions. To check for changes, save the original hash securely and compare it with a new hash later.

## Learning outcomes

- File handling in Python
- Hashing with `hashlib`
- Basic exception handling
- A practical introduction to file integrity

## License

This project is shared under the MIT License. See [LICENSE](LICENSE).
