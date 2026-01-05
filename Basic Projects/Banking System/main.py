# Banking System.

def show_balance() :
    print(f"Your balance is ${balance : .2f}")

def deposit() :
    deposit_amount = float(input("Enter an amount to be deposited: "))

    if deposit_amount < 0 :
        print("That's not a valid amount.")
    else :
        return deposit_amount

def withdraw() :
        withdraw = float(input("Enter an amount to withdraw: : "))

        if withdraw < 0 :
            print("That's not a valid amount.")
        else :
            return withdraw

balance = 0
is_running = True

while is_running :
    print()
    print("Banking Program...")
    print("1. Show Balance")
    print("2. Deposit")
    print("3. WithDraw")
    print("4. Exit")

    user_choice = input("Enter your choice (1-4): ")

    if user_choice == '1' :
        show_balance()

    elif user_choice == '2' :
        balance += deposit()
        print("Your amount is deposited successfully.")
    
    elif user_choice == '3' :
        balance -= withdraw()
        print("Your amount is withdraw successfully.")
    
    elif user_choice == '4' :
        is_running = False

    else :
        print("That is not valid choice.")

print("Thank You! Have a nice day.")