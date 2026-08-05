# Bill Generator
# topics: input(), type casting, variables, operators, formatted print, try/except

try:
    product = input("Enter product :")
    price = float(input("Enter price :"))
    quantity = int(input("Enter quantity :"))
except ValueError:
    print("Invalid input! Price must be a number and quantity must be a whole number.")
else:
    total_price = price * quantity
    gst = total_price * 18 / 100
    discount = total_price * 10 / 100
    final_price = (total_price + gst) - discount

    print("----------Bill----------")
    print("Product name   :", product)
    print("Quantity       :", quantity)
    print("------------------------")
    print("Total price    :", total_price)
    print("Discount (10%) :", discount)
    print("GST (18%)      :", gst)
    print("------------------------")
    print("Final Price    :", round(final_price, 2))
    print("------------------------")
