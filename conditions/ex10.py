balance = int(input("Enter your balance: "))
package = int(input("Enter package price: "))

valid = balance - package
if valid >=  balance:
    print("Package Activated")
else:
    print("Package Not Activated")