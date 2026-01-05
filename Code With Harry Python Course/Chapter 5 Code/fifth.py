# To create a dictionary of urdu words with their english values

words = {
    "madad" : "help",
    "kursi" : "chair",
    "billi" : "cat"
}

word = input("Enter the word you want meaning of: ")
print(words[word])


# To create a set with 8 values given by user

set = set()

n = input("Enter number 1")
set.add(int(n))
n = input("Enter number 2")
set.add(int(n))
n = input("Enter number 3")
set.add(int(n))
n = input("Enter number 4")
set.add(int(n))
n = input("Enter number 5")
set.add(int(n))
n = input("Enter number 6")
set.add(int(n))
n = input("Enter number 7")
set.add(int(n))
n = input("Enter number 8")
set.add(int(n))

print(set)


# Can we have a set with an int or a ??

set = {18 : '18'}
print(set) # Answer is : yes


# What will be the len of set after these operations below??

set = set()
set.add(20)
set.add(20.0)
set.add('20')

print(set, len(set)) # Answer is : 2, because 20 and 20.0 is equal


s = {}, # what is the type to s

s = {}
print(type(s)) # Answer is : <dict>


# To create a blank <dict> and put the keys and values by inputs

dict = {}

name = input("Enter Your Name: ")
lang = input("Enter Your Language: ")
dict.update({name : lang})

name = input("Enter Your Name: ")
lang = input("Enter Your Language: ")
dict.update({name : lang})

name = input("Enter Your Name: ")
lang = input("Enter Your Language: ")
dict.update({name : lang})

name = input("Enter Your Name: ")
lang = input("Enter Your Language: ")
dict.update({name : lang})

print(dict)


# Can you change values in a list which is contained by Set s

# Answer is : No, we cannot change list inside a set.

