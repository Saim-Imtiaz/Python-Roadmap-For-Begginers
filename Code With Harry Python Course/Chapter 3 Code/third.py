# To enter good afternoon before a user entered name

user_input = input("Enter Your Name:")
print(f"Good Afternoon {user_input} ")

                # or

print("Good Afternoon", user_input) # let this as a comment


# To fill in a letter template given below

para = '''
    Dear <Name>,
    You are Selected!
    <Date>
'''
name = input("Enter Your Name: ")
date = input("Enter Date: ")
print(para.replace("<Name>", name).replace("<Date>", date))


# To detect double spaces in a string

str = "Moosa is a good  boy"
print(str.find("  ")) # It detected double spaces at index 15


# To replace double spaces with single spaces

str = "Moosa is a  good  boy"
print(str.replace("  ", " ")) # It replaces double spaces with single space


# To format a para using escape sequence characters

para = "Dear Teacher,\n\tthis python course is nice.\n\tThanks!"
print(para)