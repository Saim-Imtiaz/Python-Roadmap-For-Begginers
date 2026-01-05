# To open 3 files and print if any file is not present.

try :
    with open("1.txt", "r") as f :
        print(f.read())

except Exception as e :
    print(e)

try :
    with open("2.txt", "r") as f :
        print(f.read())

except Exception as e :
    print(e)

try :
    with open("3.txt", "r") as f :
        print(f.read())

except Exception as e :
    print(e)


# To print third, fifth and seventh element of list using enumerate func.

list = [1, 2, 3, 4, 5, 6, 7, 8]

for i, item in enumerate(list) :
    if i == 2 or i == 4 or i == 6 :
        print(item)


# To print table of user entered num using comprehension list.

num = int(input("Enter a number: "))

table = [num * i for i in range(1, 11)]
print(table)


# To display a/b where a and b are intergers. if b = 0 display infinite by handling the 'ZeroDivisionError'.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if b == 0 :
    raise ZeroDivisionError("You cannot multiply a number with 0...")

else :
    print(a/b)


# To write table of random number in file.

num = int(input("Enter a number: "))

table = [num * i for i in range(1, 11)]

with open("table.txt", "a") as f :
    f.write(f"Table of {num} is: {str(table)} \n")