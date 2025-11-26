menu = {
    "cake": 20,
    "waffle": 45,
    "momo": 30,
    "samosa": 30,
    "pizza": 25
}
print("Choose your item from menu:", menu)

item = input("Enter item name: ")

if item in menu:
    qty = int(input("Enter quantity: "))
    price = menu[item] * qty
    print("Total price:", price, "Rs")

    transaction = {
            "item": item, 
            "quantity": qty, 
            "price": price, 
        }

    print("\ntransaction")
    print("item:", transaction["item"])
    print("quantity:", transaction["quantity"])
    print("price:", transaction["price"])

else:
    print("Item not found.")
