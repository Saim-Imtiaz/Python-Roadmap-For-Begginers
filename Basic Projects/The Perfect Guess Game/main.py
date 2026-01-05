# To guess a random number...

import random

# Generate a random number between 1 and 100
random_num = random.randint(1, 100)
    
user_input = -1
score = 0

while(user_input != random_num) :
    score += 1
    user_input = int(input("Enter Number: "))

    if(user_input > random_num) :
        print(f"The number is less than {user_input}")
    
    elif(user_input < random_num) :
        print(f"The number is greater than {user_input}")

print(f"You have gueesed the number {random_num} correctly in {score} attempts.")