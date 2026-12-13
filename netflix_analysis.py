
# ==========================================
# NETFLIX DATA ANALYSIS PROJECT
# ==========================================

# STEP 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# STEP 2: Load Dataset

df = pd.read_csv("netflix_titles.csv", compression="zip")

print("=" * 50)
print("NETFLIX DATA ANALYSIS PROJECT")
print("=" * 50)


# STEP 3: Data Cleaning

df.drop_duplicates(inplace=True)

for column in df.select_dtypes(include="object").columns:
    df[column] = df[column].str.strip()

columns_to_fill = [
    "director", "cast", "country", "rating",
    "date_added", "duration", "listed_in", "description"
]

for column in columns_to_fill:
    df[column] = df[column].fillna("Unknown")

print("\nData Cleaning Completed!")


# STEP 4: Movie vs TV Shows Analysis

print("\n1. Movies vs TV Shows:")

type_counts = df["type"].value_counts()

print(type_counts)

print("\nPercentage:")
print((type_counts / len(df) * 100).round(2))


# STEP 5: Top 10 Countries

print("\n2. Top 10 Countries:")

country_counts = (
    df[df["country"] != "Unknown"]["country"]
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
)

print(country_counts)


# STEP 6: Content Released Each Year

print("\n3. Content Released Each Year:")

year_counts = df["release_year"].value_counts().sort_index()

print(year_counts.tail(15))


# STEP 7: Top 10 Genres

print("\n4. Top 10 Genres:")

genre_counts = (
    df[df["listed_in"] != "Unknown"]["listed_in"]
    .str.split(",")
    .explode()
    .str.strip()
    .value_counts()
    .head(10)
)

print(genre_counts)


# STEP 8: Movie and TV Show Percentage

print("\n5. Content Percentage:")

for content_type, count in type_counts.items():
    percentage = (count / len(df)) * 100
    print(f"{content_type}: {percentage:.2f}%")


# STEP 9: Visualization - Movies vs TV Shows

plt.figure(figsize=(7, 5))

type_counts.plot(
    kind="bar",
    color=["red", "black"]
)

plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# STEP 10: Visualization - Top 10 Countries

plt.figure(figsize=(10, 5))

country_counts.sort_values().plot(kind="barh")

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()
plt.show()


# STEP 11: Visualization - Top 10 Genres

plt.figure(figsize=(10, 5))

genre_counts.sort_values().plot(kind="barh")

plt.title("Top 10 Netflix Genres")
plt.xlabel("Number of Titles")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()


# STEP 12: Final Message

print("\n" + "=" * 50)
print("EXPLORATORY DATA ANALYSIS COMPLETED!")
print("=" * 50)
