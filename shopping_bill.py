
# Shopping Bill Calculator

item1 = float(input("Enter first item price: "))
item2 = float(input("Enter second item price: "))
item3 = float(input("Enter third item price: "))

total = item1 + item2 + item3

if total >= 1000:
    discount = total * 0.10
else:
    discount = 0

final_amount = total - discount

print("\n----- SHOPPING BILL -----")
print("Total Amount:", total)
print("Discount:", discount)
print("Final Amount:", final_amount)
