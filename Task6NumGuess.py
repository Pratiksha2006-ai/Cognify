import random
num=random.randint(1,100)
while True:
    guess=int(input("Guess the Number(1 to 100): "))
    if guess>num:
        print("Too High")
    elif guess<num:
        print("Too Low")
    else:
        print("Correct Guess!")
        break
