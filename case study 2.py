import random

# 1. The word list
word_list = ["apple", "bread", "water", "house", "smile"]
secret_word = random.choice(word_list)

# 2. Scramble the word
scrambled = list(secret_word)
random.shuffle(scrambled)
display_word = "".join(scrambled)

# 3. Game settings
attempts = 3
score = 0

print("Welcome to the Easy Word Scramble!")
print(f"The scrambled word is: {display_word}")

# 4. The game loop
while attempts > 0:
    guess = input("What is the word? ").lower()

    if guess == secret_word:
        score = 10
        print(f"Correct! You win {score} points!")
        break
    else:
        attempts -= 1
        if attempts > 0:
            print(f"Wrong! Try again. You have {attempts} lives left.")
        else:
            print(f"Game over! The word was: {secret_word}")
