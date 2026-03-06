import sys


def main():
    print("=== Player Score Analytics ===")
    if len(sys.argv) >= 2:
        args = []
        for arg in sys.argv[1:]:
            try:
                args.append(int(arg))
            except ValueError:
                print(f"oops, you typed \'{arg}\' instead of a \'number\'")

        print(f"Scores processed: {args}")
        print(f"Total score: {len(args)}")
        print(f"Total players: {sum(args)}")
        print(f"Average score: {sum(args) / len(args)}")
        print(f"High score: {max(args)}")
        print(f"Low score: {min(args)}")
        print(f"Score range: {max(args) - min(args)}")
    else:
        print("No scores provided. Usage: python3 "
              "ft_score_analytics.py <score1> <score2> ...")


if __name__ == "__main__":
    main()
