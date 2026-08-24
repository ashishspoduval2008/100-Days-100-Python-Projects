print("welcome to the rollercoaster")
height= int(input("enter the height of the person: "))
bill = 0
if height > 120:
    print("can enter to the rollercoaster")
    age = int(input("enter your age "))
    if age <= 12:
        print("child should pay $5")
        bill = 5
    elif age < 18:
        print("adult should pay $12")
        bill = 12
    elif 45 <= age <=55:
        print("enjoyy your free ride")
    else:
        print("seniors should pay $7")
        bill = 7
    wants_pic = input("do you want pic? put y for yes and n for no: ")
    if wants_pic == "y":
        bill+= 3
    print(f"your final bill is ${bill}")
else:
    print("sorry come nxt tym")