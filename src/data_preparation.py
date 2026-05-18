import pandas as pd

def load_and_prepare_data(ratings_path, movies_path):
    ratings = pd.read_csv(ratings_path)
    movies = pd.read_csv(movies_path)

    df = ratings.merge(movies, on="movieId")
    df.drop_duplicates(inplace=True)
    df.dropna(inplace=True)

    return df