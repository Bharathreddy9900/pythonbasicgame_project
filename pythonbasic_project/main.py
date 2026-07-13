import random

'''
1  -> Snake
-1 -> Water
0  -> Gun
'''

computer = random.choice([1, -1, 0])

you = int(input("Enter your choice (1: Snake, -1: Water, 0: Gun): "))

choice_dict = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

print(f"Computer chose: {choice_dict[computer]}")
print(f"You chose: {choice_dict[you]}")

if computer == you:
    print("It's a Draw!")
else:
    if (computer == -1 and you == 1):
        print("You Win!")
    elif (computer == -1 and you == 0):
        print("You Lose!")
    elif (computer == 1 and you == -1):
        print("You Lose!")
    elif (computer == 1 and you == 0):
        print("You Win!")
    elif (computer == 0 and you == 1):
        print("You Lose!")
    elif (computer == 0 and you == -1):
        print("You Win!")
    else:
        print("Invalid input!")
