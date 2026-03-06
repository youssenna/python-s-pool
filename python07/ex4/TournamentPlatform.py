from .TournamentCard import TournamentCard
from random import choice


class TournamentPlatform:
    def __init__(self):
        self.cards = []
        self.match_played = 0

    def register_card(self, card: TournamentCard) -> str:
        self.cards.append(card)
        return (f"{card.name} (ID: {card.id}):\n"
                f"- Interfaces: {card.interfaces}\n"
                f"- Rating: {card.rating}\n"
                f"- Record: {card.record[0]}-{card.record[1]}\n"
                )

    def create_match(self, card1_id: str, card2_id: str) -> dict:
        self.match_played += 1
        win = choice([card1_id, card2_id])
        game_state = {
            'winner_id': win,
            'loser_id': card1_id if win == card2_id else card2_id,
            'loser': self.cards[0] if self.cards[1] == win else self.cards[1],
            'winner': self.cards[1] if self.cards[0] == win else self.cards[0],
        }
        self.game_state = game_state
        play_status = game_state.get('winner').play(game_state)
        return game_state.get('winner').get_combat_stats(play_status)

    def get_leaderboard(self) -> list:
        lboard: dict = self.game_state.get('winner').get_tournament_stats()
        result = []
        for score in lboard.keys():
            result.append(
                score + lboard.get(score).get_rank_info().get('name')
                + " - Rating: "
                + str(lboard.get(score).get_rank_info().get('rating'))
                + " " + lboard.get(score).get_rank_info().get('record')
            )
        return result

    def generate_tournament_report(self) -> dict:
        return {
            'total_cards': len(self.cards),
            'matches_played': self.match_played,
            'avg_rating': (sum([
                            card.rating for card in self.cards
                ]) // len(self.cards)),
            'platform_status': 'active'
        }
