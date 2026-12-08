print("CLUTCH PLAYER")
print("NBA PLAYER PERFORMANCE ANALYSER")
print("========================================")

player_name = input("Enter player name: ")

total_points = int(input("Enter total regular-season points: "))
games_played = int(input("Enter total games played: "))

clutch_points = int(input("Enter total clutch points: "))
clutch_games = int(input("Enter clutch games played: "))

if games_played <= 0 or clutch_games <= 0 or clutch_games > games_played:
    print("Error: Invalid games played. Clutch games must be greater than 0 and cannot exceed total games.")
else:
    regular_ppg = total_points / games_played
    clutch_ppg = clutch_points / clutch_games

    print("\n========= PLAYER REPORT =========")
    print(f"Player: {player_name}")
    print(f"Regular Season PPG: {regular_ppg:.2f}")
    print(f"Clutch PPG: {clutch_ppg:.2f}")

    if clutch_ppg > regular_ppg:
        diff = clutch_ppg - regular_ppg
        print(f"Verdict: Clutch Riser (+{diff:.2f} PPG in the clutch)")
    elif clutch_ppg < regular_ppg:
        diff = regular_ppg - clutch_ppg
        print(f"Verdict: Clutch Drop-Off (-{diff:.2f} PPG in the clutch)")
    else:
        print("Verdict: Consistent (Same PPG in regular season and clutch)")

    print("=================================")