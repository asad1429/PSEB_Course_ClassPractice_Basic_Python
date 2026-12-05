#Print the first city, the last city, the middle three cities (using slicing) and the whole list reversed
cities = ["Lahore", "Karachi", "Multan", "Quetta", "Peshawar"]
print(cities[0])
print(cities[-1])
print(cities[1:4])
print(cities[::-1])


#Exercise 2: Marks report 
marks = [78, 92, 65, 88, 54]
print(sum(marks))
print(avg := sum(marks) / len(marks))
print(max(marks))
print(min(marks))


#Exercise 3: Shopping list 
shopping_list = ["bread", "milk", "eggs"]
print(shopping_list)
shopping_list.append("rice")
print(shopping_list)
shopping_list.insert(1, "sugar")
print(shopping_list)
shopping_list.remove("milk")
print(shopping_list)
shopping_list.pop()
print(shopping_list)

#Level 2: Think a little 
#Exercise 4: Remove duplicates 
num =  [3, 1, 3, 2, 1, 5]
unique_num = []
for n in num:
    if n not in unique_num:
        unique_num.append(n)
print(unique_num)


#Exercise 5: Even and odd 
even_numbers = [n for n in range(1, 16) if n % 2 == 0]
odd_numbers = [n for n in range(1, 16) if n % 2 != 0]
print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)

# Exercise 6: Rotate a list 
r = [1, 2, 3, 4, 5]
r = r[2:] + r[:2]
print(r)

#Exercise 7: Copy or not? 
a = [1, 2, 3]
b = a 
c = a.copy()
a.append(4)
print(a)
print(b)
print(c) 
# list b will also be updated because it is a reference to list a, while list c remains unchanged because it is a copy of list a.

#Level 3: Tuples 
#Exercise 8: Student record 
student = ("BSIT-12", "Sara", 88)
roll_no, name, marks = student
print(f"Roll No: {roll_no}, Name: {name}, Marks: {marks}")
# student[2] = 95 #this will raise an error because tuples are immutable and cannot be modified after creation.
student_list = list(student)
student_list[2] = 95
print(tuple(student_list)) #this will create a new tuple with the updated marks.

# Vote counter
votes = ("A", "B", "A", "C", "A", "B")
count_of_A = votes.count("A")
count_of_B = votes.count("B")
count_of_C = votes.count("C")
print(f"A = {count_of_A}")
print(f"B = {count_of_B}")
print(f"C = {count_of_C}")

position_of_C = votes.index("C")
print(f"Position of C: {position_of_C}")

#Exercise 10: List of tuples 
students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)]

for x in students:
    name, marks = x
    print(f"{name}  scored {marks} marks.")
    if marks >= 90:
        print(f"{name} is Topper with {marks} marks.")

# Make a list of the names of students who passed (marks 70 or above).
passed_students = []
for x in students:
    name, marks = x
    if marks >= 70:
        passed_students.append(name)
print("Students who passed:", passed_students)


#Challenge 
scores = [45, 82, 67, 91, 73]
for score in scores:
    if score < 91 and score > 73:
        print("Second highest score is:", score)
         