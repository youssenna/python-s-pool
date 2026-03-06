from ex0.Card import Card
from enum import Enum
from typing import List


class Play(Enum):
    EFFECT = "Deal 3 damage to target"


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type
        self.damage = 6
        self.type = 'Spell'

    def play(self, game_state: dict) -> dict:
        return {
            'card_played': game_state.get('name'),
            'mana_used': self.cost,
            'effect': self.effect_type
        }

    def resolve_effect(self, targets: List[Card]) -> dict:
        return {
            'name': self.name
        }
