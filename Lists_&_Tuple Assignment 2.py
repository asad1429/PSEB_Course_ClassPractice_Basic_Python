# Fruit Market
fruits = ["mango", "guava", "banana", "apple", "orange", "grapes", "peach"]
print(len(fruits), type(fruits)) 
print(fruits[0], fruits[-2])
print(fruits[2:5])
print(fruits[4:8])
print(fruits[5:7])

#2 Mixed data types
student = ["Hamza", 20, True, 3.45]
print(student)
print(type(student[0]))
print(type(student[1]))
print(type(student[2]))
print(type(student[3]))

cities = ("Lahore", "Multan", "Quetta")

new_list = list(cities)

print((new_list), type(new_list))

#task 3 # Is it in the list?

print(f"Multan" in {new_list})