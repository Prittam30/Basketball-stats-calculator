
print("================================")
print("       CLUTCH PLAYER")
print("  NBA PLAYER PERFORMANCE ANALYSER")
print("================================")

player_name = input("Enter player name: ")

total_points = int(input("Enter total regular-season points: "))
games_played = int(input("Enter total games played: "))

clutch_points = int(input("Enter total clutch points: "))
clutch_games = int(input("Enter clutch games played: "))

if games_played <= 0 or clutch_games <= 0:
    print("Error: Games played must be greater than zero.")

else:
    regular_ppg = total_points / games_played
    clutch_ppg = clutch_points / clutch_games

    print("\n========== PLAYER REPORT ==========")
    print(f"Player: {player_name}")
    print(f"Regular Season PPG: {regular_ppg:.2f}")
    print(f"Clutch PPG: {clutch_ppg:.2f}")

    print("==================================")
