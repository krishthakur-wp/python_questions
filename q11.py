menu = {"Pizza": 100, "Burger": 50}
total = 0

while True:
    item = input("Enter item (or exit): ")
    if item == "exit":
        break
    total += menu.get(item, 0)

tax = total * 0.1
print("Total:", total + tax)