
class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
       
    def _show(self): 
            print(f"Brand: {self.brand}, Model: {self.model}, Price: {self.price} Rs")
        
m1= Mobile("Samsung", "S23", 200000)
m2= Mobile("Vivo", "Vivo V6", 40000)
m3= Mobile("Oppo", "Oppo F6", 90000)
m1._show()
m2._show()
m3._show()


