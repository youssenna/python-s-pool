import alchemy.elements


def main() -> None:
    print("=== Sacred Scroll Mastery ===\n")

    print("alchemy.elements.create_fire(): ", end="")
    print(alchemy.elements.create_fire())

    print("alchemy.elements.create_water(): ", end="")
    print(alchemy.elements.create_water())

    print("alchemy.elements.create_earth(): ", end="")
    print(alchemy.elements.create_earth())

    print("alchemy.elements.create_air(): ", end="")
    print(alchemy.elements.create_air())

    print("\nTesting package-level access (controlled by __init__.py):")

    print("alchemy.create_fire(): ", end="")
    print(alchemy.create_fire())

    print("alchemy.create_water(): ", end="")
    print(alchemy.create_water())

    print("alchemy.create_earth(): ", end="")
    try:
        print(alchemy.create_earth())
    except AttributeError as e:
        print(f"{e.__class__.__name__} - not exposed")

    print("alchemy.create_air(): ", end="")
    try:
        print(alchemy.create_air())
    except AttributeError as e:
        print(f"{e.__class__.__name__} - not exposed")

    print("\nPackage meradata:")
    print(f"Version: {alchemy.__version__}")
    print(f"Author: {alchemy.__author__}")


if __name__ == "__main__":
    main()
