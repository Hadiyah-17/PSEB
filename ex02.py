age = int(input("Enter your age : "))
if age >= 18:
    print("Eligible to vote")
elif 18-age:
   print("Ineligible to vote and", 18-age, "years left to vote")   

# 1 years left is incorrect do something to make it 1 year left to vote
else:
    yearLeft = 18 - age
    print(f"Not eligible to vote and {yearLeft} years left to vote")