import hashlib
from pathlib import Path


def calculate_sha256(file_path):
    """Return the SHA-256 hash of a file, or None if it cannot be read."""
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)
        return sha256.hexdigest()
    except FileNotFoundError:
        print("Error: File not found.")
    except PermissionError:
        print("Error: Permission denied.")
    except OSError as error:
        print(f"Error: Could not read file: {error}")

    return None


def main():
    file_path = input("Enter the file path: ").strip().strip('"')
    file_hash = calculate_sha256(file_path)

    if file_hash:
        print("\nFile Integrity Check")
        print("--------------------")
        print(f"File: {Path(file_path).name}")
        print(f"SHA-256: {file_hash}")
        print("\nSave this hash somewhere safe. You can compare it later")
        print("with a newly calculated hash to check whether the file changed.")


if __name__ == "__main__":
    main()
