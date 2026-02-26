import pandas as pd
import numpy as np

df = pd.read_excel(r"C:\Users\Amman\OneDrive\Desktop\DA project 2 - IPL\ipl.csv.xlsx")

df.head()

df.shape

df.columns

df.info()

df.isnull().sum()

df['season'].nunique()

pd.unique(df[['team1','team2']].values.ravel()).size

df['match_number'].nunique()

df['toss_decision'].value_counts()

df['result'].value_counts()