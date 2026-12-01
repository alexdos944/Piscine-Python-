import sys


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        f = open(sys.argv[1])
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{sys.argv[1]}': {e}\n")
        return
    print("---")
    print()
    try:
        content = f.read()
        print(content)
    except ValueError as e:
        sys.stderr.write(f"[STDERR] Error reading file '{sys.argv[1]}': {e}\n")
        return
    finally:
        f.close()
    print("---")
    print(f"File '{sys.argv[1]}' closed.")
    print()
    print("Transform data:")
    print("---\n")
    new = ""
    for line in content.splitlines():
        new += f"{line}#\n"
    print(new)
    print("---")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    name = sys.stdin.readline().strip()
    if not name:
        print("Not saving data.")
    else:
        print(f"Saving data to '{name}'")
        try:
            out = open(name, "w")
        except OSError as e:
            sys.stderr.write(f"[STDERR] Error opening file '{name}': {e}\n")
            print("Data not saved.")
            return
        out.write(new)
        out.close()
        print(f"Data saved in file '{name}'.")


if __name__ == "__main__":
    main()
