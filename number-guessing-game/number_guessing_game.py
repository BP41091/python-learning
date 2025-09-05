import random

def get_int(prompt):
    """Ask for an integer with validation."""
    while True:
        text = input(prompt).strip()
        if not text:
            print("Please type a number.")
            continue
        try:
            return int(text)
        except ValueError:
            print("That's not a whole number. Try again.")

def choose_difficulty():
    """Return (low, high, max_attempts) based on difficulty."""
    print("\nChoose difficulty:")
    print("  1) Easy    (1–10,   6 attempts)")
    print("  2) Normal  (1–20,   6 attempts)")
    print("  3) Hard    (1–50,   7 attempts)")
    print("  4) Insane  (1–100, 10 attempts)")
    while True:
        choice = input("Enter 1, 2, 3, or 4: ").strip()
        if choice == "1":
            return 1, 10, 6
        if choice == "2":
            return 1, 20, 6
        if choice == "3":
            return 1, 50, 7
        if choice == "4":
            return 1, 100, 10
        print("Please enter 1, 2, 3, or 4.")

def play_round(low, high, max_attempts):
    """Play one guessing round. Return True if player wins."""
    secret = random.randint(low, high)
    attempts = 0
    print(f"\nI'm thinking of a number between {low} and {high}.")
    print(f"You have {max_attempts} attempts. Good luck!")

    while attempts < max_attempts:
        guess = get_int(f"Guess ({attempts+1}/{max_attempts}): ")
        if guess < low or guess > high:
            print(f"Stay between {low} and {high}.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"🎉 Correct! You got it in {attempts} attempts.")
            return True

        # Optional hint every 3 wrong attempts
        if attempts % 3 == 0 and attempts < max_attempts:
            if secret % 2 == 0:
                print("Hint: The number is even.")
            else:
                print("Hint: The number is odd.")

    print(f"💥 Out of attempts! The number was {secret}.")
    return False

def play_again():
    while True:
        ans = input("\nPlay again? (y/n): ").strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please type y or n.")

def main():
    print("=== Number Guessing Game ===")
    while True:
        low, high, max_attempts = choose_difficulty()
        play_round(low, high, max_attempts)
        if not play_again():
            print("Thanks for playing! 👋")
            break

if __name__ == "__main__":
    main()

