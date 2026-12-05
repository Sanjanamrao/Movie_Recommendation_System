# 🎬 MovieMind – AI-Powered Movie Recommendation System

MovieMind is a content-based movie recommendation system built using Python and Sentence Transformers. It uses semantic embeddings and cosine similarity to understand movie descriptions and recommend movies based on their meaning rather than just matching keywords.

Users can describe the type of movie they want to watch or select an existing movie to discover similar movies through a simple Streamlit web interface.

##  Features

### 1. Semantic Movie Search
- Accepts natural-language movie descriptions from users.
- Converts the search query into a numerical embedding using Sentence Transformers.
- Compares the query embedding with movie embeddings using cosine similarity.
- Returns the top 3 most relevant movies.

### 2. Similar Movie Recommendations
- Allows users to select a movie from the available movie collection.
- Uses the selected movie's embedding to find similar movies.
- Excludes the selected movie from the recommendations.
- Displays the top 3 similar movies based on cosine similarity.

### 3. Interactive Web Interface
- Built using Streamlit.
- Provides separate tabs for semantic search and similar movie recommendations.
- Displays movie descriptions and similarity scores.

## Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Embedding Model:** Sentence Transformers – `all-MiniLM-L6-v2`
- **Numerical Processing:** NumPy
- **Similarity Algorithm:** Cosine Similarity
- **Data Storage:** JSON

## How It Works

1. Movie information is loaded from `data/movies.json`.
2. The Sentence Transformer model converts each movie description into a numerical vector called an embedding.
3. When a user enters a search query, the system generates an embedding for that query.
4. Cosine similarity calculates how closely the query embedding matches each movie embedding.
5. Movies are sorted in descending order of similarity.
6. The system returns the top 3 recommendations.

For similar movie recommendations, the system compares the selected movie's embedding with the embeddings of all other movies.

## 📂 Project Structure

```text
Movie_Recommendation_System/
│
├── data/
│   └── movies.json
│
├── src/
│   ├── __init__.py
│   ├── embedding_model.py
│   ├── movie_service.py
│   ├── movie_controller.py
│   ├── demo_application.py
│   │
│   └── model/
│       ├── __init__.py
│       ├── movie.py
│       ├── movie_data.py
│       └── movie_match.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

##  Installation and Setup

### Prerequisites
- Python 3.10 or later recommended.
- pip package manager.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/Sanjanamrao/Movie_Recommendation_System.git
```

### 2. Navigate to the project directory

```bash
cd Movie_Recommendation_System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

`http://localhost:8501`

## 🖥️ Running the Command-Line Version

The project also includes a command-line version for testing the recommendation engine.

Run:

```bash
python main.py
```

## 📊 Dataset

The project currently uses a JSON dataset containing movie titles and descriptions.

The recommendation system uses the descriptions to generate embeddings and calculate semantic similarity.

## 🚀 Future Enhancements

- Expand the movie dataset.
- Integrate movie posters and additional movie details.
- Add genre-based filtering.
- Improve the user interface.
- Store and reuse precomputed movie embeddings.
- Add automated unit tests.
- Integrate a movie database API.

## 👩‍💻 Author

**Sanjana** 
