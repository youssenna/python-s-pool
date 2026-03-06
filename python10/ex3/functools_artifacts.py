import functools
import operator


# function
def spell_reducer(spells: list[int], operation: str) -> int:
    if operation == 'add':
        return functools.reduce(lambda x, y: operator.add(x, y), spells)
    elif operation == 'multiply':
        return functools.reduce(lambda x, y: operator.mul(x, y), spells)
    elif operation == 'max':
        return functools.reduce(lambda x, y: max(x, y), spells)
    elif operation == 'min':
        return functools.reduce(lambda x, y: min(x, y), spells)


# class
def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    return {
        'fire_enchant': functools.partial(base_enchantment, 50, "fire"),
        'ice_enchant': functools.partial(base_enchantment, 50, 'ice'),
        'lightning_enchant': functools.partial(base_enchantment, 50,
                                               'lightning'),
    }


@functools.lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> callable:
    @functools.singledispatch
    def dispatcher(value):
        return f'test some thing else than {value.__class__.__name__}'

    @dispatcher.register(int)
    def _(n):
        return f'damage spell {n}'

    @dispatcher.register(str)
    def _(s):
        return f'enchantment: {s}'

    @dispatcher.register(list)
    def _(li):
        return f'multi-cast {li}'
    return dispatcher


def main():
    print("\nTesting spell reducer...")
    print('Sum:', spell_reducer([50, 25, 25], "add"))
    print('Product:', spell_reducer([50, 25, 25], "multiply"))
    print('Max:', spell_reducer([50, 25, 25], "max"))

    print('\nTesting memoized fibonacci...')
    print('Fib(10):', memoized_fibonacci(10))
    print('Fib(15):', memoized_fibonacci(15))


if __name__ == '__main__':
    main()
