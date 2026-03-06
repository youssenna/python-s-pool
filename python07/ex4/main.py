from .TournamentCard import TournamentCard
from enum import Enum
from .TournamentPlatform import TournamentPlatform


class Rarity(Enum):
    LEGENDARY = 'Legendary'
    COMMON = 'Common'
    RARE = "Rare"
    UNCOMMON = "Uncommon"


def main():
    print("\n=== DataDeck Tournament Platform ===\n")

    print("Registering Tournament Cards...\n")

    fire_dragon = TournamentCard("Fire Dragon", 16, Rarity.LEGENDARY.value,
                                 "dragon_001", 1200)
    ice_wizard = TournamentCard("Ice Wizard", 16, Rarity.LEGENDARY.value,
                                "wizard_001", 1150)

    platform = TournamentPlatform()
    print(platform.register_card(fire_dragon))

    print(platform.register_card(ice_wizard))

    print("Creating tournament match...")
    print("Match result:", end=" ")
    print(platform.create_match(fire_dragon.id, ice_wizard.id))

    print("\nTournament Leaderboard:")
    for cards_info in platform.get_leaderboard():
        print(cards_info)

    print("\nPlatform Report:")
    print(platform.generate_tournament_report())
    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
