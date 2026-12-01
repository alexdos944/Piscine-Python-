import sys


def main() -> None:
    i = range(1, len(sys.argv))
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if len(sys.argv) == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
        for n in i:
            print(f"Argument {n}: {sys.argv[n]}")
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
