# def average_marks(students):
#     total = {}
#     result = {}
#     for name,marks in students.items():
#         if name in result:
#             result[name] += marks
#         else:
#             result[name] = marks
#     return result
# result = average_marks(("Priya", 85),
#     ("Ravi", 45),
#     ("Asha", 90),
#     ("Priya", 70),
#     ("Kiran", 55),
#     ("Ravi", 80))
# print(result)

def withdraw(balance,amount):
    if amount <=0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance-amount
balance = 1000
for amount in[20,-50,5000,300]:
    try:
        balance = withdraw(balance,amount)
        print("withdraw",amount,"-balance now",balance)
    except ValueError as e:
        print(e)
print("Final balance",balance)