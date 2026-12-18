class User:
    def __init__(self, user_name, password):
        self.user_name = user_name
        self.password = password
        
    def check_login(self, name, pas):
        if self.user_name == name and self.password == pas:
            return True
        return False
    
    def add_order(self, order):
        self.orders.append(order)
        
    def get_orders(self):
        order_list = ""
        for order in self.orders:
            order_list += f"{order}\n"
        return order_list
        
    
    def __str__(self):
        return self.user_name

  

class Customer(User):
    def __init__(self, user_name, password):
        super().__init__(user_name, password)
        self.role = "customer"
        self.orders = [] 



class Seller(User):
    def __init__(self, user_name, password):
        super().__init__(user_name, password)
        self.role = "seller"
        self.products = []
        
    def add_product(self, product):
        self.products.append(product)
        
    



class User_Management:
    def __init__(self):
        self.users : list[User] = []
        
    def sign_up(self, name, pas, role):
        for i in self.users:
            if str(i) == name:
                return None
        if role == "customer":
            new_user = Customer(name, pas)
        elif role == "seller":
            new_user = Seller(name, pas)
        self.users.append(new_user)
        return new_user
                   
        
    def log_in(self, name, pas):
        for i in self.users:
            if i.check_login(name, pas):
                return User
        return None
            
                
        
    