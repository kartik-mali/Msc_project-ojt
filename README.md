# 🎬 Movie Watchlist Manager & Recommender

A premium, modern web application for discovering movie recommendations and managing your personalized watchlist. The recommendation engine utilizes advanced machine learning (TF-IDF Vectorization and Cosine Similarity) to suggest similar movies based on genres and plot summaries.

---

## 🧬 Full-Stack Architecture & Data Flow

Here is how each technology in this Python Full-Stack application is used and how they interact:

```mermaid
graph TD
    User([User's Browser]) <-->|1. HTTP Requests / HTML & CSS| Flask[Flask Backend: app.py]
    
    subgraph Python Backend
        Flask <-->|2. Database Queries| SQLite[(SQLite Database: models.db)]
        Flask <-->|3. Loads ML Model| Pickle[Pickle Serializer: movies.pkl & similarity.pkl]
    end
    
    subgraph Data Pipeline
        Preprocess[Preprocessing: preprocess.py] -->|4. Generates PKL files| Pickle
        CSV[(Dataset: movies.csv)] -->|5. Read data| Preprocess
        Sklearn[Scikit-learn / Pandas] -->|6. Computes Similarity| Preprocess
    end
```

### 1. The Frontend (Client-Side)
This is what the user sees and interacts with in the browser:
* **HTML5 (`templates/`)**: Defines the structure of the webpages. 
  * `home.html` is the main search/landing page.
  * `recommendations.html` displays the similarity results.
  * `watchlist.html` lists the saved movies.
* **CSS3 (`static/style.css`)**: Handles the styling. It uses a modern glassmorphism design (blurs, borders, and shadows), grid layouts, responsive scaling, hover zoom animations, and custom dark-theme colors.
* **Jinja2 (Flask Template Engine)**: Used inside the HTML files to allow the Flask backend to dynamically inject variables, loop through movie objects, and render ratings or posters directly into the page templates.

### 2. The Backend (Server-Side)
This is the controller logic that connects the user interface with the database and models:
* **Python**: The programming language powering the application's core logic.
* **Flask (`app.py`)**: The micro web framework that handles URL routing. It maps browser requests (like searching a movie or clicking "Add to Watchlist") to specific Python functions.
* **Pickle**: Serializes and loads precomputed machine learning data models, ensuring fast lookups without recomputing similarity scores on every single request.

### 3. The Machine Learning Recommender Engine
This powers the mathematical movie similarity logic:
* **Pandas (`preprocess.py`)**: Used to read, clean, and filter the dataset (`movies.csv`).
* **Scikit-learn**:
  * **CountVectorizer**: Converts textual description features (combining genres and plot overviews) into numerical vectors.
  * **Cosine Similarity**: Calculates the angle between movie vectors to determine how similar they are on a scale of `0` to `1`.

### 4. The Database (Storage)
This stores persistent data so that your watchlist is not lost when the application restarts:
* **SQLite3 (`database.py` & `models.db`)**: A lightweight, serverless database engine that stores data locally in a single file (`models.db`).
* **SQL (Structured Query Language)**: Used to write and retrieve rows from the database (e.g. inserting new movies, fetching saved titles).

---

## ✨ Features

- **Modern Glassmorphism Design**: Beautiful, responsive, dark-mode user interface designed with micro-animations and custom gradients.
- **Movie Recommender System**: Enter any movie title (e.g., *Avatar*) to instantly receive 5 similar movie suggestions.
- **Personal Watchlist**: Save your favorite recommended movies to a persistent SQLite-backed watchlist with rating and poster previews.
- **Dynamic Local Paths**: Configured with dynamic local pathing, meaning it runs seamlessly out-of-the-box on any machine.

---

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Database**: SQLite3
- **Machine Learning**: Pandas, Scikit-learn (CountVectorizer & Cosine Similarity)
- **Frontend**: HTML5, CSS3 (Vanilla Custom Stylesheet)

---

## 🚀 Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Create a Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
# Activate on Windows:
.\Scripts\activate
# Activate on macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
Make sure you have the required libraries installed:
```bash
pip install flask pandas scikit-learn requests
```

### 4. Build the Recommendation Model
Compile the dataset and compute the similarity matrix:
```bash
python preprocess.py
```
*This will process `data/movies.csv` and generate the serialized models (`movies.pkl` and `similarity.pkl`) inside the `data/` folder.*

### 5. Run the Application
Start the Flask development server:
```bash
python app.py
```
Open your browser and navigate to **[http://127.0.0.1:5000](http://127.0.0.1:5000)**.

---

## 📁 Project Structure

```text
movie_watchlist_manager/
│
├── data/                    # Dataset & recommendation models
│   ├── movies.csv           # Raw movies dataset
│   ├── movies.pkl           # Processed movies DataFrame
│   └── similarity.pkl       # Computed cosine similarity matrix
│
├── static/                  # Static assets
│   └── style.css            # Custom CSS styling (Premium Dark Mode)
│
├── templates/               # Flask HTML templates
│   ├── home.html            # Main search/landing page
│   ├── recommendations.html # Recommender results page
│   └── watchlist.html       # Watchlist preview page
│
├── app.py                   # Main Flask application entry point
├── database.py              # SQLite database schema initialization
├── preprocess.py            # Model builder script
└── models.db                # SQLite Watchlist Database (Auto-generated)
```
