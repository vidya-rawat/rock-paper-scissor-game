import random;
while(1):
    ch=input("Rock,Paper or Scissor? (r/p/s) : ")
    
    if ch.lower()=='r':
        l=['s','p']
        comp=random.choice(l)
        if(comp=='p'):
            print("you chose 🪨")
            print("Computer chose 📃")
            print("You Lose")
        else:
            print("you chose 🪨")
            print("Computer chose ✂️")
            print("You Win")
    elif ch.lower()=='p':
        l=['r','s']
        comp=random.choice(l)
        if(comp=='r'):
            print("you chose 📃")
            print("Computer chose 🪨")
            print("You Win")
        else:
            print("you chose 📃")
            print("Computer chose ✂️")
            print("You Lose")
    elif ch.lower()=='s':
        l=['r','p']
        comp=random.choice(l)
        if(comp=='r'):
            print("you chose ✂️")
            print("Computer chose 🪨")
            print("You Lose")
        else:
            print("you chose ✂️")
            
            print("Computer chose 📃")
            print("You Win")
    else:
        print("invalid choice")

    game=input("Continue? y/n : ")

    if(game.lower()=='n'):
        print("game end...")
        break