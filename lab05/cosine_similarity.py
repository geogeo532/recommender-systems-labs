"""
Lab 05 - Cosine Similarity between movie descriptions
Dataset: TMDB 5000 Movie Dataset (Kaggle)
  https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
  File needed: tmdb_5000_movies.csv
"""

import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

import nltk
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

# ── 1. Load dataset ───────────────────────────────────────────────────────────

df = pd.read_csv("tmdb_5000_movies.csv")
print(f"Total movies loaded: {len(df)}")

# Keep only rows with a non-empty overview
df = df[df["overview"].notna() & (df["overview"].str.strip() != "")].reset_index(drop=True)
print(f"Movies with description: {len(df)}\n")

titles = df["title"].tolist()
overviews = df["overview"].tolist()

# ── 2. Text preprocessing ─────────────────────────────────────────────────────

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))


def preprocess(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    tokens = text.split()
    tokens = [lemmatizer.lemmatize(t) for t in tokens if t not in stop_words and len(t) > 2]
    return " ".join(tokens)


cleaned = [preprocess(o) for o in overviews]

print("Example preprocessing:")
print(f"  Title   : {titles[0]}")
print(f"  Original: {overviews[0][:150]}")
print(f"  Cleaned : {cleaned[0][:150]}\n")

# ── 3. TF-IDF Vectorization ───────────────────────────────────────────────────

vectorizer = TfidfVectorizer(max_features=10_000)
tfidf_matrix = vectorizer.fit_transform(cleaned)

print(f"TF-IDF matrix shape : {tfidf_matrix.shape}")
print(f"Vocabulary size     : {len(vectorizer.vocabulary_)}\n")

# ── 4. Cosine similarity matrix ───────────────────────────────────────────────

cos_sim = cosine_similarity(tfidf_matrix)
print(f"Similarity matrix shape: {cos_sim.shape}\n")

# ── 5. Top similar pairs ──────────────────────────────────────────────────────

n = len(titles)
pairs = []
for i in range(n):
    for j in range(i + 1, n):
        score = cos_sim[i][j]
        if score > 0:
            pairs.append((score, i, j))

pairs.sort(reverse=True)

print("=" * 70)
print("TOP 10 MOST SIMILAR MOVIE PAIRS")
print("=" * 70)
for rank, (score, i, j) in enumerate(pairs[:10], 1):
    print(f"\n#{rank}  Similarity: {score:.4f}")
    print(f"  Movie A: {titles[i]}")
    print(f"  Movie B: {titles[j]}")

# ── 6. Query function ─────────────────────────────────────────────────────────

def find_similar(movie_title: str, top_n: int = 5):
    matches = [i for i, t in enumerate(titles) if movie_title.lower() in t.lower()]
    if not matches:
        print(f"\nMovie '{movie_title}' not found.")
        return
    idx = matches[0]
    scores = sorted(enumerate(cos_sim[idx]), key=lambda x: x[1], reverse=True)
    print(f"\nMovies similar to: '{titles[idx]}'")
    print("-" * 60)
    for i, score in scores[1 : top_n + 1]:
        print(f"  [{score:.4f}] {titles[i]}")


print("\n" + "=" * 70)
print("SIMILARITY QUERY EXAMPLES")
print("=" * 70)
find_similar("The Dark Knight")
find_similar("Toy Story")
find_similar("The Avengers")

# ── 7. Save outputs ───────────────────────────────────────────────────────────

top_pairs_data = [
    {
        "rank": rank,
        "similarity": round(score, 4),
        "movie_a": titles[i],
        "movie_b": titles[j],
    }
    for rank, (score, i, j) in enumerate(pairs[:20], 1)
]
pd.DataFrame(top_pairs_data).to_csv("top_similar_pairs.csv", index=False)
print("\nTop 20 similar pairs saved to top_similar_pairs.csv")

# Save a smaller similarity matrix (top 500 movies by popularity) to avoid huge files
top500_idx = df.sort_values("popularity", ascending=False).head(500).index.tolist()
df_sim = pd.DataFrame(
    cos_sim[np.ix_(top500_idx, top500_idx)],
    index=[titles[i] for i in top500_idx],
    columns=[titles[i] for i in top500_idx],
)
df_sim.to_csv("similarity_matrix_top500.csv")
print("Similarity matrix (top 500 movies) saved to similarity_matrix_top500.csv")
