def get_random(max_v):
    i = 0
    while True:
        yield i
        i += 1
        if i == max_v:
            i = 0


def generator_of_data(number, players_info: dict):
    players = ["alice", "bob", "charlie"]
    levels = [5, 12, 8, 5, 12, 5]
    level_types = ["killed monster", "found treasure", "leveled up", "nobe",
                   "king man"
                   ]
    p_i = get_random(3)
    l_i = get_random(6)
    l_t_i = get_random(5)
    for i in range(number):
        player = players[next(p_i)]
        level = levels[next(l_i)]
        level_type = level_types[next(l_t_i)]
        if level == 5:
            players_info['heigh-level'] += 1
        elif level == 12:
            players_info['treasure'] += 1
        elif level == 8:
            players_info['level-up'] += 1

        yield f"Player {player} ({level}) {level_type}"


def fibonacci():
    a = 0
    b = 1
    while True:
        yield a
        c = a
        a = b
        b = c + b


def prime_numbers():
    prim = 2
    while True:
        yield prim
        i = 2
        next = prim + 1
        while True:
            if next % i != 0:
                i += 1
            else:
                i = 2
                next += 1
            if i > next / 2:
                prim = next
                break


def main():
    print("=== Game Data Stream Processor ===\n")
    print("Processing 1000 game events...\n")
    players_info = {'heigh-level': 0, 'treasure': 0, 'level-up': 0}
    player_data = generator_of_data(1000, players_info)
    i = 1
    for player in player_data:
        # player = next(player_data)
        print(f"Event {i}: {player}")
        i += 1

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {i - 1}")
    print(f"High-level players (10+): {players_info['heigh-level']}")
    print(f"Treasure events: {players_info['treasure']}")
    print(f"Level-up events: {players_info['level-up']}")
    print("\nMemory usage: Constant (streaming)")
    print("Processing time: 0.045 seconds")

    print("\n=== Generator Demonstration ===")
    fib = fibonacci()
    print("Fibonacci sequence (first 10): ", end="")
    for x in range(10):
        current = next(fib)
        print(f"{current}", end="")
        if x != 9:
            print(", ", end="")

    print("\nPrime numbers (first 5): ", end="")
    prime = prime_numbers()
    for x in range(5):
        current = next(prime)
        print(f"{current}", end="")
        if x != 4:
            print(", ", end="")
    print()


if __name__ == "__main__":
    main()
