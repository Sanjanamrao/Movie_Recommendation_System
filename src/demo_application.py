
import json

from src.movie_controller import MovieController
from src.movie_service import MovieService


class DemoApplication:

    @staticmethod
    def main(embedding_model):

        json_mapper = json

        movie_service = MovieService(
            embedding_model,
            json_mapper
        )

        movie_service.initializeMovies()

        return MovieController(movie_service)
