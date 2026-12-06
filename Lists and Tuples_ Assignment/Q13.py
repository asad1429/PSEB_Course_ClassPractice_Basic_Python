#Update a price tuple
prices = (250, 400, 150)

# prices[0] = 300
# print(prices)        # Becuase tuple is Immutable, this will raise an error. You cannot change the value of a tuple once it is created.

prices = list(prices) # this will convert the tuple prices into a list
prices[0] = 300
print(prices)

prices += [500]
print(prices)

prices.remove(400)
print(prices)