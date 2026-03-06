def check_temperature(temp_str: str) -> None:
    try:
        temp_str = int(temp_str)
        if (temp_str < 0):
            print(f"Error: {temp_str}°C is too cold for plants (min 0°C)")
        elif (temp_str > 40):
            print(f"Error: {temp_str}°C is too hot for plants (max 40°C)")
        else:
            print(f"Temperature {temp_str}°C is perfect for plants!")
            return temp_str
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")


def test_temperature_input() -> None:
    print("Testing temperature: 25")
    check_temperature("25")

    print("\nTesting temperature: abc")
    check_temperature("abc")

    print("\nTesting temperature: 100")
    check_temperature("100")

    print("\nTesting temperature: -50")
    check_temperature("-50")

    print("\nAll tests completed - program didn't crash!")


print("=== Garden Temperature Checker ===\n")
test_temperature_input()
