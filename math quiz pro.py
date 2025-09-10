import random

print("Welcome to math quiz pro")
response =input ("Are you you ready to play the quiz?(y/n): ").lower()
score = 0
total_question = 0

# A function that handle addition
def addValues(x, y):
    print(f"What is {x} + {y}? :")
    answser = int(input())

    if answer == (x + y):
        global score
        score += 1
        print("Correct answer")
    else:
        print("Wrong Answer")
# A function that handle subtraction
def subValues(x,y):
    print(f"What is {x} - {y}? :")
    answer = int(input())

    if answer == (x -y):
        global score
        score +=1
        print("Correct answer")
    else:
        print("Wrong answer")


# A function that handles division
def diValues(x,y):
    print(f"What is {x} / {y}? :")
    answer = float(input())

    if answer == (x/y):
        global score
        score += 1
        print("Correct")
    else:
        print("Wrong")

# A function that handles multipliction
def mulvalues(x, y):
    print(f"What is {x}  * {y}? :")
    answer = int(input())

    if answer == (x * y):
        global score
        score += 1
        print("Correct")
    else:
        print("Wrong answer")


# Iterate until the user enter a "n"
while response == "y":
    Ihs = random.randint(1, 1000)
    rhs = random.randint(1, 1000)
    operator = random.choice(["add", "sub","mul","div"])

    if operator == "add":
        addValues(Ihs, rhs)
    elif operator == "sub":
        subValues(Ihs, rhs)
    elif operator == "mul":
        mulValues(Ihs, rhs)
    elif operator == "div":
        diValues(Ihs, rhs)

    total_question += 1

    response = input("Do you wish to continue? (y/n) :")

# This will only execute if the user attmept one or more question(s)
if total_question > 0:
    print(f"Thank you for playing. You attempted(score) questions correctly!")
    mark = (score / total_questions) * 100
    print(f"Mark obtained: (mark)")

    print("Bye")
            




