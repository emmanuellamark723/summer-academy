import random

# print mulitline instruction
print("winning rules of the game ROCK PAPER SCISSOR are: \n"
      +"Rock vs Paper -> Paper wins \n"
      +"Rock vs Scissors -> Rock wins \n"
      +"paper vs scissors -> Scissors wins \n ")

while True:
    print("Enter your choice \n 1 - Rock \n 2 - Paper \n 3 - Scissors \n")

    #Take the input from user
    choice = int(input("Enter your choice: "))

    #Looping until user enter valid input
    while choice > 3 or choice < 1:
        choice = int(input('Enter a valid choice please 😌: '))

    # Initialize value of choice_name varible corresponding to the choice value
    if choice == 1:
        choice_name = 'Rock'
    elif choice == 2:
        choice_name = 'Paper'
    else:
        choice_name = 'Scissor'

    # print user choice 
    print('user choice is:', choice_name)
    print("Now it's compter's Turn ...")

    # Compter choose randomly any number among 1,2, and 3
    comp_choice = random.randint(1, 3)
    
    #initialize value of comp_choice_name variable corresponding to the choice value
    if comp_choice == 1:
        comp_choice_name = 'Rock'
    elif comp_choice == 2:
        comp_choice_name = 'Paper'
    else:
        comp_choice_name = 'Scissor'
    
    print("Computer choice is:", comp_choice_name )
    print(choice_name, 'vs', comp_choice_name)

    # Determine the winner
    if choice == comp_choice:
        result = "DRAW"
    elif(choice == 1 and comp_choice == 2) or (comp_choice == 1 and choice == 2):
            result = 'Paper'
    elif(choice == 1 and comp_choice == 3) or (comp_choice == 1 and choice == 3):
        result = 'Rock'
    elif(choice == 2 and comp_choice == 3) or (comp_choice == 1 and choice == 3):
        result = 'Scissor'
    
    # print the result 
    if result == "DRAW":
        print("<== It's a tie ==>")
    elif result == choice_name:
        print("<== User wins! ==>")
    else:
        print("<== Computer wins! ==>")

    #Ask if the user wants to play again 
    print("do you want play again? (y/n)")
    ans = input ().lower()
    if ans == 'n':
        break
    
    # After coming out of the whlie loop, print thanks for playing
    print("Thanks for playing!")

    







