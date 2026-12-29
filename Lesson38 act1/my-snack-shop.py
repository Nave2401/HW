snack_name = "Biscuit"
price = 1.50
quantity = 10
is_available = True

print("Snack name:", snack_name)
print("Type:", type(snack_name))
print("Price:", price)
print("Type:", type(price))
print("Quantity:", quantity)
print("Type:", type(quantity))
print("Available:", is_available)
print("Type:", type(is_available))

total_stock_value = price * quantity
sale_price = price * 0.8
doubled_stock = quantity * 2

print("Total stock value:", total_stock_value)
print("Sale price:", sale_price)
print("Doubled stock:", doubled_stock)

print("Price under $2:", price < 2)
print("Quantity greater than 5:", quantity > 5)
print("Price exactly $1.50:", price == 1.50)

shop_name = "Quick" + " " + "Bites"
print("Shop name:", shop_name)
print("Number of letters in snack name:", len(snack_name))
print("First letter:", snack_name[0])

price_a = 1.50
price_b = 2.50

print("Before swap:", price_a, price_b)
temp = price_a
price_a = price_b
price_b = temp
print("After swap:", price_a, price_b)
