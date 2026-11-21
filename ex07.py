billAmount = int(input("Give the billing amount: "))
discount = 0
if billAmount >= 5000:
    discount = billAmount * 0.10
elif  billAmount >= 2000:
    discount = billAmount * 0.05
elif billAmount < 2000:
    "The discount is zero"

payable = billAmount - discount
print(f"The billing amount is{billAmount}")
print (f"The discount is {discount}" )
print(f"The payable amount is {payable}")
