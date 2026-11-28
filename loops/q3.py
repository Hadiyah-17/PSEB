prices = [450, 1200, 300, 980, 75]
highPrice = 0
lowestPrice = prices[0]

for i in prices:
    if i > highPrice:
        highPrice = i
if i < lowestPrice:
        lowestPrice = i

       


print(highPrice, "is the highest")
print(lowestPrice, "is the lowest")




# for i in prices:
#     if i >= 1200:
#         print(f"{i} is highest price")
#         i == 450,300,980
#         break
#     else:
#         i = 75
#         print(f"{i} is lowest price")