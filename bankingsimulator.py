# Python Banking Simulator
# A beginner-friendly terminal banking simulation
# Allows users to check their balance, deposit money, withdraw money,
# and exit the program.
# Created to practise Python fundimentals.
balance = 1000
print ("Welcome to Python Bank!")

print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")
print("4. Exit")
while True:
    choice = input("Please select an option (1-4): ")
    if choice == "1":
        print (f"Your current balance is £{balance} ")
    elif choice == "2":
        Deposit = float(input("Enter the amount you would like to deposit. "))
        if Deposit <= 0:
            print("Please enter a posotive amount.")
        else:
            balance += Deposit
            print (f"Your new balance is £{balance}")
    elif choice == "3":
        Withdraw = float(input("Enter the amount you would like to withdraw. "))
        if Withdraw <= 0:
            print("Please enter a positive amount.")
        elif Withdraw > balance:
            print("Insufficient funds.")
        else:
            balance -= Withdraw
            print (f"Your new balance is £{balance}")
    elif choice == "4":
        print ("Thank you for banking with us!")
        break
