import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("dataset.csv")
price_range_counts = df['Price range'].value_counts()

print("Price Range Counts:")
print(price_range_counts)
price_range_counts.plot(kind='bar')

plt.title("Most Common Price Ranges")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")

plt.show()
avg_rating = df.groupby(
    'Price range'
)['Aggregate rating'].mean()

print("\nAverage Rating by Price Range:")
print(avg_rating)
avg_rating.plot(
    kind='bar'
)

avg_rating.plot(
    kind='bar'
)

plt.title("Average Rating by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Average Rating")

plt.show()
rating_color = df.groupby(
    'Rating color'
)['Aggregate rating'].mean().sort_values(
    ascending=False
)

print("\nAverage Rating by Rating Color:")
print(rating_color)
rating_color.plot(kind='bar')

plt.title("Average Rating by Rating Color")
plt.xlabel("Rating Color")
plt.ylabel("Average Rating")
plt.show()