"""
SELF-ASSESSMENT

1. A boolean filter checks every row against a condition and only keeps
the rows where the condition is True.

2. df["revenue"] returns a Series (one column).
   df[["revenue"]] returns a DataFrame.
   The distinction matters when methods require a DataFrame instead of a Series.

3. Pandas can analyze thousands of rows instantly with code, making
filtering, calculations, and automation much faster than Excel.
"""

import pandas as pd  # type: ignore[import-not-found]

# EXERCISE 1
print("\n=== EXERCISE 1 ===")

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# EXERCISE 2
print("\n=== EXERCISE 2 ===")

south = df[df["region"] == "South"]

print(len(south))
print(south.head())

# EXERCISE 3
print("\n=== EXERCISE 3 ===")

top_5 = df.sort_values(
    "revenue",
    ascending=False
).head(5)

print(top_5)

# EXERCISE 4
print("\n=== EXERCISE 4 ===")

big_south = df[
    (df["region"] == "South") &
    (df["revenue"] > 1000)
]

print(len(big_south))
print(big_south.head())

# EXERCISE 5
print("\n=== EXERCISE 5 ===")

df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())

print("Average per-unit price:")
print(df["per_unit"].mean())

# EXERCISE 6
print("\n=== EXERCISE 6 ===")

print(df["region"].unique())

print(df["region"].value_counts())

# EXERCISE 7
print("\n=== EXERCISE 7 ===")

df_subset = df[
    ["region", "product", "revenue"]
]

print(df_subset.shape)

# EXERCISE 8
print("\n=== EXERCISE 8 ===")

df.to_csv(
    "data/explored.csv",
    index=False
)

print("explored.csv saved successfully.")