from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def create_user_movie_matrix(df):
   # Crée la matrice utilisateurs × films à partir du DataFrame.
    #Les lignes représentent les utilisateurs,
   # les colonnes représentent les films,
    # et les valeurs correspondent aux notes.
  
    matrix = df.pivot_table(
        index="userId",
        columns="movieId",
        values="rating"
    ).fillna(0)
    
    return matrix


def apply_kmeans(matrix, k=5):
  
    # Applique l'algorithme K-Means sur la matrice utilisateurs × films et évalue la qualité du clustering à l'aide du score de silhouette.
    
    kmeans = KMeans(n_clusters=k, random_state=42)
    clusters = kmeans.fit_predict(matrix)
    
    # Calcul du score de silhouette
    score = silhouette_score(matrix, clusters)
    
    return clusters, score
