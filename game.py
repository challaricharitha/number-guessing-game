"""CLI Number Guessing Game."""

import random

MIN_NUMBER = 1
MAX_NUMBER = 100

DIFFICULTIES: dict[str, tuple[str, int]] = {
    "easy": ("Easy", 10),
    "medium": ("Medium", 7),
    "hard": ("Hard", 5),
}

DIFFICULTY_ALIASES: dict[str, str] = {
    "1": "easy",
    "e": "easy",
    "easy": "easy",
    "2": "medium",
    "m": "medium",
    "medium": "medium",
    "3": "hard",
    "h": "hard",
    "hard": "hard",
}


def choose_difficulty() -> tuple[str, int]:
    """Prompt the user to select a difficulty level and return (label, max_tries)."""
    print("\nChoose a difficulty level:")
    print("  1. Easy   (10 tries)")
    print("  2. Medium (7 tries)")
    print("  3. Hard   (5 tries)")

    while True:
        choice = input("Enter 1/2/3 or Easy/Medium/Hard: ").strip().lower()
        key = DIFFICULTY_ALIASES.get(choice)
        if key is not None:
            return DIFFICULTIES[key]
        print("Invalid choice. Please enter 1, 2, 3, Easy, Medium, or Hard.")


def get_valid_guess(attempt: int, max_tries: int) -> int:
    """Prompt the user for an integer guess within [MIN_NUMBER, MAX_NUMBER]."""
    while True:
        raw = input(f"Attempt {attempt}/{max_tries} - Enter your guess ({MIN_NUMBER}-{MAX_NUMBER}): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if MIN_NUMBER <= guess <= MAX_NUMBER:
            return guess

        print(f"Out of range. Please enter a number between {MIN_NUMBER} and {MAX_NUMBER}.")


def play_round() -> None:
    """Play a single round of the number guessing game."""
    label, max_tries = choose_difficulty()
    secret = random.randint(MIN_NUMBER, MAX_NUMBER)
    print(f"\nDifficulty: {label}. I'm thinking of a number between {MIN_NUMBER} and {MAX_NUMBER}.")

    for attempt in range(1, max_tries + 1):
        guess = get_valid_guess(attempt, max_tries)
        if guess == secret:
            tries_word = "try" if attempt == 1 else "tries"
            print(f"Correct! You guessed {secret} in {attempt} {tries_word}.")
            return
        if guess > secret:
            print("Too high!")
        else:
            print("Too low!")

    print(f"Out of tries! The number was {secret}.")


def ask_play_again() -> bool:
    """Ask the user whether they want to play another round."""
    while True:
        answer = input("\nDo you want to play again? (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


def main() -> None:
    """Run the CLI number guessing game loop."""
    print("=== Number Guessing Game ===")
    try:
        while True:
            play_round()
            if not ask_play_again():
                print("Thanks for playing! Goodbye.")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGame exited. Goodbye!")


if __name__ == "__main__":
    main()
