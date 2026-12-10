# 🎬 Rakuten Viki Movies & Dramas — EDA & ML Recommender System

An end-to-end data cleaning, exploratory data analysis (EDA), and machine learning project on the **Rakuten Viki Movies & Dramas** catalog (`titles`). Building on my initial SQL analysis, this repository cleans messy metadata, uncovers platform-wide content trends, and powers a deployed content-based recommendation web app.

🔗 **[Try the Live Recommender App Here](https://snehamayeecoding-rokutenviki-movies-dramas-analysis0-app-e1iaxn.streamlit.app/)**  
🔗 **Related Analysis:** Check out Part 1 of this project using **T-SQL (SQL Server)** [here](https://github.com/snehamayeecoding/RokutenViki_Movies_Dramas_Analysis).

---

## 📊 Key Analytical Insights (from EDA)
* **Content Type & Genre Volume:** Dramas (`SHOW`) dominate Movies on the platform, with **Drama**, **Romance**, and **Comedy** making up the largest share of titles.
* **Production Country Dominance:** **South Korea (`KR`)**, **China (`CN`)**, and **Japan (`JP`)** are the primary content producers.
* **Genre Dominance by IMDb Score & Votes:** While Drama, Romance, and Comedy lead in total volume, **History** and **Sci-Fi** lead in average quality ratings—followed by **Reality**, **Music**, and **Romance** (which stays in the top 5 with an average IMDb score of **7.18**).

---

## 🛠️ End-to-End Workflow

### 1. Data Cleaning & Processing (`notebooks/01_data_cleaning_and_eda.ipynb`)
* **Missing Value Treatment:**
  * **Ratings (`imdb_score`, `tmdb_score`):** Filled nulls using the **mean** since scores are fairly balanced.
  * **Popularity (`imdb_votes`, `tmdb_popularity`):** Filled nulls using the **median** to prevent extreme viral hits from skewing the values.
  * **Seasons (`seasons`):** Mapped **`MOVIE` → `0`** and **`SHOW` → `1`**.
  * **Metadata:** Filled missing `description` with an empty string (`""`), `age_certification` with `"Not rated"`, and `imdb_id` with `"Unknown"`.
* **Regex List Parsing:** Used **Regular Expressions (Regex)** to convert stringified lists in `genres` and `production_countries` (e.g., `"['comedy', 'romance']"`) into clean Python lists (for ML model) and exploded tables for EDA and Power BI.

### 2. Feature Engineering (`notebooks/02_recommender_model.ipynb`)
To allow the clustering model to compare text, categories, and numbers fairly on the same scale:
* **Content Type (`type`):** Applied **One-Hot Encoding** (`MOVIE` vs. `SHOW`).
* **Multi-Label Categories (`genres`, `production_countries`):** Applied **Multi-Hot Encoding** so multi-genre titles are represented accurately.
* **Plot Summaries (`description`):** Applied **TF-IDF Vectorization** to capture key themes and keywords.
* **Standard Numeric Features (`release_year`, `runtime`, `seasons`, `imdb_score`, `tmdb_score`):** Scaled between `0` and `1` using **Min-Max Scaling**.
* **Skewed Popularity Features (`imdb_votes`, `tmdb_popularity`):** Applied a **Log Transformation (`np.log1p`)** first to tame extreme outliers, followed by **Min-Max Scaling**.

### 3. Clustering & Model Selection
* **Cluster Shape Inspection (PCA):** A **2D PCA projection** revealed slightly oval bands with some natural overlap across genres and countries.
* **Why K-Means Over GMM & Fuzzy C-Means?** While Gaussian Mixture Models (GMM) handle oval shapes and Fuzzy C-Means handle overlapping clusters, I chose **K-Means** as a practical trade-off:
  1. **Speed & Simplicity:** Fast training, lightweight serialization, and no extra third-party clustering dependencies.
  2. **100% Catalog Coverage:** Every title is assigned to a cluster (unlike density-based models that drop niche shows as noise).
  3. **Handling Oval Bands via Higher `k`:** Selecting `k = 14` splits longer bands into tight, cohesive sub-niches.
* **Optimal `k` Selection (`k = 14`):** Evaluated `k = 2` to `40` using both the **Elbow Method (WCSS)** and **Silhouette Score** analysis, locking in **`k = 14`** where cluster cohesion peaked.

### 4. Web Application & Poster API (`app.py`)
* **Interactive Interface:** Built with **Streamlit**, enabling users to select any show or movie, filter recommendations by format (`All`, `SHOW`, `MOVIE`) and `Minimum IMDb Score`, and read plot synopses.
* **Live Posters:** Integrated the **OMDb Free API** using each title's `imdb_id` to fetch official poster images dynamically with Streamlit caching.

---

## 🧰 Tools & Libraries
* **Language:** Python 3
* **Data Manipulation & NLP:** Pandas, NumPy, Regular Expressions (Regex), Scikit-Learn (TF-IDF, Scalers, PCA, K-Means), Joblib
* **Visualization:** Matplotlib, Seaborn
* **Deployment & APIs:** Streamlit, Requests, OMDb API
* **Environment:** VS Code / Jupyter Notebook

---

## 📂 Repository Structure
```text
├── data/
│   └── processed/
│       └── clustered_titles.csv      # Cleaned dataset with assigned K-Means cluster labels
├── models/
│   └── recommender_artifacts.joblib  # Saved K-Means model, scalers, and encoders
├── notebooks/
│   ├── 01_data_cleaning_and_eda.ipynb
│   └── 02_recommender_model.ipynb
├── app.py                            # Deployed Streamlit recommender web app
├── requirements.txt                  # Python dependencies for Streamlit Cloud
└── README.md                         # Project documentation
```

---

## 💻 How to Run Locally
1. **Clone the repository:**
   ```bash
   git clone https://github.com/snehamayeecoding/RokutenViki_Movies_Dramas_Analysis02
   cd RakutenViki_Movies_Dramas_Analysis02
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

---

## 🚀 Future Scope
* **Power BI Dashboard:** Building an interactive executive report using the exported cleaned and exploded tables.

---

## 🤝 Connect with Me
* **GitHub:** [snehamayeecoding](https://github.com/snehamayeecoding)
* **LinkedIn:** [Snehamayee Behera](https://www.linkedin.com/in/snehamayee-behera-data)
