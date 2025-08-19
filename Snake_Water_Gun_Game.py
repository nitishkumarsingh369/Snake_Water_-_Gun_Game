#Game Rule
'''
"If both opponent and you choose same gime will tie"
"If opponent chose snake and you choose water that means snake 
drink water and you loose or if you choose gun you will kill 
snake and you win"
"If opponent chose water and you choose gun that means gun fall 
in water and you loose or if you choose snake ,snake will drink
water and you win"
"If opponent chose Gun and you choose water that means gun fall 
in water and you win or if you choose snake ,gun you will kill 
snake and you loose"
'''

import random

def gameWin(opponent, you):
    if opponent == you:
        return None

    elif opponent == 's':
        if you=='w':
            return False
        elif you=='g':
            return True
    
    elif opponent == 'w':
        if you=='g':
            return False
        elif you=='s':
            return True
    
    elif opponent == 'g':
        if you=='s':
            return False
        elif you=='w':
            return True

print("opponent Turn: Choose Snake(s) Water(w) or Gun(g)?")
randNo = random.randint(1, 3) 
if randNo == 1:
    opponent = 's'
elif randNo == 2:
    opponent = 'w'
elif randNo == 3:
    opponent = 'g'

you = input("Your Turn:Choose Snake(s) Water(w) or Gun(g)?\n")

a = gameWin(opponent, you)

print(f"Opponent choose {opponent}")
print(f"You choose {you}")

if a == None:
    print("The game is a tie!")
elif a:
    print("Good Job, You Win!")
else:
    print("Better Luck Next Time, Opponent Win!")