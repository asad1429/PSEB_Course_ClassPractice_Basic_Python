#The comma rule
a1 = ("Pakistan") # this is a string because it is not followed by a comma
print(type(a1), end=" ")
a2 = ("Pakistan",) # this is a tuple because it is followed by a comma
print(type(a2))


a3 = ["Ali", "Sara"]
tuple = tuple(a3) # this will convert the list a3 into a tuple
print(tuple, type(tuple))