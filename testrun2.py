import random
players = ["Alisa", "Bob", "Charlie"]
dice_rolls = []
for player in players:
    roll = random.randint(1, 6)
    dice_rolls.append(roll)
print(dice_rolls)