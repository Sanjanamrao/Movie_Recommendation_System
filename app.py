
import streamlit as st

from src.embedding_model import EmbeddingModel
from src.demo_application import DemoApplication


# Page configuration
st.set_page_config(
    page_title="MovieMind | AI Recommendations",
    page_icon="🎬",
    layout="wide"
)


# Initialize the recommendation engine only once
@st.cache_resource
def load_application():

    embedding_model = EmbeddingModel()

    controller = DemoApplication.main(embedding_model)

    return controller


# Load application
with st.spinner("Loading AI movie recommendation engine..."):
    controller = load_application()


# Header
st.title("🎬 MovieMind")
st.subheader("Discover movies through AI-powered recommendations")

st.write(
    "Describe the kind of movie you want to watch, "
    "or select a movie to discover similar films."
)

st.divider()


# Two recommendation features
search_tab, similar_tab = st.tabs(
    ["🔍 Semantic Movie Search", "🎥 Similar Movies"]
)


# Display recommendation results
def display_movies(movies):

    if not movies:
        st.info("No recommendations found.")
        return

    for index, movie in enumerate(movies, start=1):

        with st.container(border=True):

            st.markdown(
                f"### {index}. {movie.getTitle()}"
            )

            st.write(movie.getDescription())

            st.metric(
                "Cosine Similarity",
                f"{movie.getMatch():.4f}"
            )


# Feature 1: Semantic Search
with search_tab:

    st.markdown("### What kind of movie do you want to watch?")

    with st.form("semantic_search_form"):

        query = st.text_input(
            "Describe your movie",
            placeholder=(
                "Example: An astronaut trying to survive "
                "alone on another planet"
            )
        )

        search_button = st.form_submit_button(
            "Find Movies 🔍",
            use_container_width=True
        )

    if search_button:

        if not query.strip():

            st.warning("Please enter a movie description.")

        else:

            with st.spinner("Finding movies that match your description..."):

                results = controller.search(query)

            st.success("Here are your top 3 recommendations!")

            display_movies(results)


# Feature 2: Similar Movies
with similar_tab:

    st.markdown("### Find movies similar to your favourite movie")

    movie_titles = controller.getMovieTitles()

    selected_movie = st.selectbox(
        "Choose a movie",
        movie_titles
    )

    if st.button(
        "Find Similar Movies 🎥",
        use_container_width=True
    ):

        with st.spinner("Finding similar movies..."):

            results = controller.similarMovies(selected_movie)

        st.success(
            f"Movies similar to {selected_movie}:"
        )

        display_movies(results)


# Footer
st.divider()

st.caption(
    "MovieMind | Built using Python, Sentence Transformers "
    "and Cosine Similarity"
)
