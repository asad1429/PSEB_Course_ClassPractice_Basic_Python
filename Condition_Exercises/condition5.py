# Level 2: Think a little

temprature = int(input("Enter the temperature in Celsius: "))

if temprature < 10:
    print("Cold, wear a jacket.")
elif 10 <= temprature <= 25:
    print("Pleasant")
elif 26 <= temprature < 35:
    print("Warm")
else:
    print("Very hot, stay hydrated.")
