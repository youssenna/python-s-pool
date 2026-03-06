"""
Docstring for ex7.ft_seed_inventory

The garden coordinator needs to track seed inventory with precise data
types. this function named ft_seed_inventory manages seed packets,
displaying information about different seed types and quantities
"""


def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    if (unit == "packets"):
        last_str = "packets available"
        print(f"{seed_type.capitalize()} seeds: {quantity} {last_str}")
    elif unit == "grams":
        last_str = "grams total"
        print(f"{seed_type.capitalize()} seeds: {quantity} {last_str}")
    elif unit == "area":
        last_str = "square meters"
        print(f"{seed_type.capitalize()} seeds: covers {quantity} {last_str}")
    else:
        print("Unknown unit type")
