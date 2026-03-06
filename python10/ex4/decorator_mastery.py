import functools
from time import time
from typing import Any


def spell_timer(func: callable) -> callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        print(f'Casting {func.__name__}...')
        start = time()
        result = func(*args, **kwargs)
        end = time()
        t = end - start
        print(f'Spell completed in {round(t, 3)} seconds')
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    def factory(func: callable):
        @functools.wraps(func)
        def wraper(*args, **kwargs) -> Any:
            if 'power' in kwargs:
                power = kwargs.get('power')
            else:
                power = args[2]
            if power >= min_power:
                result = func(*args, **kwargs)
                return result
            return 'Insufficient power for this spell'
        return wraper
    return factory


def retry_spell(max_attempts: int) -> callable:
    def retry(func: callable) -> callable:
        @functools.wraps(func)
        def wraper(*args, **kwargs):
            i = 0
            while i < max_attempts:
                try:
                    result = func(*args, **kwargs)
                    return result
                except Exception:
                    print(f'Spell failed, retrying... '
                          f'({i + 1}/{max_attempts})')
                i += 1
            return f'Spell casting failed after {max_attempts} attempts'
        return wraper
    return retry


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) >= 3:
            for leter in name:
                if not leter.isalpha() and not leter.isspace():
                    return False
            return True
        return False

    @power_validator(min_power=10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f'Successfully cast {spell_name} with {power} power'


def main():
    print('\nTesting spell timer...')

    @spell_timer
    def firball():
        return 'Fireball cast!'
    # fb = (firball)
    print('Result:', firball())

    # i = 0

    # @retry_spell(3)
    # def test():
    #     nonlocal i
    #     i += 1
    #     if i < 13:
    #         raise ValueError('error')
    #     print('execute.....')
    #     return 'result of function'

    # print(test())

    print('\nTesting MageGuild...')
    guild = MageGuild()
    print(guild.validate_mage_name('abc '))
    print(guild.validate_mage_name('ab'))
    print(guild.cast_spell('Lightning', 15))
    print(guild.cast_spell('Lightning', power=9))


if __name__ == "__main__":
    main()
