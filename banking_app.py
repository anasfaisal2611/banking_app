import os

class BankSystem:
    def __init__(self):
        self.accounts_file = "accounts.txt"
        self.transactions_file = "transactions.txt"
        if not os.path.exists(self.accounts_file):
            open(self.accounts_file, 'w').close()
        if not os.path.exists(self.transactions_file):
            open(self.transactions_file, 'w').close()

    def register(self):
        username = input("Enter username: ")
        password = input("Enter password: ")
        if self.user_exists(username):
            print("Username already exists.")
            return
        with open(self.accounts_file, "a") as f:
            f.write(f"{username}|{password}|0\n")
        print("Registration successful.")

    def login(self):
        username = input("Username: ")
        password = input("Password: ")
        with open(self.accounts_file, "r") as f:
            for line in f:
                user, pw, _ = line.strip().split("|")
                if user == username and pw == password:
                    print("Login successful.")
                    return username
        print("Invalid login.")
        return None

    def user_exists(self, username):
        with open(self.accounts_file, "r") as f:
            for line in f:
                user = line.strip().split("|")[0]
                if user == username:
                    return True
        return False

    def update_account(self, username, new_balance):
        lines = []
        with open(self.accounts_file, "r") as f:
            lines = f.readlines()
        with open(self.accounts_file, "w") as f:
            for line in lines:
                user, pw, balance = line.strip().split("|")
                if user == username:
                    f.write(f"{user}|{pw}|{new_balance}\n")
                else:
                    f.write(line)

    def get_balance(self, username):
        with open(self.accounts_file, "r") as f:
            for line in f:
                user, _, balance = line.strip().split("|")
                if user == username:
                    return int(balance)
        return 0

    def deposit(self, username):
        amount = int(input("Enter amount to deposit: "))
        balance = self.get_balance(username) + amount
        self.update_account(username, balance)
        self.log_transaction(username, "Deposit", amount, balance)
        print("Deposit successful.")

    def withdraw(self, username):
        amount = int(input("Enter amount to withdraw: "))
        balance = self.get_balance(username)
        if balance < amount:
            print("Insufficient funds.")
            return
        balance -= amount
        self.update_account(username, balance)
        self.log_transaction(username, "Withdraw", amount, balance)
        print("Withdrawal successful.")

    def transfer(self, sender):
        receiver = input("Enter receiver username: ")
        amount = int(input("Enter amount to transfer: "))
        sender_balance = self.get_balance(sender)
        if not self.user_exists(receiver):
            print("Receiver does not exist.")
            return
        if sender_balance < amount:
            print("Insufficient funds.")
            return
        receiver_balance = self.get_balance(receiver)
        self.update_account(sender, sender_balance - amount)
        self.update_account(receiver, receiver_balance + amount)
        self.log_transaction(sender, f"Transfer to {receiver}", amount, sender_balance - amount)
        self.log_transaction(receiver, f"Transfer from {sender}", amount, receiver_balance + amount)
        print("Transfer successful.")

    def check_balance(self, username):
        balance = self.get_balance(username)
        print(f"Your balance: {balance}")

    def view_transactions(self, username):
        with open(self.transactions_file, "r") as f:
            for line in f:
                if line.startswith(username + "|"):
                    print(line.strip())

    def log_transaction(self, username, action, amount, balance):
        with open(self.transactions_file, "a") as f:
            f.write(f"{username}|{action}|{amount}|{balance}\n")

def main():
    bank = BankSystem()
    while True:
        print("""\n Offline Banking System
1. Register
2. Login
3. Exit""")
        choice = input("Choose option: ")
        if choice == "1":
            bank.register()
        elif choice == "2":
            user = bank.login()
            if user:
                while True:
                    print("""\nWelcome, 
1. Deposit
2. Withdraw
3. Transfer
4. Check Balance
5. Transaction History
6. Logout""".format(user))
                    user_choice = input("Choose option: ")
                    if user_choice == "1":
                        bank.deposit(user)
                    elif user_choice == "2":
                        bank.withdraw(user)
                    elif user_choice == "3":
                        bank.transfer(user)
                    elif user_choice == "4":
                        bank.check_balance(user)
                    elif user_choice == "5":
                        bank.view_transactions(user)
                    elif user_choice == "6":
                        break
        elif choice == "3":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
