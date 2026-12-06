a = [1, 2, 3]

b = [4, 5]
c = a + b  # this will create a new list c that contains the elements of a followed by the elements of b
print(c, a)

a.extend(b) # this will modify the list a in place by adding the elements of b to the end of a
print(a)