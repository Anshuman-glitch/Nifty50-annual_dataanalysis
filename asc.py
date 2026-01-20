import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data.csv")
print(df.columns.tolist())
df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("(", "", regex=False)
    .str.replace(")", "", regex=False))
df['date'] = pd.to_datetime(df['date'], format='%d-%b-%Y')
df.sort_values('date', inplace=True)
df['daily_return'] = df['close'].pct_change()
df['ma_20'] = df['close'].rolling(20).mean()
df['ma_50'] = df['close'].rolling(50).mean()
plt.figure(figsize=(12,6))
plt.plot(df['date'], df['close'],
         label='NIFTY 50 Close',
         linewidth=2,
         color='black')
plt.plot(df['date'], df['ma_20'],
         label='20-Day Moving Average',
         linestyle='--',
         linewidth=1.8)
plt.plot(df['date'], df['ma_50'],
         label='50-Day Moving Average',
         linestyle='--',
         linewidth=1.8)
plt.title("NIFTY 50 — Price Trend with Moving Averages",fontsize=15, pad=12)
plt.xlabel("Date")
plt.ylabel("Index Value")
plt.legend()
plt.grid(alpha=0.25)
plt.tight_layout()
plt.show()