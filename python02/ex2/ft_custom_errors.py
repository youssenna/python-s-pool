class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def raise_custom_error(error: str) -> None:
    """
     Raise your custom errors in different situations

    :param error: error type as  a string
    :type error: str
    """
    if (error == "PlantError"):
        raise PlantError("The tomato plant is wilting!")
    elif error == "WaterError":
        raise WaterError("Not enough water in the tank!")


def catch_custom_error() -> None:
    """
    Show how to catch your specific error types
    """
    try:
        print("\nTesting PlantError...")
        raise_custom_error("PlantError")
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    try:
        print("\nTesting WaterError...")
        raise_custom_error("WaterError")
    except WaterError as e:
        print(f"Caught {e.__class__.__name__}: {e}")


def catching_all_error(error_name: str) -> None:
    """
    Demonstrate that catching GardenError catches all garden-related errors

    :param error_name: error type as  a string
    :type error_name: str
    """
    try:
        raise_custom_error(error_name)
    except GardenError as e:
        print(f"Caught a garden error: {e}")


print("=== Custom Garden Errors Demo ===")

catch_custom_error()

print("\nTesting catching all garden errors...")
catching_all_error("PlantError")
catching_all_error("WaterError")
print("\nAll custom error types work correctly!")
