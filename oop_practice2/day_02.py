class Menu:
    def __init__(self,name,price):
        self.name = name
        self.price = price
    

class Restaurant:
    def __init__(self,name):
        self.name = name
        self.menu = []

    def add_item(self,*item):
        self.menu.extend(item)

    def show(self):
        for i,item in enumerate(self.menu):
            print(f'index:{i},{item.name},{item.price}')

    def remove_dish(self,index):
        self.menu.pop(index)

class Order:
    def __init__(self,name):
        self.name = name
        self.items = []

    def order(self,*dish):
        self.items.extend(dish)
        print('Order placed Successfully')
    def bill(self):
        return sum(item.price for item in self.items)

pizza = Menu("Pizza", 450)
burger = Menu("Burger", 250)
fries = Menu("Fries", 150)
sandwich = Menu("Sandwich", 200)
fried_chicken = Menu("Fried Chicken", 320)
hot_dog = Menu("Hot Dog", 180)
taco = Menu("Taco", 220)
nuggets = Menu("Chicken Nuggets", 240)
wrap = Menu("Chicken Wrap", 210)
momo = Menu("Momo", 180)

fast_food = Restaurant('fast_food')

fast_food.add_item(pizza,burger,fries,sandwich,hot_dog,taco,wrap,momo)
fast_food.show()

biraj = Order('Biraj')
biraj.order(pizza,burger,fries,taco)
print(f"Total bill:{biraj.bill()}")