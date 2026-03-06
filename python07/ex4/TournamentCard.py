from ex0.Card import Card
from ex2.Combatable import Combatable
from .Rankable import Rankable
from typing import List, Dict


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: str, id: int,
                 rating: int):
        super().__init__(name, cost, rarity)
        self.id = id
        self.rating = rating
        self.record = [0, 0]
        self.interfaces = [infc.__name__ for infc in TournamentCard.__bases__]

    # card
    def play(self, game_state: dict) -> Dict[str, List[Card]]:
        self.game_state = game_state
        if game_state.get('winner_id') == self.id:
            self.win = 1
            self.attack(game_state.get('loser'))
            self.target.update_losses(1)
            self.update_wins(1)
            return {
                'winner': self.id,
                'loser': self.target.id
            }
        else:
            self.win = -1
            self.attack(game_state.get('loser'))
            self.target.update_wins(1)
            self.update_losses(1)
            return {
                'winner': self.target.id,
                'loser': self.id,
            }

    # combatable
    def attack(self, target: Card) -> dict:
        self.target = target
        return {
            "target": target.id
        }

    def defend(self, incoming_damage: int) -> dict:
        if incoming_damage > 0:
            self.target.rating -= 16
            self.rating += 16
        else:
            self.target.rating += 16
            self.rating -= 16

        return {
            'winner_rating': self.calculate_rating(),
            'loser_rating': self.target.calculate_rating()
        }

    def get_combat_stats(self, play_status) -> dict:
        result = {}
        result.update(play_status)
        result.update(self.defend(self.win))
        return result

    # Rankable
    def calculate_rating(self) -> int:
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.record[0] += wins

    def update_losses(self, losses: int) -> None:
        self.record[1] += losses

    def get_rank_info(self) -> dict:
        return {
            'name': self.name,
            'rating': self.rating,
            'record': f"({self.record[0]}-{self.record[1]})"
        }

    # TournamentCard
    def get_tournament_stats(self) -> dict:
        if self.rating > self.target.rating:
            first = self
            second = self.target
        else:
            first = self.target
            second = self
        return {
            '1. ': first,
            '2. ': second
        }

