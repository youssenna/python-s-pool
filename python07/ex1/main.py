
from .Deck import Deck
from ex0.CreatureCard import CreatureCard, Card
from .SpellCard import SpellCard
from .ArtifactCard import ArtifactCard
from enum import Enum


class Rarity(Enum):
    LEGENDARY = 'Legendary'
    COMMON = 'Common'
    RARE = "Rare"
    UNCOMMON = "Uncommon"


def main():
    print("\n=== DataDeck Deck Builder ===")
    print("\nBuilding deck with different card types...")
    manager = Deck()
    manager.add_card(
        CreatureCard('Fire Dragon', 5, Rarity.LEGENDARY.value, 7, 5),
    )
    manager.add_card(
        SpellCard('Lightning Bolt', 3, Rarity.COMMON.value,
                  'Deal 3 damage to target'),
    )
    manager.add_card(
        ArtifactCard('Mana Crystal', 2, 'Common', 5,
                     'Permanent: +1 mana per turn')
    )
    print('Deck dtats: ', end="")
    print(manager.get_deck_stats())
    print('\nDrawing and playing cards:\n')
    # game_status: dict[str, str] = {}
    while manager.cards:
        drow: Card = manager.draw_card()

        print('Drew:', drow.name, f'({drow.type})')
        print("Play result:", drow.play(drow.get_card_info()))
        print()
        manager.remove_card(drow.name)
    print("Polymorphism in action: Same interface, "
          "different card behaviors!")


if __name__ == "__main__":
    main()
