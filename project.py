import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv")

print("FIRST 5 ROWS")
print(df.head())

print("\nMISSING VALUES")
print(df.isnull().sum())

df.drop_duplicates(inplace=True)

print("\nDATASET INFO")
print(df.info())

print("\nSTATISTICS")
print(df.describe())

plt.figure(figsize=(8,5))
plt.hist(df['total_bill'], bins=20)
plt.title("Distribution of Total Bill")
plt.xlabel("Total Bill")
plt.ylabel("Frequency")
plt.show()


plt.figure(figsize=(8,5))
df.groupby('day')['tip'].mean().plot(kind='bar')
plt.title("Average Tips by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip")
plt.show()

plt.figure(figsize=(6,6))
df['smoker'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Smokers vs Non-Smokers")
plt.ylabel("")
plt.show()

print("\nPROJECT COMPLETED SUCCESSFULLY")