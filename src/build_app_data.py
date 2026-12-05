import os
import pandas as pd

vibes = pd.read_csv("data/processed/movie_vibes.csv", index_col=0)
titles = pd.read_csv("data/processed/titles.csv", index_col=0)
det = pd.read_json("data/raw/IMDB_movie_details.json", lines=True).set_index("movie_id")

out = titles.join(det[["genre", "rating"]], how="inner").loc[vibes.index]
out["genre"] = out["genre"].apply(lambda g: ", ".join(g))
out = out.join(vibes)
out.index.name = "movie_id"
out = out.reset_index().rename(columns={"primaryTitle": "title", "startYear": "year"})

os.makedirs("app_data", exist_ok=True)
out.to_csv("app_data/movies.csv", index=False)
print(out.shape)
