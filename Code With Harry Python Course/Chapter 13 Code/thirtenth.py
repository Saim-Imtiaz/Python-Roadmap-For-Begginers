# To input name, marks and phone no of student and format it.

name = input("Enter student name: ")
marks = int(input("Enter your marks: "))
phone_no = int(input("Enter your phone no: "))

print(f"The name of student is {name}, his marks are {marks} and phone no is {phone_no}")


# To print table of 7 vertically.

table = [str(7 * i) for i in range(1, 11)]
s = "\n".join(table)
print(s)



# To filter a list of numbers which are divisible by 5.

def divisible5(n) :
    if (n%5 == 0) :
        return True
    return False

a = [3, 55, 85, 99, 112, 125]
f = list(filter(divisible5, a))
print(f)


# To find maximum of the number in a list

from functools import reduce

l = [1, 56, 58, 89, 85, 56, 125, 45, 854]

def greater(a, b) :
    if(a > b) :
        return a
    return b

print(reduce(greater, l))