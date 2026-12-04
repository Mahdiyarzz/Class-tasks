price_of_product = int(input("enter your product price: "))
quantity = int(input("enter quantity: "))
total_price = price_of_product * quantity
if total_price >= 5000000:
    total_price = total_price - total_price *20 / 100
elif total_price >=2000000 :
    total_price =  total_price - total_price *10 / 100

if price_of_product <=0 :
    print("product price most be greater than 0")
elif quantity >=0 :
    print("quantity most be greater than 0")

    print(total_price)