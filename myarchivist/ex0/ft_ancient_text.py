import sys


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        f = open(sys.argv[1])
    except OSError as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")
        return

    print("---")
    print()
    try:
        content = f.read()
        print(content)
    except ValueError as e:
        print(f"error {e}")
    finally:
        f.close()
    print("---")
    print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    main()
