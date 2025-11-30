# Global balance variable
balance = 0.0

def create_account(initial_balance=0.0):
    global balance
    balance = initial_balance
    print(f"Account created with amount: {balance}")

def deposit(amount):
    global balance
    if amount <= 0:
        print("Deposit amount must be positive.")
        return
    balance += amount
    print(f"Deposited {amount}. New balance: {balance}")

def withdraw(amount):
    global balance
    if amount <= 0:
        print("Withdrawal amount must be positive.")
        return
    if amount > balance:
        print("Insufficient funds.")
        return
    balance -= amount
    print(f"Withdrew {amount}. New balance: {balance}")

def get_balance():
    return balance


# Fns calling
op_bal = input("Enter opening amount:")
create_account(int(op_bal))
dep = input("Enter deposit amount:")
deposit(int(dep))
wthdrw = input("Enter withdrawal amount:")
withdraw(int(wthdrw))
print("Final balance:", get_balance())
