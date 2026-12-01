#Part A
#Task 1  
print('Quetta')
print("Quetta")

#2. Print this line. It has a single quote inside, so choose the right outer quotes: It's a sunnay day in Lahore 

print("It's a sunny day in Lahore")

#3. Print this line. It has double quotes inside: Our teacher said "Well done"

print('Our Teacher said "Well done"')


#Task 2: Variables and multiline strings

#1. Store "Bahawalpur" in a variable named city and print it

city = "Bahawalpur"

print(city)

#2. Store this 3-line address in a variable named address using triple quotes, then print it

address ='''Hous 12 , Street 5
Model Town 
Bahawalpur'''

print(address)

#Part B: Indexing, looping, length and checking

#Task 3: Indexing

#word = "Pakistan" . Using square brackets, print the first letter, the letter at index 3, and the last letter (use a negative index)

word = "Pakistan"

print(word[0])
print(word[3])
print(word[7])

#Task 4: Loop through a string
#Use a 
#for loop to print each letter of "Multan" on its own line

city = "Multan"

for i in city:

    print(i)

#Task 5: Length
# Print the length of "Islamabad" and of "Minar e Pakistan" . Write a commentexplaining why the second answer is 16 and not 14

cap = 'Islamabad'

text = 'Minar e Pakistan'

print(len(cap))
print(len(text))

#Task 6: in and not in

sentance = "Python is easy and fun"

print("easy" in sentance)
print("hard"  not in sentance)

if sentance == "fun":
    print("Yes, 'fun' is present")
else:
    print("No, 'boring' is NOT present")

#Part C: Slicing
 # Task 7: Slice a city name

city = "Faisalabad"

print(city[0:6])
print(city[0:3])
print(city[6:10])
print(city[6:9])
print(city[-1])

#Task 8: Slice a phone number
phone = "0300-1234567"

print(phone[0:5])
print(phone[5:13])
print(phone[-3:])

#Part D: Modify strings

s = " Welcome to   python   class"
#sentance = " ".join(s.split())
sentance = s.strip()
print(sentance)
Cap_S = sentance.upper()
print(Cap_S)
Small_S = Cap_S.lower()
print(Small_S)

#Task 10: replace()

line = "I live in Lahore"
new_line = line.replace("Lahor", "Krachi")

print(line)
print(new_line)

#Task 11 : split()
line_1 = "Ali,Sara,Hamza"
new_l_1 = line_1.split(",")

line_2 =  "Lahore-Multan-Quetta"
new_l_2 = line_2.split("-")

print(new_l_1)
print(new_l_2)

# Part E: Concatenation and f-strings

#Task  12: Join strings with +

first = "Ayesha"
last = "Khan" 

print(first + last)
print(first +" "+ last)
print(first +" "+ last)
print("Welcome", first + " " + last)

#Task 13: Fix the error
age = 20

 
print(f"Ayesha is ", age)

#Task 14 
price = 250
qty = 3
Total = price * qty

print(f"Price: {price} Total for 3 items: {Total} (:.2f)")