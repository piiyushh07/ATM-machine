balance = 5000
correct_pin = "1234"

pin = input("Enter your 4-digit PIN: ")

if pin == correct_pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print("Your balance is: ₹", balance)

        elif choice == "2":
            amount = float(input("Enter amount to deposit: ₹"))
            balance += amount
            print("Deposit successful!")
            print("Updated Balance: ₹", balance)

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= balance:
                balance -= amount
                print("Please collect your cash.")
                print("Remaining Balance: ₹", balance)
            else:
                print("Insufficient Balance!")

        elif choice == "4":
            print("Thank you for using the ATM!")
            break

        else:
            print("Invalid choice! Please try again.")

else:
    print("Incorrect PIN! Access Denied.")
