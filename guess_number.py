import random

computer = random.randint(1,100)

yourip = int(input("Enter the number between 1 and 100: "))

while (yourip != computer):
    if(yourip > computer):
        print("Guessed number is higher than actual.")
    else:
        print("Guessed number is lesser than actual.")
    
    print("Try Again...")

    yourip = int(input("Enter the number between 1 and 100: "))
    
print("You guessed it right...")
print(f'''Computer input: {computer}
Your input: {yourip}''')