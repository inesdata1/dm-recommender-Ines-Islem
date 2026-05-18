def recommend_by_graph(user_id, G, df, movies, n=5):
    user_node = f"user_{user_id}"
    
    neighbors = list(G.neighbors(user_node))
    movie_nodes = [n for n in neighbors if "movie" in n]
    movie_ids = [int(m.split("_")[1]) for m in movie_nodes]

    recommended = df[df['movieId'].isin(movie_ids)]
    top_movies = recommended['movieId'].value_counts().head(n).index

    return movies[movies['movieId'].isin(top_movies)]