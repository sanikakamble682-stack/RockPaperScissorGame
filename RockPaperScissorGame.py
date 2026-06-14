#workingFlow 
"""
1.input from user(Rock,Paper,Scisor)
2.computor choice(computer will choice randomly not conditionally)
3.result print

CASES:
A:
Rock - Rock =Tie
Rock -paper= Paper Win
Rock -scissor= Rock Win

B:
Paper-Paper=Tie
Paper-Rock=Paper
Paper-Scissor=Scissor

C:
Scissor-Scissor=Tie
Scissor-Rock=Scissor
Scissor-Paper=Scissor
"""

import random
item_list=["Rock","Paper","Scissor"]

user_choice=input("Enter your move=").capitalize()
computor_choice=random.choice(item_list)

print(f"user choice= {user_choice} ,computer choice={computor_choice}")

if user_choice==computor_choice:
    print("both choices same:= Match Tie")

elif user_choice=="Rock":
    if computor_choice=="Paper":  
     print("Paper covers Rock,computor Win")
    else:
       print("Rock Smaches Scissor,You win")

elif user_choice=="Paper":
    if computor_choice=="Scissor" :
      print("Scissor cut the paper, Computor win")
    else:
       print("paper covers rock,you win")

elif user_choice=="Scissor":
    if computor_choice=="Paper":
      print("Scissor cut the paper, you win")
    else:
       print("Rock smaches scissor, computor Win")

              