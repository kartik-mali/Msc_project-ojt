from flask import Flask, render_template, request, redirect
import pickle
import sqlite3
from database import init_db

app = Flask(__name__)
init_db()

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

movies = pickle.load(open(os.path.join(BASE_DIR, "data", "movies.pkl"), "rb"))
similarity = pickle.load(open(os.path.join(BASE_DIR, "data", "similarity.pkl"), "rb"))


def recommend(movie_name):

    movie_name = movie_name.lower()

    try:
        idx = movies[movies["title"].str.lower() == movie_name].index[0]
    except:
        return []

    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    movie_indices = [i[0] for i in sim_scores[1:6]]

    results = []

    for i in movie_indices:
        poster = movies["poster_path"].iloc[i]

        if poster:
            poster = "https://image.tmdb.org/t/p/w500" + poster

        results.append({
            "title": movies["title"].iloc[i],
            "rating": movies["rating"].iloc[i],
            "poster": poster
        })

    return results


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/recommend", methods=["POST"])
def recommend_movies():
    movie = request.form["movie"]
    results = recommend(movie)

    return render_template("recommendations.html", movie_name=movie, recommendations=results)


@app.route("/add/<title>/<rating>/<path:poster>")
def add(title, rating, poster):

    conn = sqlite3.connect(os.path.join(BASE_DIR, "models.db"))
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO watchlist(title, rating, poster)
    VALUES (?, ?, ?)
    """, (title, rating, poster))

    conn.commit()
    conn.close()

    return redirect("/watchlist")


@app.route("/watchlist")
def watchlist():

    conn = sqlite3.connect(os.path.join(BASE_DIR, "models.db"))
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM watchlist")
    data = cursor.fetchall()

    conn.close()

    return render_template("watchlist.html", movies=data)


if __name__ == "__main__":
    app.run(debug=True)