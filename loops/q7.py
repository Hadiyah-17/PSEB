products = [("Laptop", 150000, 3), ("Mouse", 2500, 0), ("Keyboard", 5000, 12), ("Monitor", 45000, 2)]

total_stock_value = 0 
for name, price, quantity in products:
    if quantity == 0:
        print(name, "is out of stock")
    if quantity < 4 and quantity > 0:
        print(name, "is low in stock")
    total_stock_value += price*quantity
print("the total stock value is ", total_stock_value)
    
 


   

