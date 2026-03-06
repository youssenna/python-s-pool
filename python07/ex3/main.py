from .GameEngine import GameEngine
from .AggressiveStrategy import AggressiveStrategy
from .FantasyCardFactory import FantasyCardFactory


def main():
    print("\n=== DataDeck Game Engine ===\n")
    print("Configuring Fantasy Card Game...")
    cards = FantasyCardFactory()
    startgy = AggressiveStrategy()
    game_engine = GameEngine()

    game_engine.configure_engine(cards, startgy)
    print("Factory:", game_engine.factory.__class__.__name__)
    print("Strategy:", game_engine.strategy.get_strategy_name())
    print("Available types:", game_engine.available_type)

    print("\nSimulating aggressive turn...")
    hand = game_engine.factory.create_themed_deck(3)
    simulation = game_engine.simulate_turn(hand)
    print("Hand:", simulation.get('Hand'))

    print("\nTurn execution:")
    enemy = cards.create_artifact("Enemy Player")
    print(game_engine.strategy.execute_turn(hand.get('deck'), [enemy], 5))

    print("\nGame Report:")
    print(game_engine.get_engine_status())
    print("\nAbstract Factory + Strategy Pattern: "
          "Maximum flexibility achieved!")


if __name__ == "__main__":
    main()
