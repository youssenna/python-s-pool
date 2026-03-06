from .elements import create_fire, create_earth, create_air, create_water


fire_result = create_fire()
earth_result = create_earth()
water_result = create_water()
air_result = create_air()


def healing_potion() -> str:
    return f"Healing potion brewed with {fire_result} and {water_result}"


def strength_potion() -> str:
    return f"Strength potion brewed with {earth_result} and {fire_result}"


def invisibility_potion() -> str:
    return f"Invisibility potion brewed with {air_result} and {water_result}"


def wisdom_potion() -> str:
    return "Wisdom potion brewed with all elements: [all_four_results]"
