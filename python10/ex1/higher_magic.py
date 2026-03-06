def spell_combiner(spell1: callable, spell2: callable) -> callable:
    return lambda: (spell1(), spell2())


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    return lambda: base_spell() * multiplier


def conditional_caster(condition: callable, spell: callable) -> callable:
    return (lambda *args, **kwargs: spell(*args, **kwargs)
            if condition(*args, **kwargs) else 'Spell fizzled')


def spell_sequence(spells: list[callable]) -> callable:
    return lambda *args, **kwargs: [spell(*args, **kwargs) for spell in spells]


def main():
    def fireball():
        return 'Fireball hits Dragon'

    def heal():
        return 'Heals Dragon'

    print("\nTesting spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined()[0]}, {combined()[1]}")

    def damage():
        return 10

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(damage, 3)
    print(f"Original: {damage()}, Amplified:  {mega_fireball()}")


if __name__ == "__main__":
    main()
