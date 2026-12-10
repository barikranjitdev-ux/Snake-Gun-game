
import random 

def game_win(user, computer):
    if user == computer:
        return None

    if user == "s" and computer == "w":
        return True
    if user == "w" and computer =="s":
        return False 
    
    if user == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False
    
    if user == "g" and computer == "s":
        return True
    if user == "s" and computer == "g":
        return False
    
    
rand_no =random.randint(1,50)

print("Computer's turn: Snake(s), Water (w), Gun (g)")
if rand_no == 1:
    computer = "s"
elif rand_no == 2:
    computer = "w"      
else:
    computer = "g"

user = input("Your turn: Snake(s), Water (w), Gun (g): ").lower()

result = game_win(user,computer)
print(f"\nyou chose: {user}")
print(f"\n computer chase: {computer}")
if result is None:
    print("its a draw!")

elif(result):
    print("you win!")
else:
    print("you lose!!")