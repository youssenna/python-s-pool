from .GameStrategy import GameStrategy
from ex0.Card import Card
import ex3.FantasyCardFactory as factory
from typing import List


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: List[Card],
                     battlefield: List[Card], mana) -> dict:
        self.turns = 0
        self.created_card = len(hand)
        starting_mana = mana
        cards_played: list[Card] = []
        while mana > 0:
            low_cost = min([card.cost for card in hand])
            for card in hand:
                if low_cost == card.cost:
                    mana -= card.cost
                    if mana > 0:
                        cards_played.append(card)
                        hand.remove(card)
                        self.turns += 1
                        available_mana = mana
                    else:
                        available_mana = mana + card.cost
                    break

        self.damage = 0
        for x in cards_played:
            if isinstance(x, factory.SpellCard):
                self.damage += x.damage
            elif isinstance(x, factory.CreatureCard):
                self.damage += x.attack

        return {
            'cards_played': [card.name for card in cards_played],
            'mana_used': starting_mana - available_mana,
            'targets_attacked': [card.name for card in battlefield],
            'damage_dealt': self.damage
        }

    def get_strategy_name(self) -> str:
        return str(self.__class__.__name__)

    def prioritize_targets(self, available_targets: List[Card]) -> List[Card]:
        targets = []
        while available_targets:
            for x in available_targets:
                if isinstance(x, factory.CreatureCard):
                    targets.append(x)
                    available_targets.remove(x)
                    break
                elif isinstance(x, factory.SpellCard):
                    targets.append(x)
                    available_targets.remove(x)
                    break
        return targets
