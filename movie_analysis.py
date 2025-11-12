import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

movies=pd.read_csv("tmdb_5000_movies.csv")
# print("Data Loaded successfully!!")
# print("Shape of Data:",movies.shape)
# print("/nFirst Five Rows:")
# print(movies.head())

# print("/nDataSet Info")
# print(movies.info())

# print("/nMissing Values:")
# print(movies.isnull().sum)

print("/n---Data Cleaning----")
movies.drop_duplicates(inplace=True)
movies['budget']=movies["budget"].fillna(0)
movies['revenue'] = movies['revenue'].fillna(0)

movies.dropna(subset=['title','overview'],inplace=True)
movies['budget']=movies['budget'].astype(float)
movies['revenue']=movies['revenue'].astype(float)
columns_to_drop = ['homepage', 'tagline', 'status']
movies.drop(columns=columns_to_drop,axis=1,inplace=True,errors='ignore')

# print("\nAfter cleaning:")
# print(movies.info())

movies['profit']=movies['revenue']-movies['budget']
movies['ROI']=movies['profit']/movies['budget']
movies['ROI'].replace([float('inf'),-float('inf')],0,inplace=True)

print("Top most 5 profitable movies are:")
print(movies[['title','budget','revenue','profit']].sort_values(by='profit',ascending=False).head())
print("\nAverage profit:", movies['profit'].mean())
print("Average ROI:", movies['ROI'].mean())

import ast

def extract_first_genre(genre_str):
    try:
        genres = ast.literal_eval(genre_str)
        if isinstance(genres, list) and len(genres) > 0:
            return genres[0]['name']
    except:
        return None
    
movies['main_genre'] = movies['genres'].apply(extract_first_genre)

print("\nTop 10 Genres:")
print(movies['main_genre'].value_counts().head(10))

print("-------------------Data Visualization-----------------------")
sns.set(style='whitegrid')
top10=movies.sort_values(by='profit',ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(data=top10,x='profit',y='title',palette='viridis')
plt.title('Top 10 most profitable movies',fontsize=14)
plt.xlabel('Profit(in Billions)')
plt.ylabel('Movie Name')
plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
sns.countplot(y='main_genre', data=movies, order=movies['main_genre'].value_counts().index[:10], palette='cool')
plt.title('Top 10 Most Common Genres', fontsize=14)
plt.xlabel('Number of Movies')
plt.ylabel('Genre')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,6))
sns.scatterplot(data=movies,x='budget',y='revenue',alpha=0.5)
plt.title('Budget vs Revenue',fontsize=14)
plt.xlabel('Budget')
plt.ylabel('Revenue')
plt.tight_layout()
plt.show()

plt.figure(figsize=(6,4))
sns.heatmap(movies[['budget', 'revenue', 'profit', 'ROI']].corr(), annot=True, cmap='Blues')
plt.title('Correlation Between Key Financial Metrics')
plt.tight_layout()
plt.show()






