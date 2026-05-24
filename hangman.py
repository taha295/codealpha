import random


WORDS = ["python", "garden", "puzzle", "window", "planet"]
MAX_INCORRECT_GUESSES = 6


def choose_word():
	return random.choice(WORDS)


def display_state(secret_word, guessed_letters):
	revealed = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
	print(f"Word: {revealed}")
	print(f"Guessed letters: {' '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")


def play_game():
	secret_word = choose_word()
	guessed_letters = set()
	incorrect_guesses = 0

	print("Welcome to Hangman!")
	print(f"You have {MAX_INCORRECT_GUESSES} incorrect guesses available.\n")

	while incorrect_guesses < MAX_INCORRECT_GUESSES:
		display_state(secret_word, guessed_letters)
		guess = input("Guess a letter: ").strip().lower()

		if len(guess) != 1 or not guess.isalpha():
			print("Please enter a single letter.\n")
			continue

		if guess in guessed_letters:
			print("You already guessed that letter.\n")
			continue

		guessed_letters.add(guess)

		if guess in secret_word:
			print("Correct!\n")
		else:
			incorrect_guesses += 1
			remaining = MAX_INCORRECT_GUESSES - incorrect_guesses
			print(f"Wrong! {remaining} incorrect guesses left.\n")

		if all(letter in guessed_letters for letter in secret_word):
			print(f"You win! The word was '{secret_word}'.")
			return

	print(f"You lost! The word was '{secret_word}'.")


def main():
	while True:
		play_game()
		again = input("Play again? (y/n): ").strip().lower()
		if again != "y":
			print("Thanks for playing!")
			break
		print()


if __name__ == "__main__":
	main()
