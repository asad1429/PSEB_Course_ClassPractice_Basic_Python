# Unpacking

point = (3, 7)

x, y = point  # this will unpack the tuple point into two variables x and y
print(x, y)

info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)

name, age, *rest = info  
print(name, age,[*rest])  # this will unpack the tuple info into three variables name, age, and rest. The *rest will capture the remaining elements of the tuple into a list.
numbers = (1, 2, 3, 4, 5, 6)

first, *middle, last = numbers  

print(first, [*middle], last)  # this will unpack the tuple numbers into three variables first, middle, and last. The *middle will capture the remaining elements of the tuple into a list.