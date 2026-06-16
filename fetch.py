import requests
import pandas as pd
import time
import os

API_KEY = "5552246a1142026c763b3f08f23dea10"

movies = []

os.makedirs("data", exist_ok=True)

for movie_id in range(1, 1001):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            movies.append({
                "id": data.get("id"),
                "title": data.get("title"),
                "overview": data.get("overview"),
                "genres": " ".join([g["name"] for g in data.get("genres", [])]),
                "rating": data.get("vote_average"),
                "popularity": data.get("popularity"),
                "poster_path": data.get("poster_path"),
                "release_date": data.get("release_date")
            })

            print("Saved:", data.get("title"))

        else:
            print("Skipped:", movie_id)

        time.sleep(0.2)

    except Exception as e:
        print("Error:", movie_id, e)

df = pd.DataFrame(movies)

df.to_csv("data/movies.csv", index=False)

print(" Dataset Created Successfully!")