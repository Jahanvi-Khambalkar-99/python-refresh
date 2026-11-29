class Product:
    def __init__(self, name, stock, price):
        self.name = name
        self.stock = stock
        self.price = price
        
    @property
    def in_stock(self):
        if self.stock > 0:
            return True
        else: return False
        
