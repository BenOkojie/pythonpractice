prices = []
foods=[]
print("type exit to checkout")
while True:
    food = input("what food would you  like to purchase")
    price = input("How much is that: ")
    if food=="exit" or price == "exit":
            break
    while type(price) is not float:
        if food=="exit" or price == "exit":
            break
        try:
            price = float(price)
            prices.append(price)
        except:
            print("please enter a valid price or exit")
    foods.append(food)
for i in range(len(foods)):
    print(f"food: {foods[i]}   price: {prices[i]}")