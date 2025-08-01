import os
import time
import random
import colorama
from colorama import Back, Fore, Style
colorama.init(autoreset=True)

print("Welcome to the IMPOSSIBLE GAME")
time.sleep(2)
os.system("cls")
print("Your will not make it out alive")
time.sleep(2)
os.system("cls")

colors = "RMYGB"
order = ""
for score in range(0, 21):
    order = order + random.choice(colors)
    for color in order:
        if color=="R":
            os.system("cls")
            print("Memorize:")
            print(Back.RED+color)
            time.sleep(1)
            os.system("cls")
        elif color=="M":
            os.system("cls")
            print("Memorize")
            print(Back.MAGENTA+ color)
            time.sleep(1)
            os.system("cls")
        elif color=="Y":
            os.system("cls")
            print("Memorize:")
            print(Back.YELLOW+color)
            time.sleep(1)
            os.system("cls")
        elif color=="G":
            os.system("cls")
            print("Memorize:")
            print(Back.GREEN+color)
            time.sleep(1)
            os.system("cls")
        elif color=="B":
            os.system("cls")
            print("Memorize:")
            print(Back.BLUE+color)
            time.sleep(1)
            os.system("cls")
    
    guess = input("Ender Color Order: ")
    os.system("cls")
    if guess!= order:
        
        print(f"""GAME OVER!
Your score: {score}
Told ya!
Order was {order}""")
        break

    if score == 20:
        print("You won!")
        break