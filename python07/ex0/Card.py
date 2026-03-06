from abc import ABC, abstractmethod


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str):
        self.name = name
        self.cost = cost
        self.rarity = rarity
        self.type = "Card"

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        pass

    def get_card_info(self) -> dict:
        return ({
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity,
            'type': self.type
        })

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
