import pandas as pd

df = pd.read_csv(r"C:\Users\Amman\OneDrive\Desktop\DA project 2 - IPL\ipl_featured.csv")

toss_win_percent = df['toss_match_win'].mean() * 100
print("Toss Winner Match Win %:", toss_win_percent)

print(df['toss_decision'].value_counts())

decision_win_rate = df.groupby('toss_decision')['toss_match_win'].mean() * 100
print(decision_win_rate)

chasing_success = df.groupby('toss_decision')['is_chasing_win'].mean() * 100
print(chasing_success)

decision_win_rate.to_csv("toss_decision_win_rate.csv")
chasing_success.to_csv("toss_chasing_success.csv")