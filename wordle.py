import random
import nltk
print("Wordle: The word guessing game")
print("You have 5 attempts to guess the 5 letter word")
nltk.download("words")
from nltk.corpus import words
word_list = [w.lower() for w in words.words() if len(w) == 5]
word_list = list(set(word_list))
secret_word = random.choice(word_list)
attempts = 5
while attempts > 0:
    guess = input("Enter your guess: ").lower()
    if len(guess) != 5:
        print("Please enter a 5 letter word.")
        continue
    if guess == secret_word:
        print("Congratulations! You've guessed the word!")
        break
    feedback = []
    for i in range(5):
        if guess[i] == secret_word[i]:
            feedback.append("G")  # Green for correct letter and position
        elif guess[i] in secret_word:
            feedback.append("Y")  # Yellow for correct letter but wrong position
        else:
            feedback.append("X")  # X for incorrect letter
    print("Feedback: " + " ".join(feedback))
    attempts -= 1
    print(f"Attempts remaining: {attempts}")
else:
    print(f"Game over! \n The word was: {secret_word}")