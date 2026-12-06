# 🎬 Movie Recommender

A hybrid movie recommendation system in Python that combines **content-based** filtering (movie genres) with **collaborative filtering** (patterns in user ratings), served through a small [Streamlit](https://streamlit.io) app and backed by an offline evaluation script.

Built on the [MovieLens](https://grouplens.org/datasets/movielens/latest/) *latest-small* dataset (~100k ratings, ~9.7k movies, ~600 users).

## How it works

| Component | Approach |
|---|---|
| **Content-based** | TF-IDF vectors on movie genres; cosine similarity between movies |
| **Collaborative** | Truncated SVD on the mean-centered item × user rating matrix gives each movie a 50-dimensional embedding; movies liked by similar users end up close together |
| **Hybrid** | For the movies you pick, every candidate gets the mean similarity to your picks under both methods. A slider `alpha` blends them: `alpha · content + (1 − alpha) · collaborative` |
| **Filtering** | Movies you picked and movies with fewer than 20 ratings are excluded |

## Quick start

```bash
git clone https://github.com/<your-username>/movie-recommender.git
cd movie-recommender

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python download_data.py          # fetches MovieLens into ./data
streamlit run app.py
```

## Evaluation

```bash
python evaluate.py                       # defaults: K=10, 300 users
python evaluate.py --k 20 --users 500    # custom
```

The script splits the ratings 80/20 and builds both models on the **training** part only, so there is no data leakage. For each sampled user, their liked training movies (rating ≥ 4) are the input, and it measures how many of their held-out liked movies appear in the top-K list. It reports **precision@K**, **recall@K** and **hit rate@K** for several `alpha` values and a **popularity baseline** for comparison.

### Results

> Run `python evaluate.py` and paste your table here.

## Project structure

```
movie-recommender/
├── app.py             # Streamlit UI
├── recommender.py     # Content-based, collaborative and hybrid logic
├── evaluate.py        # Offline evaluation (precision/recall/hit rate @K)
├── download_data.py   # Downloads the MovieLens dataset
├── requirements.txt
├── LICENSE
└── README.md
```

## Ideas for improvement

- Add tags (`tags.csv`) or TMDB plot overviews to the content features; genres alone are coarse
- Try implicit-feedback models (ALS) or the [`surprise`](https://surpriselib.com) library
- Add ranking-aware metrics such as NDCG@K
- Use time-based train/test splits instead of random ones

## Data & credits

Dataset: F. Maxwell Harper and Joseph A. Konstan. 2015. *The MovieLens Datasets: History and Context.* ACM Transactions on Interactive Intelligent Systems 5, 4, Article 19. The dataset is not included in this repository; see the [MovieLens terms of use](https://grouplens.org/datasets/movielens/) before redistributing it.

## License

MIT, see [LICENSE](LICENSE).
