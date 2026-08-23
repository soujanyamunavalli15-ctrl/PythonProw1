def check_balance(balance):
    print("Your balance is:", balance)
    return balance


def deposit(balance):
    amount = float(input("Enter deposit amount: "))
    balance += amount
    print("Amount deposited successfully.")
    return balance


def withdraw(balance):
    amount = float(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance -= amount
        print("Withdrawal successful.")
    else:
        print("Insufficient balance.")

    return balance


# PIN Login
pin = 1234
entered_pin = int(input("Enter your PIN: "))

if entered_pin == pin:
    print("Login successful!")

    balance = 5000

    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            balance = check_balance(balance)

        elif choice == 2:
            balance = deposit(balance)

        elif choice == 3:
            balance = withdraw(balance)

        elif choice == 4:
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice.")

else:
    print("Incorrect PIN!")