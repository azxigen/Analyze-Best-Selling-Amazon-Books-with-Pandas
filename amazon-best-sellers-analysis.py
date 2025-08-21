import pandas as pd

df = pd.read_csv('bestsellers.csv') # Reading the csv file by using .read_csv()

df.drop_duplicates(inplace=True) # Clearing any Duplicates within the data and using (inplace=True) we can overwrite the existing file into this.
df.rename(columns={"Name": "Title", "Year": "Publication Year", "User Rating": "Rating"}, inplace=True) # Renaming the columns and by using (inplace=True) we can overwrite the existing file into this.

df["Price"] = df["Price"].astype(float) # Converting the price column into float by using .astype() function.

author_counts = df['Author'].value_counts() # To count the number of books published by the same author using .value_counts() function.

avg_rating_by_genre = df.groupby("Genre")["Rating"].mean() # To group the genre and avg rating according to it we use the .groupby() function.

# Export top selling authors to a CSV file
author_counts.head(10).to_csv("top_authors.csv")

# Export average rating by genre to a CSV file
avg_rating_by_genre.to_csv("avg_rating_by_genre.csv")
