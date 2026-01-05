# To find the greatest of 3 numbers.

def greatest(a, b, c) :
    if(a>b and a>c) :
        return a
    elif(b>a and b>c) :
        return b
    elif(c>a and c>b) :
        return c
    
a = 1
b = 2
c = 3
print(greatest(a, b, c))


# To convert farenhite to culcius.

def f_to_c(f) :
    return 5*(f-32)/9

f = int(input("Enter Temprature in Celcius: "))
c = f_to_c(f)
print(round(c, 2))


# To prevent print function to add new line.

print("a", end = "")
print("b", end = "")
print("c", end = "")
print("d")


# To create a recursive function to calculate sum of first (n) natural numbers.

def sum(n) :
    if(n == 1) :
        return 1
    return sum(n - 1) + n

n = int(input("Enter a number: "))
print(sum(n))


# To create a recursive function to print pattern of stars.

def pattern(n) :
    if(n == 0) :
        return
    print("*" * n)
    pattern(n - 1)

pattern(5)


# To convert inches to cms.

def i_to_c(inch) :
    return inch * 2.54

n = int(input("Enter the number: "))
print("The corresponding value in cms is:", i_to_c(n))


# To remove and strip an from a list.

def rem(l, word) :
    n = []
    for item in l:
        if not(item == word) :
            n.append(item.strip(word))
    return n
    
l = ["Saim", "pulli","Gullu", "li"]
print(rem(l, "li"))


# To print multiplication table of a number.

def multiply(n) :
    for i in range(1, 11) :
        print(f"{n} x {i} = {n * i}")

multiply(5)