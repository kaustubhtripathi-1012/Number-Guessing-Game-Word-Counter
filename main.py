import random
import string
from collections import Counter

def play_guessing_game(best_score):
    # pick the secret number once before the guessing loop starts
    secret = random.randint(1, 100)
    max_attempts = 10
    attempts = 0
    score = 100

    print("\n--- Number Guessing Game ---")
    print("I picked a number between 1 and 100.")
    print(f"You have {max_attempts} attempts. Wrong guesses cost 10 points.\n")

    while attempts < max_attempts:
        raw = input(f"Attempt {attempts + 1}/{max_attempts} - Your guess: ").strip()

        try:
            guess = int(raw)
        except ValueError:
            # skip invalid input without counting it as an attempt
            print("Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("Stay between 1 and 100!")
            continue

        attempts += 1

        if guess < secret:
            score -= 10
            print("Too low!")
        elif guess > secret:
            score -= 10
            print("Too high!")
        else:
            print(f"\nCorrect! You got it in {attempts} attempt(s).")
            print(f"Your score: {score}")
            if score > best_score:
                best_score = score
                print("New best score!")
            return best_score

    print(f"\nOut of attempts! The number was {secret}.")
    print(f"Attempts used: {attempts}")
    print("Your score: 0")
    return best_score

def count_words(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read().lower()
    except FileNotFoundError:
        print(f"Could not find '{path}'. Check the file name and try again.")
        return None

    
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = text.split()
    return Counter(words)
def run_word_counter():
    print("\n--- Word Counter ---")
    path = input("Enter file name (press Enter for sample.txt): ").strip()
    if not path:
        path = "sample.txt"

    counts = count_words(path)
    if counts is None:
        return

    if not counts:
        print("The file is empty (no words found).")
        return

    print(f"\nTotal words:  {sum(counts.values())}")
    print(f"Unique words: {len(counts)}\n")
    print(f"{'Word':<15}{'Count':>5}")
    print("-" * 20)
    for word, n in counts.most_common(10):
        print(f"{word:<15}{n:>5}")

def main():
    best_score = 0

    # keep showing the menu until the user chooses to quit
    while True:
        print("\n=== Project 2 Menu ===")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            while True:
                best_score = play_guessing_game(best_score)
                print(f"Best score so far: {best_score}")
                again = input("\nPlay again? (y/n): ").strip().lower()
                if again != "y":
                    break
        elif choice == "2":
            run_word_counter()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please type 1, 2, or 3.")
main()