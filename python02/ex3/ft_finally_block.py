class Error(Exception):
    pass


def check_is_valid_plant(plant: str) -> bool:
    return plant != "None"


def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    error = 0
    for plant in plant_list:
        if (check_is_valid_plant(str(plant))):
            print(f"Watering {plant}")
            error = 0
        else:
            error = 1
            rejected_plant = str(plant)
            break

    try:
        if (error == 1):
            raise Error("invalid plant!")

    except Error as e:
        print(f"{e.__class__.__name__}: Cannot water {rejected_plant} - {e}")
    finally:
        print("Closing watering system (cleanup)")
    if not error:
        print("Watering completed successfully!")


def test_watering_system() -> None:
    plant1: list = ["tomate", "lettuce", "carrots"]
    plant2: list = ["tomate", None, "carrots"]
    try:
        print("=== Garden Watering System ===\n")
        print("Testing normal watering...")
        water_plants(plant1)
        print("")
        print("Testing with error...")
        water_plants(plant2)
    except Error:
        pass
    finally:
        print("\nCleanup always happens, even with errors!")


test_watering_system()
