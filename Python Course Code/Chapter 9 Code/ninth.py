# To read a file and and find out whether it contains the word twinkle.

# f = open("file.txt")
# content = f.read()
# if("twinkle" in content.lower()) :
#     print("Twinkle is present in this file.")

# else :
#     print("Twinkle is not present in this file.")

# f.close()


# To play a game and update score in txt file.

# import random

# def game() :
#     print("Game is running...")
#     score = random.randint(1, 62)

#     with open("hiscore.txt") as f :
#         hiscore = f.read()
#         if(hiscore != "") :
#             hiscore = int(hiscore)
#         else :
#             hiscore = 0
        
#     print(f"Your Score is: {score}")
#     if(score > hiscore) :
#         with open("hiscore.txt", "w") as f :
#             f.write(str(score))

#     return score

# game()


# 