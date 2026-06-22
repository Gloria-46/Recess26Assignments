balance = int(input("Enter your current balance: "))

while balance > 0:
    action = int(input("Enter 1 to deposit or 2 to withdraw: "))
    if action == 1:
        deposit = int(input("Enter the amount to deposit: "))
        balance += deposit
        print(f"Your new balance is: {balance}")
    elif action == 2:
        withdraw = int(input("Enter the amount to withdraw: "))
        balance -= withdraw
        if balance < 0:
            print("Insufficient funds. Transaction cancelled.")
        else:
            print(f"Your new balance is: {balance}")