import pandas as pd

df = pd.read_csv(r"C:\Users\Amman\OneDrive\Desktop\DA project 2 - IPL\ipl_featured.csv")

venue_avg_target = df.groupby('venue')['target_runs'].mean().sort_values(ascending=False)

print("Average Target Score by Venue:")
print(venue_avg_target)

venue_chasing_success = df.groupby('venue')['is_chasing_win'].mean() * 100

print("Chasing Success Rate by Venue:")
print(venue_chasing_success)

venue_defending_success = df.groupby('venue')['is_defending_win'].mean() * 100

print("Defending Success Rate by Venue:")
print(venue_defending_success)

venue_avg_target.to_csv("venue_avg_target.csv")
venue_chasing_success.to_csv("venue_chasing_success.csv")
venue_defending_success.to_csv("venue_defending_success.csv")