from .Combatable import Combatable
from .Magical import Magical
from ex0.Card import Card
from typing import Dict


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: str,
                 damage: int, combat_type: str):
        super().__init__(name, cost, rarity)
        self.damage = damage
        self.comabat_type = combat_type

    def play(self, game_state: dict) -> dict:
        return {
            'card_played': game_state.get('card_played'),
            'mana_used': self.cost,
            'effect': game_state.get('effect')
        }

    def attack(self, target: Card) -> dict:
        self.target = target
        self.attacker = self.name
        return {
            'attacker': self.name,
            'target': target.name,
            'damage': self.damage,
            'combat_type': self.comabat_type
        }

    def defend(self, incoming_damage: int) -> dict:
        damage_blocked = self.damage - incoming_damage
        self.incoming_damage = incoming_damage
        return {
            'defender': self.name,
            'damage_taken': incoming_damage,
            'damage_blocked': damage_blocked,
            'still_alive': damage_blocked > 0
        }

    #
    def get_combat_stats(self) -> Dict[str, str]:
        return {
            'status': "no status on this exersice"
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        return {
            'caster': self.name,
            'spell': spell_name,
            'targets': targets,
            'mana_used': self.cost
        }

    def channel_mana(self, amount: int) -> Dict[str, int]:
        return {
            "channeld": amount,
            "total_mana": amount + self.cost
        }

    #
    def get_magic_stats(self) -> Dict[str, str]:
        return {
            'status': "no status on this exersice"
        }
