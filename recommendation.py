
import sqlite3
import pandas as pd
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "smartcart.db")


def get_recommendations(user_id):

    conn = sqlite3.connect(DB_PATH)

    products = pd.read_sql_query(
        "SELECT * FROM products", conn
    )

    purchases = pd.read_sql_query(
        "SELECT product_id FROM purchases WHERE user_id = ?",
        conn,
        params=(user_id,)
    )

    conn.close()

    if products.empty or purchases.empty:
        return []

    # Prepare product features
    products["features"] = (
        products["name"] + " " +
        products["category"] + " " +
        products["description"]
    )

    # TF-IDF
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(products["features"])

    # Cosine similarity
    similarity_matrix = cosine_similarity(tfidf_matrix)

    purchased_ids = purchases["product_id"].tolist()

    purchased_indices = products[
        products["product_id"].isin(purchased_ids)
    ].index.tolist()

    # Calculate average similarity
    scores = similarity_matrix[purchased_indices].mean(axis=0)

    products["similarity"] = scores

    # Filter recommendations
    recommendations = products[
        (~products["product_id"].isin(purchased_ids)) &
        (products["similarity"] > 0)
    ]

    recommendations = recommendations.sort_values(
        by="similarity", ascending=False
    ).head(5)

    return recommendations.to_dict("records")
if __name__ == "__main__":

    recommendations = get_recommendations(1)

    print("\nAI PRODUCT RECOMMENDATIONS")
    print("=" * 40)

    if recommendations:
        for product in recommendations:
            print("Product:", product["name"])
            print("Category:", product["category"])
            print("Price: Rs.", product["price"])
            print("Similarity:", round(product["similarity"], 3))
            print("-" * 30)
    else:
        print("No recommendations generated.")