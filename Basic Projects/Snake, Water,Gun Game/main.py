# Creating Snake, Water, Gun Game...

import random # Importing random module to choose number between -1, 0 and 1


# Values = -1(for water), 0(for gun), 1(for snake)

computerInput = random.choice([-1,0, 1])
userInput = input("Enter Your Choice: ")
inputDict = {"s" : 1, "w" : -1, "g" : 0}
reverseDict = {1 : "Snake", -1 : "Water", 0 : "Gun"}

userChoice = inputDict[userInput]

print(f"You Chose {reverseDict[userChoice]}\nComputer Chose {reverseDict[computerInput]}")

# if, elif or else conditions.

if(computerInput == userChoice) :
    print("Its a draw!")

else :
    if(computerInput == -1 and userChoice == 1) :
        print("You Win!")

    elif(computerInput == -1 and userChoice == 0) :
        print("You Lose!")

    elif(computerInput == 1 and userChoice == -1) :
        print("You Lose!")

    elif(computerInput == 1 and userChoice == 0) :
        print("You Win!")

    elif(computerInput == 0 and userChoice == -1) :
        print("You Win!")

    elif(computerInput == 0 and userChoice == 1) :
        print("You Lose!")

    else :
        print("Something Went Wrong!")