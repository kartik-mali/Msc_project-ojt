import requests

API_KEY = "5552246a1142026c763b3f08f23dea10"

BASE_URL = "https://api.themoviedb.org/3"
IMG_URL = "https://image.tmdb.org/t/p/w500"

def search_movies(query):
    url = f"{BASE_URL}/search/movie?api_key={API_KEY}&query={query}"
    res = requests.get(url)
    return res.json()["results"]

def get_poster(path):
    return IMG_URL + path if path else None