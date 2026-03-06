from typing import Union


def mage_counter() -> callable:
    called_time = 0

    def called() -> int:
        nonlocal called_time
        called_time += 1
        return called_time
    return called


def spell_accumulator(initial_power: int) -> callable:
    def accumulates_power(accumulates: int) -> int:
        nonlocal initial_power
        initial_power += accumulates
        return initial_power
    return accumulates_power


def enchantment_factory(enchantment_type: str) -> callable:
    def en_description(name: str) -> str:
        return f'{enchantment_type} {name}'
    return en_description


def memory_vault() -> dict[str, callable]:
    memory = dict()

    def store(key, value) -> None:
        memory[key] = value

    def recall(key) -> Union[int, str]:
        if key in memory:
            return memory[key]
        return 'Memory not found'

    return {
        'store': store,
        'recall': recall
    }


def main():
    print("\nTesting mage counter...")
    func = mage_counter()
    print('Call 1:', func())
    print('Call 2:', func())
    print('Call 3:', func())

    # a = memory_vault()
    # print(a.get('store')('tetd', 12))
    # print(a.get('recall')('tetd'))

    print('\nTesting enchantment factory...')
    print(enchantment_factory('Flaming')('Sword'))
    print(enchantment_factory('Frozen')('Shield'))


if __name__ == '__main__':
    main()
