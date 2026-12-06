import random
cpoint=0
upoint=0
tpoint=0
while True:
    print("welcome to rock paper and scissor game!")
    choices=["rock", "paper", "scissor"]
    print("""Rock=1
    Paper=2
    Scissor=3""")
    user_int= int(input("enter number of your choice: "))
    user=choices[user_int-1]
    print("you choose:",user)
    print("now its computers turn...")
    comp=random.randint(1,3)
    computer=choices[comp-1]
    print("computer choose:",computer)
    print("lets see who wins...")
    print(user,"vs",computer)
    if user_int==comp:
        print("its a tie...")
        tpoint+=1
    elif user_int==1 and comp==3 or user_int==2 and comp==1 or user_int==3 and comp==2:
        print("you win!")
        upoint+=1
    else:
        print("computer wins!")
        cpoint+=1

    while True:
        again=input("do you wnat to play again? y/n:")
        if again=="y" or again=="Y" or again=="n" or again=="N":
            break
    if again=="n" or again=="N":
        print("thanks for playing!")
        print("final winner:", "you" if upoint > cpoint else "tie" if upoint == cpoint else "computer")
        print("your score:", upoint)
        print("computer score:", cpoint)
        print("ties:", tpoint)
        break
