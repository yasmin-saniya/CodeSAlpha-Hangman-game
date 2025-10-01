import random

def hangman():
    word_list = ['python', 'hangman', 'program', 'developer', 'script']
    secret_word = random.choice(word_list)
    guessed_letters = []
    incorrect_guesses = 0
    max_guesses = 6

    print("🎮 Welcome to Hangman!")

    while incorrect_guesses < max_guesses:
        display_word = ''.join([letter if letter in guessed_letters else '_' for letter in secret_word])
        print("\nWord:", display_word)

        if '_' not in display_word:
            print("\n🎉 Congratulations! You guessed the word correctly:", secret_word)
            break

        guess = input("Enter a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("⚠️ Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in secret_word:
            incorrect_guesses += 1
            print(f"❌ Wrong guess! You have {max_guesses - incorrect_guesses} guesses left.")

    if incorrect_guesses == max_guesses:
        print("\n💀 Game Over! The word was:", secret_word)

if __name__ == "__main__":
    hangman()
