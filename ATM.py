balance = 2000
pin = int (input("Enter your pin: "))
if pin == 1307:
    print("Which transaction do you want to perform?")
    print("1.Balance\n2.Deposit\n3. Withdraw\n4. Exit")

    transaction = int(input("Enter your choice:(1-4)"))

    if transaction == 1:
        print("Your balance is:R ", balance)
    elif transaction == 2:
        amount= int(input("Enter the amount to be deposited:R "))
        balance += amount
        print("Your new balance is:R", balance)
    elif transaction == 3:
        amount = int(input("Enter the amount to be withdrawn:R "))
        if amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print("Your new balance is:R ", balance)
    elif transaction == 4:
        print("Thank you for using our ATM. Goodbye!")