import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("data/movies.csv")

df["genres"] = df["genres"].fillna("")
df["overview"] = df["overview"].fillna("")

df["combined"] = df["genres"] + " " + df["overview"]

vectorizer = CountVectorizer(stop_words="english")
vectors = vectorizer.fit_transform(df["combined"])

similarity = cosine_similarity(vectors)

pickle.dump(df, open("data/movies.pkl", "wb"))
pickle.dump(similarity, open("data/similarity.pkl", "wb"))

print("Model Created Successfully")