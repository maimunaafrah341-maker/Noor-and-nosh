class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.name} - Rs.{self.price}")

cookies = MenuItem("Choco Chip Cookie", 50)
brownie = MenuItem("Fudge Brownie", 80)
oreo_pops = MenuItem("Oreo Pops", 40)

menu = [cookies, brownie, oreo_pops]  # a list so we can pick by number

print(" Welcome to Noor and Nosh <3")
for i, item in enumerate(menu):
    print(f"{i+1}. ", end="")
    item.display()

class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item, quantity):
        self.items.append((item, quantity))
        print(f"Added {quantity}x {item.name}")

    def show_bill(self):
        print("\n Noor and Nosh Order <3")
        total = 0
        for item, quantity in self.items:
            subtotal = item.price * quantity
            print(f"{item.name} x{quantity} = Rs.{subtotal}")
            total += subtotal
        print(f"Total: Rs.{total}")
        print("THANK YOU <3")

order = Order()

while True:
    choice = int(input("Enter item number: "))

    if choice < 1 or choice > len(menu):
        print("Invalid choice, try again!")
        continue  
    
    selected = menu[choice - 1]
    quantity = int(input("Enter quantity: "))  # ask for quantity
    order.add_item(selected, quantity)       # add the selected item
    
    again = input("Add another item? (yes/no): ")
    if again == "no" :
        break

order.show_bill()
