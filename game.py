print("Welcome to the Treasure Island!!")
print("Your task is to complete the game")
choice1= input('You\'re on a crossroad you have two options give "right" or "left":') .lower()
if choice1 == "left":
    choice2 = input('you reached next place. you have 2 options "swim" or "wait"') .lower()
else:
    print("sorry game over")
if choice2 =='wait':
    choice3 = input('you have two knock a door,there are "red" , "yellow" and "white: "') .lower()
if choice3 == "red":
    print("beast caught you!!.Game over")
elif choice3 == "yellow":
    print("hurray!! YOU WON THE GAME")
elif choice3 == "white":
    print("your are not allowed here.Game over")
else:
    print("wrong place.. Game over")

               