print("Welcome to Axia Quiz")
response = input("Are you ready to play the quiz? (yes/no) : ")
score = 0
total_question = 3

if response.lower() == "yes":
    answer = input("question 1:what is programming language are you learning now? : ")
    if answer.lower() == "python":
        score += 1
        print(correct)
    else:
        print("Wrong Answer :(")

    answer = input("Question 2: What is your coding instructor's name? :")
    if answer.lower() == "micah":
        score += 1
        print("Correct")
        else:
            print("Wrong Answer :")

    answer = input("Question 3: What are variable? :")
    if answer.lower() == "container":
        score += 1 
        print(Correct)
    else:
        print("Wrong Answer :(")
        
    print("Thank you for Playing. You attempted", score, "questions correctly!")
    mark = (score / total_questions) * 100
    print("Mark obtained:", mark)
    print("BYE!")

    elif reponse.lower() == 'no':
        print("BYE!")
    else:
        print("ou hane entered a wrong respone. Please try again")





 