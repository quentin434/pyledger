# tracker.py
print("Welcome to PyLedger")

description = input("What did you buy? ")
amount_text = input("How much did it cost? $")
amount = float(amount_text)
category = input("Category (Food/Transport/Fun/Other): ")

if amount <= 0:
    print("Amount must be positive. Expense not recorded.")
elif amount > 100:
    print(f"Whoa, big purchase! Recorded: {description} - ${amount:.2f} ({category})")
else:
    print(f"Recorded: {description} - ${amount:.2f} ({category})")
