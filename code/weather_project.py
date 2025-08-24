import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv(r"..\dataset\weatherHistory.csv")

print("Dataset Columns:")
print(df.columns)

# Take only needed columns
df = df[["Formatted Date", "Temperature (C)", "Precip Type", "Humidity", "Wind Speed (km/h)"]]

# Convert Date column to datetime
df["Formatted Date"] = pd.to_datetime(df["Formatted Date"], utc=True)

# Clean missing values
df = df.dropna()

print("\nCleaned Data Sample:")
print(df.head())

# ---- NumPy Calculations ----
avg_temp = np.mean(df["Temperature (C)"])
max_temp = np.max(df["Temperature (C)"])
avg_humidity = np.mean(df["Humidity"])

print(f"\nAverage Temperature: {avg_temp:.2f} °C")
print(f"Maximum Temperature: {max_temp:.2f} °C")
print(f"Average Humidity: {avg_humidity:.2f}")

# ---- Visualization ----
plt.figure(figsize=(12,5))

# Line chart for temperature trend
plt.subplot(1,2,1)
plt.plot(df["Formatted Date"][:500], df["Temperature (C)"][:500], color='red')
plt.title("Temperature Trend (First 500 records)")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")

# Bar chart for humidity (sample first 50 records)
plt.subplot(1,2,2)
plt.bar(range(50), df["Humidity"][:50], color='blue')
plt.title("Humidity Levels (First 50 records)")
plt.xlabel("Sample Index")
plt.ylabel("Humidity")

plt.tight_layout()
plt.show()
