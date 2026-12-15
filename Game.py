import random as rr
game=["Rock", "Paper","Scissors"]
num=int(input("Enter the number of rounds you want to play: "))
for i in range(num):
     choose=input("Choose Rock, Paper or scissors:")
     comp_choice=rr.choice(game)
     print(f"You chose {choose}")
     print(f"Computer chose {comp_choice}")
     if choose==comp_choice:
         print("Its a tie")
     elif choose=="Rock" and comp_choice=="Scissors" or choose=="Paper" and comp_choice=="Rock" or choose=="Scissors" and comp_choice=="Paper":
         print("You win")
     elif comp_choice=="Rock" and choose=="Scissors" or comp_choice=="Paper" and choose=="Rock" or comp_choice=="Scissors" and choose=="Paper":
         print("Computer wins")
     else:
         print("Invalid input, please choose Rock, Paper or Scissors")
for m in range (4):
    for j in range (4):
        print("1", end=" ")
    print(" ")

