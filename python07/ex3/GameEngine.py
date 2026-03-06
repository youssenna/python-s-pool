from .CardFactory import CardFactory
from .GameStrategy import GameStrategy
from ex0.Card import Card


class GameEngine:
    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.available_type = factory.get_supported_types()
        self.strategy = strategy

    def simulate_turn(self, hand: dict[Card]) -> dict:
        return {
            "Hand": [
                x.name + " " + f"({str(x.cost)})" for x in hand.get('deck')
            ]
        }

    def get_engine_status(self) -> dict:
        return {
            'turns_simulated': self.strategy.turns,
            'strategy_used': self.strategy.get_strategy_name(),
            'total_damage': self.strategy.damage,
            'cards_created': self.strategy.created_card
        }
