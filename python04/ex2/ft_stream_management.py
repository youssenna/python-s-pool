import sys


def main():
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    id = input("Input Stream active. Enter archivist ID: ")
    report = input("Input Stream active. Enter status report: ")
    print("")
    sys.stdout.write("[STANDARD] Archive status from "
                     f"{id}: {report}\n")
    sys.stderr.write("[ALERT] System diagnostic: Communication channels "
                     "verified\n")
    print("[STANDARD] Data transmission complete")

    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    main()
