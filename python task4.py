price = [100,80,90,200,150,50,100]
biggest = price[0]
for x in price:
    if x > biggest:
        biggest = x

        print(x)