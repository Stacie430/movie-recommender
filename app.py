"""Streamlit app: pick movies you like, get hybrid recommendations."""
import streamlit as st

import recommender as rec

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")


@st.cache_resource(show_spinner="Building models…")
def build_model():
    movies, ratings = rec.load_data()
    content_vecs = rec.build_content_vectors(movies)
    cf_vecs = rec.build_cf_vectors(movies, ratings)
    counts = rec.rating_counts(movies, ratings)
    return movies, content_vecs, cf_vecs, counts


st.title("🎬 Movie Recommender")

try:
    movies, content_vecs, cf_vecs, counts = build_model()
except FileNotFoundError:
    st.error("Dataset not found. Run `python download_data.py` first.")
    st.stop()

picked = st.multiselect("Movies you like", movies["title"].tolist())
alpha = st.slider(
    "Collaborative  ←→  Content-based", 0.0, 1.0, 0.5, 0.05,
    help="0.0 = other users' ratings only, 1.0 = genres only",
)
n = st.slider("Number of recommendations", 5, 20, 10)

if picked:
    liked_idx = movies.index[movies["title"].isin(picked)].tolist()
    top, scores = rec.recommend(liked_idx, alpha, n, content_vecs, cf_vecs, counts)
    st.subheader("You might like")
    for i, s in zip(top, scores):
        st.write(f"**{movies.loc[i, 'title']}** · {movies.loc[i, 'genres']} · score {s:.2f}")
else:
    st.info("Pick a few movies to get recommendations.")
