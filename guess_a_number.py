import random

print("Welcome to Random Number Guessing Game")
print("you have 7 chances to guess the number. Let's start!")

low = int(input("Enter the Lower Bound: "))
high = int(input("Enter the Upper Bound: "))

print(f"\nYou have 7 chance to guess the number between {low}  and {high}. Let's play")

# Let the computer pick a random number between the range of low and high
num = random.randint(low, high)
total_chances = 7
guess_counter = 0

while guess_counter < total_chances:
    guess_counter += 1     # guess_counter = guess_counter + 1
    guess = int(input("Enter your guess: "))

    if guess == num:
        print(f"Correct! The number is {num}. You guessed it in {guess_counter} attempts")
        break
    elif guess > num:
        print("Too high! Try a lower number") 
    elif guess < num:
        print("Too low! Try a higher number")
    elif guess_counter >= total_chances and guess > num:
        print(f"Sorry! The number is {num}. Better luck next time.")

print(f"The number is {num}")
print("Thank you for Playing the Number Guessing Game")