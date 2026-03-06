def garden_operations(nb: int) -> None:
    if nb == 1:
        x = "abc"
        x = int(x)

    if nb == 2:
        x = 4 / 0

    if nb == 3:
        f = open("missing.txt")
        f.close()

    if nb == 4:
        dict = {}
        dict["missing\\_plant"]


def test_error_types() -> None:

    try:
        print("\nTesting ValueError...")
        garden_operations(1)
    except ValueError:
        print("Caught ValueError: invalid literal for int()")

    try:
        print("\nTesting ZeroDivisionError...")
        garden_operations(2)
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")

    try:
        print("\nTesting FileNotFoundError...")
        garden_operations(3)
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")

    try:
        print("\nTesting KeyError...")
        garden_operations(4)
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'")

    try:
        print("\nTesting multiple errors together...")
        garden_operations(1)
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")


print("=== Garden Error Types Demo ===")
test_error_types()
print("\nAll error types tested successfully!")
