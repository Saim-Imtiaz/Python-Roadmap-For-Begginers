# To make Cafe Managment System.

menu_dict = {
    'Salad' : 70,
    'Coffee' : 100,
    'Burger' : 120,
    'Shawarma' : 150,
    'Pasta' : 250,
    'Pizza' : 350
}

print("Welcome To Our Restaurant.")

for key, value in menu_dict.items() :
    print(f"{key}: {value}")

order_total = 0

item1 = input("Enter the name of item you want to order: ").capitalize()
if item1 in menu_dict :
    order_total += menu_dict[item1]
    print(f"Your item {item1} has been added to your order.")

else :
    print(f"Sorry! Sir {item1} is not available.")

another_order = input("Do you want to add another item. (Yes/No)").capitalize()

if another_order == "Yes" :
    item2 = input("Enter the name of second item you want to order: ").capitalize()
    if item2 in menu_dict :
        order_total += menu_dict[item2]
        print(f"Your item {item2} has been added to your order.")
    
    else :
        print(f"Sorry! Sir {item2} is not available.")

print(f"Your total bill is Rs: {order_total}")