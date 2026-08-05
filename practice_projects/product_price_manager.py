# Product Price Manager (Dictionary + Set)
# topics: dictionary, set, loops, input validation

product_dict = {}

for i in range(5):
    p = input("Enter Product :")
    while True:
        try:
            product_price = float(input("Enter Product Price :"))
            break
        except ValueError:
            print("Please enter a valid price (number).")
    product_dict[p] = product_price

bought_products_set = set()
total_price = 0

for i in range(3):
    while True:
        bp = input("Enter bought product :")
        if bp in product_dict:               # FIX: previously crashed with KeyError if the product wasn't in the dictionary
            break
        print("That product isn't in the list above. Please enter one of the available products.")
    bought_products_set.add(bp)
    total_price += product_dict[bp]

print("-----Billing-----")
print("Product Available:")
for k, v in product_dict.items():
    print(f"{k} : {v}")

print(" ")
print("Purchased items (duplicates auto removed)")
print("Purchased :", bought_products_set)
for bp, price in product_dict.items():
    if bp in bought_products_set:
        print(f"{bp} : {price}")

print("-----------------------------")
print("Total :", total_price)
