from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from random import shuffle, choice


class Deck:
    def __init__(self):
        self.creatures: int = 0
        self.spells: int = 0
        self.artifacts: int = 0
        self.costs: list[int] = []
        self.cards: list[Card] = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)
        if isinstance(card, CreatureCard):
            self.creatures += 1
        elif isinstance(card, ArtifactCard):
            self.artifacts += 1
        elif isinstance(card, SpellCard):
            self.spells += 1
        self.costs.append(card.cost)

    def remove_card(self, card_name: str) -> bool:
        for card in self.cards:
            if card.name == card_name:
                self.cards.remove(card)

    def shuffle(self) -> None:
        shuffle(self.cards)

    def draw_card(self) -> Card:
        self.shuffle()
        return choice(self.cards)

    def get_deck_stats(self) -> dict:
        return {
            'total_cards': len(self.cards),
            'creatures': self.creatures,
            'spells': self.spells,
            'artifacts': self.artifacts,
            'avg_cost': sum(self.costs) / len(self.costs) if self.costs else 0
        }
