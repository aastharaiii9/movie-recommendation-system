import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv('movies.csv')

# Fill missing values
movies['overview'] = movies['overview'].fillna('')

# Convert text to vectors
cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(movies['overview']).toarray()

# Compute similarity
similarity = cosine_similarity(vectors)

# Recommendation function
import requests

API_KEY = "034b44a33726a3a0f0a1b299698c68fa"

def fetch_poster(movie_name):
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
    data = requests.get(url).json()

    if data['results']:
        poster_path = data['results'][0]['poster_path']
        return "https://image.tmdb.org/t/p/w500" + str(poster_path)
    else:
        return ""

def recommend(movie_name):
    movie_name = movie_name.lower()

    if movie_name not in movies['title'].str.lower().values:
        return []

    idx = movies[movies['title'].str.lower() == movie_name].index[0]

    distances = list(enumerate(similarity[idx]))
    movies_list = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]

    recommended = []
    posters = []

    for i in movies_list:
        title = movies.iloc[i[0]].title
        recommended.append(title)
        posters.append(fetch_poster(title))

    return recommended, posters