# Case Study 1: Problem Statement Using the car_crashes dataset: 
# 1.	Create a NumPy array of total crashes from the dataset. (2 M) 
# 2.	Create a Series for alcohol-related crashes (alcohol). (5 M) 
# 3.	Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 
# 4.	Select all rows where speeding rate is greater than median. (5 M) 5. Plot a scatter plot of alcohol vs speeding. (8 M) 

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("car_crashes")

#1.
total_crashes = df["total"].to_numpy()
print(total_crashes)

#2.
alcohol_series = pd.Series(df["alcohol"],name="alcohol")
print(alcohol_series.head())

#3.
print(df.isnull().sum())
df["not_distracted"] = df["not_distracted"].fillna(df["not_distracted"].mean())
print(df["not_distracted"].isnull().sum())

#4.
median_speeding = df["speeding"].median()
high_speeding = df[df["speeding"]>median_speeding]
print(high_speeding)

#5.
plt.scatter(df["alcohol"], df["speeding"], color="blue")
plt.xlabel("Alcohol")
plt.ylabel("Speeding")
plt.title("Alcohol vs Speeding")
plt.show()


