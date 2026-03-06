from ex0.Card import Card
from enum import Enum


class Play(Enum):
    EFFECT = "Permanent: +1 mana per turn"


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, durability: int,
                 effect: str):
        super().__init__(name, cost, rarity)
        self.durability = durability
        self.effect = effect
        self.type = 'Artifact'

    def play(self, game_state: dict) -> dict:
        return {
            'card_played': game_state.get('name'),
            'mana_used': self.cost,
            'effect': self.effect
        }

    def activate_ability(self) -> dict:
        return {
            'name': self.name
        }
