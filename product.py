
from operator import add


class Product:
    product_count = 0
    def __init__(self, name, price, inventory, seller):
        self.product_id = Product.product_count
        Product.product_count += 1
        self.name = name
        self.price = price
        self.inventory = inventory
        self.seller = seller
        
    def __str__(self):
        return f"{self.product_id}. name:{self.name},\tprice:{self.price},\tinventory:{self.inventory}"
    
    def sell(self):
        if self.inventory <= 0:
            return False
        self.inventory -= 1
        return True
    
    def add_order(self, order):
        self.seller.add_order(order)

        
class Order:
    order_count = 0
    def __init__(self, product, user):
        self.order_id = Order.order_count
        Order.order_count += 1
        self.user = user
        self.product = product
        
    def __str__(self):
        return f"Product: {self.product}, Ordered by: {self.user}"


class ProductManagement:
    def __init__(self):
        self.products: list[Product] = []
        
    def add_product(self):
        pass

    def __str__(self):
        return ""

    def sell(self, product_id, active_user):
        product: Product = ...
        has_inventory = product.sell()
        if has_inventory:
            order = Order(...)
            active_user.add_order(order)
            product.add_order(order)
            return True
        
        return False
    