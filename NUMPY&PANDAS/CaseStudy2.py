# Case Study 2:  Problem Statement Using the Tips dataset: 
# 1. Extract total_bill and tip as NumPy arrays. (2 M) 
# 2. Detect missing values in tip and total_bill. (5 M) 
# 3. Fill missing tip with the median. (5 M) 
# 4. Rank customers by tip percentage. (5 M) 
# 5. Scatter plot: total bill vs tip. (8 M) 

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import  seaborn as sns

#for loading dataset
df = sns.load_dataset('tips')

#display 10 rows:
df = df.head(10)
print(df)


#1. Extract total_bill and tip as NumPy arrays. (2 M) 
total_bill = df['total_bill'].to_numpy()
tip = df['tip'].to_numpy()

print("Total bill Array: ")
print(total_bill)

print("tip array: ")
print(tip)

#2.
print("missing values in total_bill: ")
print(df['total_bill'].isnull().sum())

print("missing values in tip: ")
print(df['tip'].isnull().sum())

#3.
median_tip = df['tip'].median()
df['tip'] = df['tip'].fillna(median_tip)

print("median tip: ",median_tip)

print("tip coloumn after filling missing values: ")
print(df['tip'])

#4.
df['tip_percentage'] = (df['tip']/df['total_bill'])*100

df['rank'] = df['tip_percentage'].rank(
    ascending = False,
    method='dense'
)

#sort
df = df.sort_values(by='rank')
print(df[['total_bill','tip','tip_percentage','rank']])

#5.
plt.figure(figsize=(8,5))
plt.scatter(df['total_bill'],df['tip'])
plt.xlabel('total bill')
plt.ylabel('tip')
plt.title('total bill vs tip (10 people)')
plt.show()