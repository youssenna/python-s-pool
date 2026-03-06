def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> str:
    if (plant_name == ""):
        raise ValueError(" Plant name cannot be empty!")
    if water_level > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")
    if water_level < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")
    if sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    if sunlight_hours > 12:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too "
                         f"high (max 12)")
    return f"Plant \'{plant_name}\' is healthy!"


def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===\n")

    # Testing with good values (should work fine)
    print("Testing good values...")
    print(check_plant_health("tomato", 1, 12))

    # Testing with bad plant name (should raise ValueError)
    try:
        print("\nTesting empty plant name...")
        check_plant_health("", 'w', 12)
    except ValueError as e:
        print(f"Error: {e}")

    # Testing with bad water level (should raise ValueError)
    try:
        print("\nTesting bad water level...")
        check_plant_health("tomato", 4, 12)
    except ValueError as g:
        print(f"Error: {g}")

    # Testing with bad sunlight hours (should raise ValueError)
    try:
        print("\nTesting bad sunlight hours...")
        check_plant_health("tomato", 1, 0)
    except ValueError as e:
        print(f"Error: {e}")

    print("\nAll error raising tests completed!")


test_plant_checks()
