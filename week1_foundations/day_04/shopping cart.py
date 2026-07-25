cart = []
cart.append("apple")
cart.append("banana")
cart.append("orange")
print(*cart)
cart.remove("banana")
print("Cart after removing banana:", *cart)
print("Total items in cart:", len(cart))
