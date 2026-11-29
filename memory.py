# class Product:
    
#     def __init__(self, name, price, stock):
#         self.name = name
#         self.price = price
#         self.stock = stock
    
#     def describe(self):
#         return f"{self.name} : ${self.price}"
    
# p1 = Product("Mug", 12, 5)
# print(p1.describe())

# self refer to the current object, the specific instance the method is working on
# attribute is a properties of object 
# method describes what object can do 










# # Revision
# class Product:
#     def __init__(self, name: str, price: float, stock: int):
#         self.name = name
#         self.price = price
#         self.stock = stock


#     # @property = a method that looks like an attribute: it calculates the answer every time, but you read it without ().
#     @property
#     def in_stock(self) -> bool:
#         if self.stock > 0:
#             return True
#         else:
#             return False
        
# class DigitalProduct(Product):
#     def __init__(self, name: str, price: float, stock: int, download_url: str):
#         super().__init__(name, price, stock)
#         self.download_url = download_url
        

# p1 = Product("Pen", 2.50, 10)
# p2 = Product("Notebook", 5.00, 0)
# print(p1.in_stock)
# print(p2.in_stock)


# import time
# def timer(func):
#     def timer_wrapper():
#         start_time = time.perf_counter()
#         func()
#         end_time = time.perf_counter()
#         # func.__name__ gives you the function's name as text, like "slow_funtion"
#         # :.2f in an f-string rounds to 2 decimal places: f"{number:.2f}"
#         print(f"{func.__name__} : {end_time - start_time:.2f}")
#     return timer_wrapper

# @timer
# def slow_funtion():
#     time.sleep(5)
    
# slow_funtion()

# Task
# 
# Exceptions:
# "Write a function that raises ValueError…"
# Call it inside try/except/finally and print a friendly error message
# def set_price():
#     price = int(input("Enter the price : "))
#     if price <= 0:
#         raise ValueError("Price can't be zero or negative")   # The raise message = what exactly went wrong
#     return price

# try:
#     set_price()
# except ValueError as e:
#     print("Wrong Input.", e) # The except message = how to tell the person
# finally:
#     print("Settings done")
    
# class WrongInputError(Exception):
#     print("Please enter correct input")
    
# class NotInStockError(Exception):
#     print("Item Not in stock")
    
# class Product:
#     def __init__(self, name, price, stock):
#         self.name = name
#         self.price = price
#         self.stock = stock
        
#     def buy(self):
#         if self.stock == 0:
#             raise NotInStockError("No Item Left in Stock")
#         elif self.stock < 0:
#             raise WrongInputError("Please enter correct quantity")



class Product:
    def __init__(self, name: str, price: float, stock: int):
        self.name = name
        self.price = price
        self.stock = stock
        
    @property
    def describe(self):
        print(f"{self.stock} {self.name} left in stock. Each one is {self.price}")
        
    def set_price(price):
        if price <= 0:
            raise ValueError("You are trying to set wrong price")
        return price
    try:
        set_price(0)
    except ValueError as e:
        print("Price Is 0 or negative, ", e)
    finally:
        print("settings done")
        

p1 = Product("pen", 2.50, 15)
p2 = Product("book", 20.50, 10)
p3 = Product("pencil", 1.50, 5)
p4 = Product("eraser", 0, 8)
p1.describe

products : dict[int, Product] = {1:p1, 2:p2, 3:p3, 4:p4}
print(products[2].name)

prices = [p.price for p in products.values()]

cheapest = [n for n in prices if n<1]
print(cheapest)

cheapest_product = [p.name for p in products.values() if p.price < 20]
print(cheapest_product)

from collections import Counter

sentence = "the cat and the hat and the bat".split(" ")
print(Counter(sentence))
        