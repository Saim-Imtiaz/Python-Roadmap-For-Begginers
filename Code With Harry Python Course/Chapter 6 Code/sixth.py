# Quick Quiz...

age = int(input("Enter Your Age: "))

if(age >= 18) :
    print("Yes")
else :
    print("No")


# To  find the greatest of 4 numbers entered by user.

a = int(input("Enter First Number: "))
b = int(input("Enter Second Number: "))
c = int(input("Enter Third Number: "))
d = int(input("Enter Fourth Number: "))

if(a > b and a > c and a > d) :
    print("Greatest number is a", a)

if(b > a and b > c and b > d) :
    print("Greatest number is b", b)

if(c > a and c > b and c > d) :
    print("Greatest number is c", c)

if(b > a and d > b and d > c) :
    print("Greatest number is d", d)


# To find a student has passed or failed.

sub1 = int(input("Enter Marks Of 1st Subject: "))
sub2 = int(input("Enter Marks Of 2nd Subject: "))
sub3 = int(input("Enter Marks Of 3rd Subject: "))

total_percentage = (100 * (sub1 + sub2 + sub3))/300
print(total_percentage)

if(total_percentage >= 40 and sub1 >= 33 and sub2 >= 33 and sub3 >= 33) :
    print("You are Pass: ", total_percentage)

else :
    print("You are fail: ", total_percentage)


# To detect a spam message.

p1 = "Make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

message = input("Enter your comment: ")
if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message)) :
    print("This message is a spam")

else :
    print("This message is not a spam")


# To detect whether a user name has more than 10 characters or not

user_name = input("Enter Your Name: ")

user_name_lenhth = len(user_name)

if(user_name_lenhth == 10) :
    print(f"{user_name} has 10 characters.")

elif(user_name_lenhth > 10) :
    print(f"{user_name} has more than 10 characters.")

else :
    print(f"{user_name} has less than 10 characters.")


# To find out whether a name is present in list or not.

list = ["saim", "hadi", "moosa", "gullu", "pulli"]

name = input("Enter The Name To Find: ")

if(name in list) :
    print(f"{name} is present in list.")

else :
    print(f"{name} is not present in list.")


# To find whether a given post is talking about "saim" or not.

post = input("Enter Your Post: ")

if("Saim".lower() in post.lower()) :
    print("This post is talking about Saim")

else :
    print("This post is not talking about Saim")

# To calculate the grade of a student from his marks.

marks = int(input("Enter The Marks: "))

if(marks >= 90 and marks <= 100) :
    print("Your Grade is: Ex")

elif(marks >= 80 and marks <= 90) :
    print("Your Grade is: A")

elif(marks >= 70 and marks <= 80) :
    print("Your Grade is: B")

elif(marks >= 60 and marks <= 70) :
    print("Your Grade is: C")

elif(marks >= 50 and marks <= 60) :
    print("Your Grade is: D")

elif(marks < 50) :
    print("Your Grade is: F")

elif(marks > 100) :
    print("Total Marks are 100. Enter Valid Marks.")

elif (marks >= -1) :
    print("Enter Valid Marks")