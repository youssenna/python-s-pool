from .Card import Card
from enum import Enum
from typing import Dict, Union


class Play(Enum):
    EFFECT = "Creature summoned to battlefield"


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int):
        super().__init__(name, cost, rarity)
        if attack > 0 and health > 0:
            self.attack = attack
            self.health = health
            self.combat_resolve = True
        else:
            self.attack = 0
            self.health = 0
            self.combat_resolve = False
        self.type = "Creature"

    def get_card_info(self) -> dict:
        info: Dict[str, Union[str, int]] = super().get_card_info()
        info.update(
            {
                'attack': self.attack,
                'health': self.health
            }
        )
        return info

    def play(self, game_state: dict) -> dict:
        return {
            'card_played': game_state.get('name'),
            'mana_used': self.cost,
            'effect': Play.EFFECT.value
        }

    def attack_target(self, target: Card) -> dict:
        return {
            'attacker': self.name,
            'target': target.name,
            'damage_dealt': self.attack,
            'combat_resolved': self.combat_resolve
        }
