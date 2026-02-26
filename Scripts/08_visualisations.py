import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Amman\OneDrive\Desktop\DA project 2 - IPL\ipl_featured.csv")

sns.set(style="whitegrid")

plt.figure(figsize=(6,4))
sns.countplot(x='toss_decision', data=df)
plt.title("Toss Decision Distribution")
plt.xlabel("Toss Decision")
plt.ylabel("Match Count")
plt.savefig("toss_decision_distribution.png")
plt.show()

plt.figure(figsize=(6,4))
sns.barplot(x='toss_decision', y='toss_match_win', data=df)
plt.title("Win Rate by Toss Decision")
plt.xlabel("Toss Decision")
plt.ylabel("Win Rate")
plt.savefig("toss_decision_win_rate.png")
plt.show()

plt.figure(figsize=(8,5))
sns.barplot(x='target_category', y='is_chasing_win', data=df)
plt.title("Chasing Win % by Target Category")
plt.xlabel("Target Category")
plt.ylabel("Chasing Win Rate")
plt.savefig("chasing_win_by_target.png")
plt.show()

plt.figure(figsize=(6,4))
sns.barplot(x='high_pressure_match', y='is_chasing_win', data=df)
plt.title("Chasing Success: High Pressure vs Normal")
plt.xlabel("High Pressure Match (0=No, 1=Yes)")
plt.ylabel("Chasing Win Rate")
plt.savefig("pressure_match_success.png")
plt.show()

top_venues = df.groupby('venue')['target_runs'].mean().sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_venues.values, y=top_venues.index)
plt.title("Top 10 High Scoring Venues")
plt.xlabel("Average Target Runs")
plt.ylabel("Venue")
plt.savefig("top10_venues.png")
plt.show()

plt.figure(figsize=(6,4))
sns.countplot(x='result', data=df)
plt.title("Match Result Type Distribution")
plt.xlabel("Result Type")
plt.ylabel("Match Count")
plt.savefig("match_result_distribution.png")
plt.show()