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
words = random.choice(words)

# Store gussed characters
guesses = ""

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
        print("You Win!")
        print("The word is: ", words)
        break
    
    # Get the user input
    
    guess = input("Guess the character: ").lower()
    
    # Validate input length
    if len(guess) != 1:
        print("Please enter a single character.")
        continue
    
    # Check the duplicate guesses
    if guess in guesses:
        print("You already guessed that character.")
        continue
    
    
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
            print("The word was: ", words)