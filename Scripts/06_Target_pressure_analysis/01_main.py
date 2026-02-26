import pandas as pd

df = pd.read_csv(r"C:\Users\Amman\OneDrive\Desktop\DA project 2 - IPL\ipl_featured.csv")

target_win_rate = df.groupby('target_category')['is_chasing_win'].mean() * 100

print("Chasing Win % by Target Category:")
print(target_win_rate)

pressure_success = df.groupby('high_pressure_match')['is_chasing_win'].mean() * 100

print("Chasing Success in High Pressure Matches:")
print(pressure_success)

team_pressure = df[df['high_pressure_match']==1].groupby('winner').size()

print("Teams Winning High Pressure Matches:")
print(team_pressure)

target_win_rate.to_csv("target_category_win_rate.csv")
pressure_success.to_csv("pressure_match_success.csv")
team_pressure.to_csv("team_high_pressure_wins.csv")