print("Welcome to Math Quiz")
response = input("Do you wish to attempt some questions? (yes/no)")
score = 0
total_questions = 5

if response.lower() == "yes":
    answer = int(input("What is 5+5?: "))
    if answer == 10:
        score += 1
        print("Correct Answer")
    else:
        print("Wrong answer")


    answer = int(input("What is 30 * 10: "))
    if answer == 300:
        score += 1
        print("Correct Answer")
    else:
        print("Wrong Answer")


    answer = int(input("What is 9 - 3: "))
    if answer == 6:
        score += 1
        print("Correct Answer")
    else:
        print("Wrong Answer")
    print  
    
    answer = int(input("What is 4 + 5: "))
    if answer ==  9:
        score += 1
        print("Correct Answer")
    else:
        print("Wrong Answer")


    answer = int(input("What is 10 - 5: "))
    if answer == 5:
        score += 1
        print("Correct Answer")
    else:
        print("Wrong Answer")

    ("Thank you for Playing. You attempted", score, "questions correctly!")
    mark = (score / total_questions) * 100
    print("Mark obtained:", mark)
    print("BYE!")

elif response.lower() == 'no':
    print("BYE!")
else:
    print("You have entered a wrong respone. Please try again")

