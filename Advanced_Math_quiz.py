import random

print("Welcome to our Advanced math Quiz")
response = input("Are you ready to play the Quiz(yes/no): ").lower()
score = 0
total_question = 0

while response == "yes":
    lhs = random.randint(1, 1000)
    rhs = random.randint(1, 1000)
    operator = random.choice(["add", "sub", "mul", "div"])

    if operator == "add":
        print(f"what is {lhs} + {rhs}?:")
        answer = int(input())

        if answer == (lhs + rhs):
            score += 1
            print("Correct!")
        else:
            print("wrong Answer")
        
    elif operator == "sub":
        print(f"What is {lhs} - {rhs}?:")
        answer = int(input())

        if answer == (lhs - rhs):
            score += 1
            print("Correct")
        else:
            print("wrong answer")

    elif operator == "mul"
        print(f"what is {lhs} * {rhs}:")
        answer = int(input())

        if answer == (lhs * rhs):
            score


    


