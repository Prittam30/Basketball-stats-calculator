player_name = input("Player Name: ")
points = int(input("Points: "))
games = int(input("Games: "))

ppg = points / games

print(f"{player_name} averaged {ppg:.2f} PPG.")
