import pandas as pd
import numpy as np

df = pd.read_excel(r"C:\Users\Amman\OneDrive\Desktop\DA project 2 - IPL\ipl.csv.xlsx")

df = df[df['winner'].notna()]
df = df[~df['result'].isin(['no result','tie'])]
df['target_runs'] = pd.to_numeric(df['target_runs'], errors='coerce')
df['season'] = df['season'].astype(int)
df = df.drop(['team1_players','team2_players'], axis=1)
df.reset_index(drop=True, inplace=True)
df.to_csv("ipl_cleaned.csv", index=False)
print(df.info())