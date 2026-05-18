def recommend_by_cluster(user_id, matrix, n=5):
    user_cluster = matrix.loc[user_id, "cluster"]
    cluster_users = matrix[matrix["cluster"] == user_cluster]

    mean_ratings = cluster_users.drop("cluster", axis=1).mean()
    seen_movies = matrix.loc[user_id].drop("cluster")
    seen_movies = seen_movies[seen_movies > 0].index

    recommendations = mean_ratings.drop(seen_movies)
    return recommendations.sort_values(ascending=False).head(n)


def recommend_by_graph(user_id, G, df, n=5):
    user_node = f"user_{user_id}"

    if user_node not in G:
        return None

    neighbors = list(G.neighbors(user_node))

    movie_nodes = [n for n in neighbors if "movie_" in n]
    movie_ids = [int(m.split("_")[1]) for m in movie_nodes]

    recommended = df[df["movieId"].isin(movie_ids)]

    return recommended["title"].value_counts().head(n)