import sys


def print_dictionary_items_sorted(items: dict, sum: int) -> list[tuple]:
    _values = []
    _keys = []
    for item in items.values():
        _values.append(item)
    for item in items.keys():
        _keys.append(item)
    i = 0
    while i < len(_values):
        j = i + 1
        while j < len(_values):
            if _values[i] < _values[j]:
                # swap values
                swap_value = _values[i]
                _values[i] = _values[j]
                _values[j] = swap_value
                # swap keys
                swap_key = _keys[i]
                _keys[i] = _keys[j]
                _keys[j] = swap_key
            j += 1
        i += 1

    i = 0
    while i < len(_keys):
        print(f"{_keys[i]}: "
              f"{_values[i]} ", end="")
        if _values[i] > 1:
            print("units ", end="")
        else:
            print("unit ", end="")
        perc = _values[i] * 100 / sum
        print(f"({perc:.1f})%")
        i += 1

    i = 0
    min_index = 0
    for i in range(len(_values)):
        if _values[i] < _values[min_index]:
            min_index = i
    return [
            (_keys[0], _values[0]),
            (_keys[min_index], _values[min_index])
            ]


def find_restock(items: dict) -> list[str]:
    restock_needed = []
    for key in items.keys():
        if items.get(key) <= 1:
            restock_needed += [key]
    return restock_needed


def main():
    if len(sys.argv) == 1:
        print("Error: misining argument try: python ft_inventory_system.py "
              "sworad:1 potion:5 shield:2 armor:3 helmet:1")
        return
    items = {}

    print("=== Inventory System Analysis ===\n")
    for av in sys.argv[1:]:
        key, value = av.split(":")
        try:
            items.update({key: int(value)})
        except ValueError as e:
            print(f"Error: inter valid data({e})\nExample: "
                  "python ft_inventory_system.py sworad:1 potion:5 shield:2 "
                  "armor:3 helmet:1")
            return
        if items.get(key) < 0:
            print(f"Error: you enter negative number '{value}'"
                  f" for {key} key")
            return
    sum = 0
    for value in items.values():
        sum += value
    lenght = len(items)

    print(f"Total items in inventory: {sum}")
    print(f"Unique item types: {lenght}")

    print("\n=== Current Inventory ===")
    most, least = print_dictionary_items_sorted(items, sum)

    print("\n=== Inventory Statistics ===")
    print(f"Most abundant: {most[0]} ", end="")
    if most[1] > 1:
        print(f"({most[1]} units)")
    else:
        print(f"({most[1]} unit)")

    print(f"Least abundant: {least[0]} ", end="")
    if least[1] > 1:
        print(f"({least[1]} units)")
    else:
        print(f"({least[1]} unit)")
    print("\n=== Item Categories ===")
    nested = {
        'moderate': {},
        'scarce': {},
    }
    for key in items.keys():
        if key == most[0]:
            nested.get('moderate').update({key: items.get(key)})
        else:
            nested.get('scarce').update({key: items.get(key)})
    print(f"Moderate: {nested['moderate']}")
    print(f"scarce: {nested['scarce']}")

    print("\n=== Management Suggestions ===")
    print(f"Rostock needed: {find_restock(items)}")

    print("\n=== Dictionary Properties Demo ===")
    keys = []
    values = []
    for key in items.keys():
        keys += [key]
    for value in items.values():
        values += [value]
    print(f"Dictionary keys: {keys}")
    print(f"Dictionary values: {values}")
    print("Sample lookup - 'sword' in inventory: ", end="")
    print(f"{'sword' in keys}")


if __name__ == "__main__":
    main()
