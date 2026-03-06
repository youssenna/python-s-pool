def main():
    players = {
                'alice':
                {
                    'level': 41,
                    'score_catagories': 3,
                    'total_score': 2824,
                    'sessions_played': 13,
                    'active_region': 'north',
                    'achievements_count': 5,
                    'achivement': {
                        'level 10',
                        'level 23',
                        'boss_slayer',
                        'first_kill',
                        'king'
                    },
                    'active_player': True
                },
                'bob':
                {
                    'level': 16,
                    'score_catagories': 2,
                    'total_score': 1657,
                    'sessions_played': 27,
                    'active_region': 'east',
                    'achievements_count': 2,
                    'achivement': {
                        'level 10',
                        'boss_slayer',
                    },
                    'active_player': True
                },
                'charlie':
                {
                    'level': 44,
                    'score_catagories': 1,
                    'total_score': 9935,
                    'sessions_played': 21,
                    'active_region': 'central',
                    'achievements_count': 7,
                    'achivement': {
                        'level 10',
                        'level 23',
                        'boss_slayer',
                        'first_kill',
                        'nobe',
                        'hacker',
                        'king'
                    },
                    'active_player': True
                },
                'diana':
                {
                    'level': 3,
                    'score_catagories': 3,
                    'total_score': 2488,
                    'sessions_played': 21,
                    'active_region': 'central',
                    'achievements_count': 4,
                    'achivement': {
                        'level 10',
                        'boss_slayer',
                        'first_kill',
                        'king'
                    },
                    'active_player': False
                },
    }

    players_list = [player for player in players]
    high_scorers = [
        player for player in players if players[player]['total_score'] > 2000
        ]
    doubled_scorers = [
        players[player]['total_score'] * 2 for player in players_list
        ]
    active_players = [
        player for player in players if players[player]['active_player']
        ]
    print("=== Game Analytics Dashboard ===\n")
    print("=== List Comprehension Examples ===")
    print("High scorers (>2000):", high_scorers)
    print("Scores doubled:", doubled_scorers)
    print("Active players:", active_players)
    print("\n=== Dict Comprehension Examples ===")
    player_scorers = {
        name: players[name]["total_score"] for name in active_players
        }

    categories = ["low", "medium", "high"]
    score_categories = {
        categories[players[name]["score_catagories"] - 1]:
        players[name]["score_catagories"] for name in active_players
    }

    achiv_count = {
        name: players[name]['achievements_count'] for name in active_players
    }
    print("Player scores:", player_scorers)
    print("Score categories:", score_categories)
    print("Achievement counts:", achiv_count)

    print("\n=== Set Comprehension Examples ===")
    uniq_players = {player for player in players}
    uniq_achivs = {
        achiv for player in players for achiv in players[player]['achivement']
    }
    active_region = {
        players[player]['active_region'] for player in players
    }

    print("Unique players:", uniq_players)
    print("Unique achievements:", uniq_achivs)
    print("Active regions:", active_region)

    print("\n=== Combined Analysis ===")
    print("Total players:", len(players))
    total_uniq_achiv = 0
    for player in players:
        total_uniq_achiv += len(players[player]['achivement'])
    print("Total unique achievements:", len(uniq_achivs))
    aver_score = ((min(doubled_scorers) / 2) + (max(doubled_scorers) / 2)) / 2
    print("Average score:", aver_score)

    top_perf = max(doubled_scorers)
    i = 0
    while i < len(doubled_scorers):
        if top_perf == doubled_scorers[i]:
            top_index = i
            break
        i += 1
    top_player = players_list[top_index]
    print("Top performer:", top_player, end="")
    print(f"({players[top_player]['total_score']} points, ", end="")
    print(f"{players[top_player]['achievements_count']} achievements)")


if __name__ == "__main__":
    main()
