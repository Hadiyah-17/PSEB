a = int(input("Enter Matric marks(1-100): "))
b = int(input("Enter Inter marks(1-100): "))
c = int(input("Enter Test makrs(1-100): "))

if a>100 or b>100 or c>100:
    print("Invalid numbers")
elif a>= 60 and b>= 50 and c>= 70:
    print("Eligible Admission")
else:
    print("Not Eligible for Admission")