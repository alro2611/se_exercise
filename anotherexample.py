import random

players = ["alisa", "bianka", "severus"]
dice_rolls = []
for player in players:
    roll = random.randint(1,6)
    dice_rolls.append(roll)
for index, player in enumerate(players):
    print(player + " rolled a " + str(dice_rolls[index]))