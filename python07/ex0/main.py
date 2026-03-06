from .CreatureCard import CreatureCard
from enum import Enum


class Rarity(Enum):
    LEGENDARY = 'Legendary'
    COMMON = 'Common'
    RARE = "Rare"
    UNCOMMON = "Uncommon"


def main():
    print("\n=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")

    creature_card = CreatureCard('Fire Dragon', 5, Rarity.LEGENDARY.value, 7,
                                 5)
    print("CreatureCard Info:")
    info: dict = creature_card.get_card_info()
    print(info)
    print("\nPlaying Fire Dragon with 6 mana available:")
    available_mana = 6
    print("Playable:", creature_card.is_playable(available_mana))
    print("Play reult: ", end="")
    print(creature_card.play(info))
    print("\nFire Dragon attacks Goblin Warrior:")
    print("Attack result: ", end="")
    print(creature_card.attack_target(CreatureCard("Goblin Warrior", 7,
          Rarity.RARE.value, 12, 10)))
    available_mana = 3
    print("\nTesting insufficient mana (3 available):")

    print("Playable:", creature_card.is_playable(available_mana))
    print("\nAbstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
