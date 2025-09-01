import random

yourip = input("Enter your choice(r=rock/p=paper/s=scissor/exit): ")

while not(yourip == "exit"):
    computer = random.choice([-1, 0, 1])
    yourdict = {"r" : -1, "p" : 0, "s" : 1}
    reversedict = {-1 : "rock" , 0 : "paper", 1 : "scissor"}
    you = yourdict[yourip]

    print(f"Your input {reversedict[you]} \nComputer input {reversedict[computer]}")

    if (computer == you):
        print("It draws")
    else:
        if(you == -1 and computer == 0):
            print("Computer wins...")
        elif(you == -1 and computer == 1):
            print("You wins...")
        elif(you == 0 and computer == -1):
            print("You wins...")
        elif(you == 0 and computer == 1):
            print("Computer wins...")
        elif(you == 1 and computer == -1):
            print("Computer wins...")
        elif(you == 1 and computer == 0):
            print("You wins...")
        else:
            print("Something went wrong!")
    
    yourip = input("Enter your choice(r=rock/p=paper/s=scissor/exit): ")