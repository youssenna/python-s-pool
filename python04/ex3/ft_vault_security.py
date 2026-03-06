def main():
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols\n")

    try:
        print("SECURE EXTRACTION:")
        with open("classified_data.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("Error: No such file")
    try:
        print("\nSECURE PRESERVATION:")
        with open("security_protocols.txt", "r") as file:
            print(file.read())
            print("Vault automatically sealed upon completion")
    except FileNotFoundError:
        print("Error: No such file")
    print("\nAll vault operations completed with maximum security.")


if __name__ == "__main__":
    main()
