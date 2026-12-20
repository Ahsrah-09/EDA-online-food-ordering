"""Clean online.CSV and save online_clean.csv.

Differences from the notebook:
  * stray columns ('Unnamed: 0', 'Unnamed: 13' = copy of order_status, empty '9', junk '#@%') are dropped
  * text values are stripped ('Negative ' -> 'Negative')
  * missing Family size and Age are filled with the median (both are whole-number counts)
  * valid ages (31 to 33) are kept; the notebook's IQR capping turned them into 30.5
"""
import pandas as pd

df = pd.read_csv("online.CSV")
df = df.drop(columns=["Unnamed: 0", "Unnamed: 13", "9", "#@%"])
for col in df.columns:
    if pd.api.types.is_string_dtype(df[col]):
        df[col] = df[col].str.strip()

for col in ["Family size", "Age"]:
    df[col] = df[col].fillna(df[col].median())

df.to_csv("online_clean.csv", index=False)
print(df.shape)
print(df.isnull().sum().sum(), "missing values left")
print(df["order_status"].value_counts(normalize=True).round(3).to_dict())
