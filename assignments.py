
import random
import time

print("🌑 Welcome to DODGE THE ROCKS!")
print("Avoid the falling rocks as long as you can!")
print("Use 'L' to move left, 'R' to move right, and 'Q' to quit.\n")

#

player_position = 3
score = 0
speed = 1.0

while True:
    rock_position = random.randint(1, 5)
    print(f"Rock is falling in lane {rock_position}")
    # TODO 7: Print the player’s current lane and score.

    move = input("Move (L/R/Q): ").strip().upper()

    if move ==  "Q":
        print("You quit the game!")
        break
    if move == "L" and player_position > 1: subtract = 1
    elif move == "R" and player_position < 5: add = 1
    else:
        print("you stayed in the same lane")

if player_position == rock_position:
    print("hit and break")
else:
    print("you dodged the rock!")
    print("⚡ the rocks are falling faster")
    if streak == 3:
        print("🔥 DODGE STREAK!")


print(f"[1][2][3][4][5]")
print(f"Rock in {rock_position} | Player in {player_position}")

    time.sleep(speed)


print(f"Game Over! Your final score was {score}")
print("Thanks for playing DODGE THE ROCKS!")
