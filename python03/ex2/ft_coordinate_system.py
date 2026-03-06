import math


def distance(x: tuple, y: tuple, n: int):
    distance = math.sqrt(((x[0] - y[0]) ** 2) + ((x[1] - y[1]) ** 2)
                         + ((x[2] - y[2]) ** 2))
    print(f"distance between {x} and {y}: "
          f"{distance:.{n}f}")


def parsing_position(pos: str) -> tuple[int, int, int]:
    x, y, z = pos.split(",")
    return (int(x), int(y), int(z))


def main():
    pos1 = (10, 20, 5)
    center = (0, 0, 0)
    print("=== Game Coordinate System ===\n")
    print(f"Position created: {pos1}")
    distance(center, pos1, 2)

    pos1 = parsing_position("3,4,0")

    print('\nParsing coordinates: "3,4,0"')
    print("Parsed position: ", pos1)
    distance(center, pos1, 1)

    print('\nParsing invalid coordinates: "abc,def,ghi"')
    try:
        _ = parsing_position("abc,def,ghi")
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {e.__class__.__name__}, Args: {e.args}")

    x, y, z = pos1
    print("\nUnpacking demonstration:")
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, z={z}")


if __name__ == "__main__":
    main()
