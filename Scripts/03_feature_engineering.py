import pandas as pd
import numpy as np

df = pd.read_csv("ipl_cleaned.csv")

df['toss_match_win'] = np.where(df['toss_winner'] == df['winner'], 1, 0)

df['is_defending_win'] = np.where(df['result'] == 'runs', 1, 0)

df['is_chasing_win'] = np.where(df['result'] == 'wickets', 1, 0)

df['high_pressure_match'] = np.where(df['target_runs'] > 180, 1, 0)

df['target_runs'] = df['target_runs'].fillna(0)

conditions = [
    (df['target_runs'] < 150),
    (df['target_runs'] >= 150) & (df['target_runs'] < 180),
    (df['target_runs'] >= 180) & (df['target_runs'] < 200),
    (df['target_runs'] >= 200)
]

choices = ['Low', 'Medium', 'High', 'Very High']

df['target_category'] = np.select(conditions, choices, default='Low')

df.to_csv("ipl_featured.csv", index=False)

print(df[['toss_match_win',
          'is_defending_win',
          'is_chasing_win',
          'high_pressure_match',
          'target_category']].head())