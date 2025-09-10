import random

# Interactive dice roller
def roll_dice():
    while True:
        num_dice = input("Enter the number of dice to roll (or 'q' to quit): ")
        if num_dice.lower() == 'q':
            print("Goodbye!")
            break
        if num_dice.isdigit():
            rolls = [random.randint(1, 6) for _ in range(int(num_dice))]
            print(f"You rolled: {rolls}")
        else:
            print("Please enter a valid number or 'q' to quit.")

roll_dice()
