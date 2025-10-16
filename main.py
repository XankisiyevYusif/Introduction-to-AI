import pandas as pd
import numpy as np
from pygments.lexers import q

df = pd.read_csv("my_file.csv")

#Task 1
# print(df.head(5))
# print(df.tail(5))
# print(df.sample(3))

#Task 2
#print(df.info())

#Task 3
# desc = df.describe()
# print(desc["Price_AZN"].median())
# print(desc["Price_AZN"].mean())
# print(desc["Price_AZN"].std())

#Task 4
# print(df.dtypes)
# df["Price_AZN"] = pd.to_numeric(df["Price_AZN"], errors="coerce")
# print(df.dtypes)

#Task 5
#print(df.sort_values(by=['Price_AZN'], ascending=False).head(10))

#Task 6
#print(df["District"].value_counts())

#Task 7
#print(df["Rooms"].value_counts().sort_index())

#Task 8
#print("Mean: ", df["Price_AZN"].mean(), "Median: ", df["Price_AZN"].median())

#Task 9
#print(df["Rooms"].mode())
#print(df["Price_AZN"].var())
#print(df["Price_AZN"].std())

#Task 10
#filtered = df[(df["Rooms"] >= 3) & (df["Area_m2"] >= 100)]
#print(filtered["Price_AZN"].mean())

#Task 11
#print(df.groupby("District")["Price_AZN"].agg(["mean","median","count"]))

#Task 12
# Q1 = df["Price_AZN"].quantile(0.25)
# Q3 = df["Price_AZN"].quantile(0.75)
# IQR = Q3 - Q1
# lower = Q1 - 1.5 * IQR
# upper = Q3 + 1.5 * IQR
# value = df[(df["Price_AZN"] < lower) | (df["Price_AZN"] > upper)]
# print(value)

#Task 14
# lowest_price_houses = df["Price_AZN"].sort_values().head(10)
# highest_price_houses = df["Price_AZN"].sort_values(ascending=False).head(10)
# print(lowest_price_houses)
# print(highest_price_houses)

#Task 15
#print(df.groupby("Rooms")["Price_AZN"].median())

#Task 16
# df["ppm"] = df["Price_AZN"] / df["Area_m2"]
# print(df["ppm"].head(10))

#Task 17
# region_map = {
#     "Sabayil": "Prime",
#     "Yasamal": "Central",
#     "Nizami": "Central",
#     "Nasimi": "Central",
#     "Nerimanov": "Central",
#     "Khatai": "Outer",
#     "Binagadi": "Outer"
# }
#
# df["Region"] = df["District"].map(region_map)
# print(df.groupby("Region")["Price_AZN"].median())

#Task 18
# na_rows = df[df["Price_AZN"].isna()]
# print(na_rows[["District", "Rooms", "Area_m2"]])
# df.fillna(df["Price_AZN"].mean(), inplace=True)

#Task 19
# Q1 = df["Price_AZN"].quantile(0.25)
# Q3 = df["Price_AZN"].quantile(0.75)
# IQR = Q3 - Q1
# lower = Q1 - 1.5 * IQR
# upper = Q3 + 1.5 * IQR
# clean_df = df[(df["Price_AZN"] >= lower) & (df["Price_AZN"] <= upper)]
# print("Clean median:", clean_df["Price_AZN"].median())
# print("Median:", df["Price_AZN"].median())