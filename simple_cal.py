# Get LHS
lhs = float(input("enter left operand: "))

#Get RHS
rhs = float(input("enter right operand:    "))

# get operator
print("""
      select an operator from operator from the option below.
      enter 1 for Addition (+)
      enter 2 for Subtraction (-)
      enter 3 for Division (/)
      enter 3 for multiplication(*)
""")
operator = int(input())

# perform caculation 
if operator == 1:
    print(lhs + rhs)
elif operator == 2:
    print(lhs - rhs)
elif operator ==3:
    print(lhs / rhs)
elif operator ==4:
    print(lhs * rhs)
else:
    print("wrong operator, please check try again")

