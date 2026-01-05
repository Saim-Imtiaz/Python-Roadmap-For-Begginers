# Walrus operator.

if (n := len([1, 2, 3, 4])) > 3 :
    print(f"List is too long ({n} elements, expected <= 3)")


# Definations.

age : int = 14

name : str = "Saim"

def sum(a : int, b : int) -> int :
    return a + b

print(sum(5, 2))


# Match / Case.

def http_status(status) :
    match status:
        case 200 :
            return "OK"
        case 404 :
            return "Not Found"
        case 500 :
            return "Internal Server Error"
        case _ :
            return "Unknown Status"
        
print(http_status(505))


# Dictionary Merge.

dict1 = {'a' : 1, 'b' : 4 }
dict2 = {'b' : 3, 'c' : 7}

merged = dict1 | dict2
print(merged)


# Exception.

try :
    inp = int(input("Enter a number: "))
    print(inp)

except ValueError as ve :
    print(ve)

except Exception as e :
    print(e)


# Raising an error.

first_input = int(input("Enter first  number: "))
second_input = int(input("Enter second  number: "))

if second_input == 0 :
    raise ZeroDivisionError("You cannot divide a number by 0...")

else :
    print(f"The division of a/b is {first_input / second_input}")


# Try and else

try :
    inp = int(input("Enter a number: "))
    print(inp)

except Exception as e :
    print(e)

else :
    print("Else block run successfully.")


# Try and finally

try :
    inp = int(input("Enter a number: "))
    print(inp)

except Exception as e :
    print(e)

finally :
    print("Finally block run successfully.")


# global keyword

a = 56

def fun() :
    global a
    a = 3
    print(a)

fun()
print(a)


# enumerate function

list = [45, 22, 56, 85]

for index, item in enumerate(list) :
    print(f"The number at index {index} is {item}.")


# list comprehension

list = [4, 2, 5, 8, 9, 7]
squared_list = [i*i for i in list]

print(squared_list)