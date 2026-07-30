#3.Online shopping cart
#suggested classes: product,cart,customer,order
#features:add/remove items,quantity,discount,checkout
#oopconcepts:composition,encapsulation,inheritance 

# ---------------------------------------
# Online Shopping Cart Management System
# ---------------------------------------

class Person:
    def __init__(self, name):
        self.name = name


# Inheritance
class Customer(Person):
    def __init__(self, customer_id, name):
        super().__init__(name)
        self.customer_id = customer_id


class Product:
    def __init__(self, pid, pname, price):
        self.pid = pid
        self.pname = pname
        self.__price = price      # Encapsulation

    def get_price(self):
        return self.__price

    def details(self):
        return f"{self.pid} | {self.pname} | ₹{self.__price}"


# Composition
class Cart:
    def __init__(self):
        self.items = {}

    def add_item(self, product, qty):
        if product.pid in self.items:
            self.items[product.pid]["qty"] += qty
        else:
            self.items[product.pid] = {
                "product": product,
                "qty": qty
            }
        print("Item added to cart.")

    def remove_item(self, pid):
        if pid in self.items:
            del self.items[pid]
            print("Item removed successfully.")
        else:
            print("Product not found in cart.")

    def total_amount(self):
        total = 0
        for item in self.items.values():
            total += item["product"].get_price() * item["qty"]
        return total

    def display_cart(self):
        if not self.items:
            print("Cart is empty.")
            return

        print("\n------ YOUR CART ------")
        for item in self.items.values():
            p = item["product"]
            q = item["qty"]
            print(f"{p.pname} | Qty: {q} | ₹{p.get_price()} each")
        print("-----------------------")


class Order(Cart):
    def checkout(self):
        total = self.total_amount()

        if total >= 5000:
            discount = total * 0.15
        elif total >= 3000:
            discount = total * 0.10
        elif total >= 1000:
            discount = total * 0.05
        else:
            discount = 0

        final = total - discount

        print("\n========== BILL ==========")
        print(f"Total Amount : ₹{total:.2f}")
        print(f"Discount     : ₹{discount:.2f}")
        print(f"Final Amount : ₹{final:.2f}")
        print("==========================")
        print("Order Placed Successfully!")


# --------------------------
# Available Products
# --------------------------

products = {
    1: Product(1, "Laptop", 45000),
    2: Product(2, "Mouse", 600),
    3: Product(3, "Keyboard", 1200),
    4: Product(4, "Headphones", 1800),
    5: Product(5, "USB Drive", 750)
}

customer = Customer(101, "Alice")
cart = Order()

while True:
    print("\n====== ONLINE SHOP ======")
    print("1. View Products")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nAvailable Products")
        for p in products.values():
            print(p.details())

    elif choice == "2":
        pid = int(input("Enter Product ID: "))
        qty = int(input("Enter Quantity: "))

        if pid in products:
            cart.add_item(products[pid], qty)
        else:
            print("Invalid Product ID.")

    elif choice == "3":
        pid = int(input("Enter Product ID to remove: "))
        cart.remove_item(pid)

    elif choice == "4":
        cart.display_cart()

    elif choice == "5":
        cart.display_cart()
        cart.checkout()

    elif choice == "6":
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice.")