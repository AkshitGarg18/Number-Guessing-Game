import random
print("Welcome To The Number Guessing Game")
dec=input("Do You Want To Play The Game?(Yes/No)-").lower()
if dec=="yes":
    print("Ok So Lets Start")
    print("Generating a Number......")
    numb=int(random.randrange(0,100))
    print("So The Number has been Generated !")
    while True:
        user_input=int(input("Guess The Number Between 0 and 100-"))
        if user_input==numb:
            print("Woahhh! First Try")
        else:
            if numb % 2==0:
                print("The Number Is Even")
            else:
                print("The Number Is Odd")
                
