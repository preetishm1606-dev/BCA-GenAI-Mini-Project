#Part 1
def add_item(item, cart=[]):

    cart.append(item)

    return cart


print(add_item("apple"))

print(add_item("banana"))

print(add_item("milk", cart=["bread"]))

print(add_item("eggs"))

#Part b
def add_item(item, cart=None):

    if cart is None:

        cart = []

    cart.append(item)

    return cart

#Part C
def create_cart(owner, discount=0):

    return {

        "owner": owner,

        "items": [],

        "discount": discount

    }


def add_to_cart(cart, name, price, qty=1):

    item = {

        "name": name,

        "price": price,

        "qty": qty

    }

    cart["items"].append(item)


def update_price(price_tuple, new_price):

    try:

        price_tuple[0] = new_price

    except TypeError:

        print("TypeError")


def calculate_total(cart):

    total = 0

    for item in cart["items"]:

        total += item["price"] * item["qty"]

    final_total = total - (total * cart["discount"] / 100)

    return final_total


cart1 = create_cart("Aarav", 10)

add_to_cart(cart1, "Laptop", 50000, 1)

add_to_cart(cart1, "Mouse", 500, 2)


cart2 = create_cart("Vihaan", 5)

add_to_cart(cart2, "Keyboard", 1200, 1)

add_to_cart(cart2, "Headphone", 2500, 1)


print(cart1)

print("Cart1 Total:", calculate_total(cart1))


print(cart2)

print("Cart2 Total:", calculate_total(cart2))


price = (50000,)

update_price(price, 60000)