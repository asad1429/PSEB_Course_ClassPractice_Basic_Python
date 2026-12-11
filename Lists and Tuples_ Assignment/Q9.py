#Three ways to copy
original = [10, 20, 30]
ref = original
c1 = original.copy()
c2 = list(original)
c3 = original[:]

original.append(40)

ref[0] = 99

print(original, ref, c1, c2, c3)


