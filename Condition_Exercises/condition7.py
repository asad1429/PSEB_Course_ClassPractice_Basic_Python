
bill_amount = int(input("Enter the bill amount: "))

if bill_amount >= 5000:
    discount = bill_amount * 0.10
    final_amount = bill_amount - discount
    print(f"You are eligible for a 10% discount. Your final bill amount is: {final_amount}")
elif 2000 <= bill_amount < 4999:
    discount = bill_amount * 0.05
    final_amount = bill_amount - discount
    print(f"You are eligible for a 5% discount. Your final bill amount is: {final_amount}")
else:
    print(f"Your bill amount is: {bill_amount}")

