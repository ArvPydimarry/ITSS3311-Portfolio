
# ITSS 3311 - Assignment 3: Guess the Secret Number
# Date: September 14, 2026



# Store the secret number in a variable
secret = 50

# Create a counter variable to track attempts
attempts = 0


# Ask the user for their first guess and convert it to an integer
guess = int(input("Enter your guess: "))


# Keep asking for guesses until the player guesses the secret number
while guess != secret:

    # Count the current guess as an attempt
    attempts = attempts + 1

    # Compare the player's guess to the secret number
    if guess < secret:
        print("Too low. Try again.")

    elif guess > secret:
        print("Too high. Try again.")

    else:
        print("You got it!")

    # Ask the player for another guess
    guess = int(input("Enter your guess: "))


# Count the final correct guess
attempts = attempts + 1

# Display the final result and total number of attempts
print("You got it! It took you", attempts, "attempts.")