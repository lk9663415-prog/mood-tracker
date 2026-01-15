import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/mood_data.csv")

print(df.head())

average_mood = df["mood"].mean()
print("Average Mood:", average_mood)

plt.plot(df["date"], df["mood"], marker="o")
plt.title("Daily Mood Tracker")
plt.xlabel("Date")
plt.ylabel("Mood Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
