import random

words = ["python", "computer", "apple", "coding", "developer"]

word = random.choice(words)
guessed = []
wrong = 0
max_wrong = 6

print("Welcome to Hangman Game!")

while wrong < max_wrong:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Wrong attempts:", wrong, "/", max_wrong)

    if all(letter in guessed for letter in word):
        print("Congratulations! You Won!")
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter only one alphabet!")
        continue

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct Guess!")
    else:
        print("Wrong Guess!")
        wrong += 1

else:
    print("Game Over!")
    print("Correct word was:", word)