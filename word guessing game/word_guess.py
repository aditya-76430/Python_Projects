import random

# User Name
name = input("What is your name: ")
print("Good Luck!", name)

# list of words
words = [
    "rainbow", "computer", "science", "programming", "python",
    "mathematics", "player", "condition", "reverse",  "water",
    "board", "aditya", "name", "god", "animal", "lion", "tiger"
]

# Select a random word
word = random.choice(words)

# Optional hint shown once before the game starts
print(f"\nHint: The word starts with '{word[:2]}' and has {len(word)} letters.")

# Store gussed characters
guesses = " "

# Store nunber of attemps
turn = 12

# Main gama loop

while turn > 0:
    
    failed = 0
    
    # Diaplay guessed characters and hidden Letters
    for char in guesses:
        print(char, end=" ")
    else:
        print("_", end= " ")
        failed += 1
        
    print()
    
    # check if the word has been gussed
    if failed == 0:
        print(f"\nCongratulations {name}, You Win!")
        print(f"You guessed the word '{word}' with {turn} guesses left!")
        break
    
    # Get the user input
    
    guess = input("Guess the character: ").lower()
    
    
    # Allow winning immediately if user types the full word
    if guess == word:
        print(f"\nAwesome {name}, You Won!")
        print(f"The word was: {word}")
        break
    
    # Validate input length
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter (or the full word).")
        continue
    
    # Check the duplicate guesses
    if guess in guesses:
        turn -= 1
        print(f"You already guessed '{guess}'! {turn} more guesses left.")
        if turn == 0:
            print(f"\nYou Lose, {name}!")
            print(f"The word was: {word}")
        continue
    
    # If You win
    if guess == word:
        print("You won!", name, "The word was: ", word)
        break
    
    
    # Store the guess
    guesses += guess
    
    # Handle incorrect guesses
    if guess not in words:
        turn -= 1
        print("Worng")
        print("You have", turn,"More guesses")
        
        # Check if user has lost
        if turn == 0:
            print("You Lose!")
            print("The word was: ", word)
        else:
            print(f"Nice! '{guess}' is in the word.")
    
    
    