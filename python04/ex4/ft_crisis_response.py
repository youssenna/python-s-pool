def main():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    print("CRISIS ALERT: Attempting access to 'lost_archive.txt'...")
    try:
        with open('lost_archive.txt', 'r'):
            pass
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable")
    try:
        print("\nCRISIS ALERT: Attempting access to 'classified_data.txt'...")
        with open('/classified_data.txt', 'w'):
            pass
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    print("STATUS: Crisis handled, security maintained")

    try:
        print("\nROUTINE ACCESS: Attempting access to "
              "'standard_archive.txt'...")
        with open("standard_archive.txt", "r") as file:
            file.read()
            print("SUCCESS: Archive recovered - ``Knowledge preserved for "
                  "humanity''")
            print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")

    print("\nAll crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
