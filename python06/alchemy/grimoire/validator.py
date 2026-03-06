def validate_ingredients(ingredients: str) -> str:
    lst_valid = ["fire", "water", "earth", "air"]
    for s in lst_valid:
        if s in ingredients:
            return f"{ingredients} - VALID"
    return f"{ingredients} INVALID"
