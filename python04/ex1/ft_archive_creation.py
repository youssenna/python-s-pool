def main():
    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    print("Initializing new storage unit: new_discovery.txt")
    file = open(" new_discovery.txt", "w")
    print("Storage unit created successfully...\n")
    print("Inscribing preservation data...")
    line_1 = "[ENTRY 001] New quantum algorithm discovered\n"
    line_2 = "[ENTRY 002] Efficiency increased by 347%\n"
    line_3 = "[ENTRY 003] Archived by Data Archivist trainee\n"
    file.write(line_1)
    print(line_1, end="")
    file.write(line_2)
    print(line_2, end="")
    file.write(line_3)
    print(line_3, end="")
    print("\nData inscription complete. Storage unit sealed")
    file.close()
    print("Archive 'new_discovery.txt' ready for long-term preservation.")


if __name__ == "__main__":
    main()
