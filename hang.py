import random 
word_list = ["python", "girl", "food", "computer", "football", "elephant"]
chosen_word = random.choice(word_list)
hidden_word = ["_"] * len(chosen_word)
print("welcome to Hangman!")
print(" ".join(hidden_word))

tries = 6
while tries > 0:
    guess = input("Guess a letter: ").lower()
    found = False
    for position in range(len(chosen_word)):

        letter = chosen_word[position]

        if letter == guess:
            hidden_word[position] = guess
            found = True
    print(" ".join(hidden_word))
    if not found:
        tries -= 1
        print("wrong guess")
    print("Tries left: ", tries)

    if "_" not in hidden_word:
        print("You win!")
        break

else:
    print("Game Over! The word was:", chosen_word)

    
