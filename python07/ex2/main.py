from .EliteCard import EliteCard
from ex1.main import Rarity
from ex1.SpellCard import SpellCard


def main():
    print("\n=== DataDeck Ability System ===\n")
    print("EliteCard capabilities:")
    for items in EliteCard.__bases__:
        methods = []
        for method, value in items.__dict__.items():
            if (callable(value) and not method.startswith("__")
               and not method.startswith("_")):
                methods.append(method)
        print(f"- {items.__name__}:", methods)

    elite_card = EliteCard("Arcane Warrior", 4,
                           Rarity.LEGENDARY.value, 5, 'melee')
    game_status = {
        'card_played': "Arcane Warrior",
        'effect': "heal"
    }
    elite_card.play(game_status)

    print("\nPlaying Arcane Warrior (Elite Card):")
    print("\nCombat phase:")
    print("Attack result:", elite_card.attack(
        SpellCard("Enemy", 4, Rarity.COMMON, "Spell")))
    print("Defense result:", elite_card.defend(2))

    print("\nMagic phase:")
    print("Spell cast:",
          elite_card.cast_spell('Fireball', ['Enemy1', 'Enemy2']))
    print('Mana channel:', elite_card.channel_mana(3))

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()
