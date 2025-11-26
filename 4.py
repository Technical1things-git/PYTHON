from datetime import datetime
accountnum = int(input("Enter your account number: "))
print("Your account number is:", accountnum)

transactions = {"credit": 0, "debit": 0}
balance = 0.0

while True:
    t_type = input("Enter transaction type (credit/debit): ")

    if t_type == "done":
        break

    if t_type not in transactions:
        print("Invalid type. Please enter 'credit' or 'debit'.")
        continue

    amount = float(input("Enter amount:"))
    transactions["credit " + str(datetime.now())] = amount
    balance += amount

print("your Transaction:")
print("total credit:", transactions["credit"])
print("total debit:", transactions["debit"])

balance = transactions["credit"] - transactions["debit"]
print("Final Balance is:", balance)
