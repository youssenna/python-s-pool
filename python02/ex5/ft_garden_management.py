
class GardenManager:
    plant_lst = []

    def __init__(self, plant_name: str, water_level: int,
                 sunlight_hours: int) -> None:

        try:
            self.check_plant_name(plant_name)
        except ValueError as e:
            print(f"{e}")
            return
        self.name = plant_name
        self.water_level = water_level
        self.sunlight_hours = sunlight_hours
        print(f"Added {self.name} successfully")
        GardenManager.plant_lst.append(self)

    @staticmethod
    def check_plant_name(name: str) -> None:
        if (name == ""):
            raise ValueError("Error adding plant: Plant name cannot be empty!")

    @staticmethod
    def water_plants(plant_list: list) -> None:
        print("Opening watering system")
        try:
            for plant in plant_list:
                print(f"Watering {plant.name} - success")
        finally:
            print("Closing watering system (cleanup)")

    def plant_health(self) -> str:
        if self.water_level > 10:
            raise ValueError(f"Water level {self.water_level} is "
                             f"too high (max 10)")
        if self.water_level < 1:
            raise ValueError(f"Water level {self.water_level} is "
                             f"too low (min 1)")
        if self.sunlight_hours < 2:
            raise ValueError(f"Sunlight hours {self.sunlight_hours} "
                             f"is too low (min 2)")
        if self.sunlight_hours > 12:
            raise ValueError(f"Sunlight hours {self.sunlight_hours} "
                             f"is too high (max 12)", 3223, 4)
        print(f"{self.name}: healthy (water: {self.water_level}, sun: "
              f"{self.sunlight_hours})")


class GardenError(Exception):
    pass


def test_garden_management() -> None:
    print("=== Garden Management System ===")
    print("\nAdding plants to garden...")
    tomato = GardenManager("tomato", 5, 8)

    lettuce = GardenManager("lettuce", 15, 2)

    empty = GardenManager("", 1, 10)
    empty.check_plant_name("test")

    print("\nWatering plants...")
    try:
        pass
    finally:
        tomato.water_plants(GardenManager.plant_lst)

    print("\nChecking plant health...")
    try:
        tomato.plant_health()
        lettuce.plant_health()
    except ValueError as e:
        print(f"Error checking lettuce: {e}")

    print("\nTesting error recovery...")
    try:
        raise GardenError("Not enough water in tank", 999, 12)
    except GardenError as e:
        print(f"Caught {e.args}: {GardenError}")
    finally:
        print("System recovered and continuing...")

    print("\nGarden management system test complete!")


test_garden_management()
