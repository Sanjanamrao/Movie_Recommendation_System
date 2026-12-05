
from src.embedding_model import EmbeddingModel
from src.demo_application import DemoApplication


def main():

    embedding_model = EmbeddingModel()

    controller = DemoApplication.main(embedding_model)

    print("\n========== MOVIE RECOMMENDATION SYSTEM ==========")

    # Feature 1: Semantic Search

    query = "An astronaut trying to survive alone on Mars"

    print("\nSearch Query:", query)
    print("\nTop 3 Recommendations:")

    results = controller.search(query)

    for movie in results:

        print("\nMovie:", movie.getTitle())
        print("Description:", movie.getDescription())
        print("Similarity:", round(movie.getMatch(), 4))

    # Feature 2: Similar Movies

    selected_movie = "Unknown Movie"

    print("\n\nSimilar movies to:", selected_movie)

    similar_movies = controller.similarMovies(selected_movie)

    for movie in similar_movies:

        print("\nMovie:", movie.getTitle())
        print("Similarity:", round(movie.getMatch(), 4))


if __name__ == "__main__":
    main()
