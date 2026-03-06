import sys


if __name__ == "__main__":
    print("=== Command Quest ===")
    if (len(sys.argv) == 1):
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {len(sys.argv[1:])}")
        for i, arg in enumerate(sys.argv[1:]):
            print(f"Argument {i + 1}: {arg}")

    print(f"Total arguments: {len(sys.argv)}")
