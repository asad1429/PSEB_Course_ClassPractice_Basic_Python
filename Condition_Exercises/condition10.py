blance = 0

blance = int(input("Enter your blance: "))

if blance >= 5999:
    pakege = 5999
    remaining_blance = blance - pakege
    print(f"Pakege activated. Your remaining Blance is: {remaining_blance}")
elif blance < 5999:
    pakege = 5999
    needed_blance = pakege - blance
    print(f" Insufficient balance, need Rs {needed_blance} more ")
else:
    print("Your Blance is Zero")