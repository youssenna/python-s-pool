

def main():
    alice = {
        'first_blood',
        'pixel_perfect',
        'speed_runner',
        'first_blood',
        'first_blood',
        'level_10'
    }

    bob = {
        'level_master',
        'boss_hunter',
        'treasure_seeker',
        'level_master',
        'level_master',
        'level_10'
    }

    charlie = {
        'treasure_seeker',
        'boss_hunter',
        'combo_king',
        'first_blood',
        'boss_hunter',
        'first_blood',
        'boss_hunter',
        'first_blood',
        'level_10'
    }

    diana = {
        'first_blood',
        'combo_king',
        'level_master',
        'treasure_seeker',
        'speed_runner',
        'combo_king',
        'combo_king',
        'level_master',
        'level_10'
    }

    eve = {
        'level_master',
        'treasure_seeker',
        'first_blood',
        'treasure_seeker',
        'first_blood',
        'treasure_seeker',
        'level_10'
    }

    frank = {
        'explorer',
        'boss_hunter',
        'first_blood',
        'explorer',
        'first_blood',
        'boss_hunter',
        'level_10'
    }

    print("=== Achievement Tracker System ===\n")
    print(f"Player alice achivements: {alice}")
    print(f"Player bob achivements: {bob}")
    print(f"Player charlie achivements: {charlie}")
    print(f"Player diana achivements: {diana}")
    print(f"Player eve achivements: {eve}")
    print(f"Player frank achivements: {frank}")

    print("\n=== Achievement Analytics ===")
    unique_achiv = alice.union(bob, charlie, diana, eve, frank)
    print(f"All unique achivements: {unique_achiv}")
    print(f"Total unique achivements: {len(unique_achiv)}")

    common = alice.intersection(bob, charlie, diana, eve, frank)
    print(f"\nCommon to all players: {common}")
    rare_achiv = alice.difference(bob, charlie, diana, eve, frank)
    print(f"Rare achivements (1 player): {rare_achiv}")

    print(f"\nAlice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob)}")
    print(f"Bob unique: {bob.difference(alice)}")


if __name__ == "__main__":
    main()
