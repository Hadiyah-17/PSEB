side1 = int(input("Enter side 1 value: "))
side2 = int(input("Enter side 2 value: "))
side3 = int(input("Enter side 3 value: "))



if side1+side2 <= side3 or side2+side3 <= side1 or side1+side3 <= side2:
    print("Invalid Triangle")
