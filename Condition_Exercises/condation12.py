#Ride fare calculator

km = int(input("Enter how many KM travel: "))
time = int(input("Enter travel time if in 24 hrs formate: "))

Fare = 100 

if 22 <= time >= 6:
    rent = Fare + km * 40
    print(f"Your rent is {rent}")
else:
    rent = Fare + km
    print(f"Your rent is ,{rent}")
