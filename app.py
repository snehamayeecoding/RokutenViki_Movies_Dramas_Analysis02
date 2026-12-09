import streamlit as st
import pandas as pd
import joblib
import requests
import re

# 1. Setting up the page
st.set_page_config(
    page_title="Rakuten Viki Recommender",
    page_icon="🎬",
    layout="wide"
)

# 2. Loading the data & model artifacts 
@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/clustered_titles.csv")
    df['description'] = df['description'].fillna("No description available")
    df['genres_clean'] = df['genres'].astype(str).str.strip("[]").str.replace("'", "", regex=False)
    df['countries_clean'] = df['production_countries'].astype(str).str.strip("[]").str.replace("'", "", regex=False)
    return df

@st.cache_resource
def load_artifacts():
    return joblib.load("models/recommender_artifacts.joblib")

@st.cache_data(show_spinner=False)
def get_poster_url(imdb_id):
    if pd.isna(imdb_id) or not str(imdb_id).startswith("tt"):
        return None
    try:
        api_key = "3af0a5f"
        url = f"http://omdbapi.com/?i={str(imdb_id).strip()}&apikey={api_key}"
        res = requests.get(url, timeout=5).json()
        poster = res.get("Poster")
        if poster and poster != "N/A":
            return poster
    except Exception:
        return None
    return None


df = load_data()
artifacts = load_artifacts()

# 3. Header
st.title("🎬 Rakuten Viki Movies & Dramas Recommender")
st.markdown("Select a movie or TV show you enjoyed, and our **K-Means Machine Learning Model** will recommend similar titles based on genres, plot, country, era, and viewer ratings.")

# 4. Sidebar Filters
st.sidebar.header("Filter Recommendations")
type_filter = st.sidebar.radio("Format:", ["All", "SHOW", "MOVIE"])
min_imdb = st.sidebar.slider("Minimum IMDb Score:", min_value=0.0, max_value=10.0, value=6.0, step=0.1)
top_n = st.sidebar.slider("Number of Recommendations:", min_value=3, max_value=15, value=6)

# 5. Main Title Selector
title_list = sorted(df['title'].dropna().unique().tolist())
default_idx = title_list.index("Scarlet Heart") if "Scarlet Heart" in title_list else 0
selected_title = st.selectbox("Choose a title you like:", title_list, index=default_idx)

# Display details of the selected show
selected_row = df[df['title'] == selected_title].iloc[0]
st.info(
    f"**Selected:** {selected_row['title']} ({int(selected_row['release_year'])}) | "
    f"**Type:** {selected_row['type']} | **IMDb:** {selected_row['imdb_score']:.1f} | "
    f"**Genres:** {selected_row['genres_clean'] or 'N/A'} | **Country:** {selected_row['countries_clean'] or 'N/A'}"
)


# 6. Generate & Display Recommendations
if st.button("Get Recommendations", type="primary"):
    target_cluster = selected_row['cluster']

    recs = df[
        (df['cluster'] == target_cluster) &
        (df['title'] != selected_title) &
        (df['imdb_score'] >= min_imdb)
    ]

    if type_filter != "All":
        recs = recs[recs['type'] == type_filter]

    recs = recs.sort_values(by='imdb_score', ascending=False).head(top_n)

    st.subheader(f"Top {len(recs)} Recommendations Similar to *{selected_title}*")

    if recs.empty:
        st.warning("No matches found with your current sidebar filters. Try lowering the minimun IMDb score or selecting 'All' formats.")
    else:
        for _, row in recs.iterrows():
            with st.container(border=True):
                col_img, col1, col2 = st.columns([1, 3.5, 1])
                with col_img:
                    poster_url = get_poster_url(row['imdb_id'])
                    if poster_url:
                        st.image(poster_url, use_container_width=True)
                    else:
                        st.markdown("🎬 *No Poster*")
                with col1:
                    st.markdown(f"### {row['title']} ({int(row['release_year'])})")
                    st.caption(f"**{row['type']}** | **Country:** {row['countries_clean'] or 'N/A'} | **Genres:** {row['genres_clean'] or 'N/A'}")
                    st.write(row['description'])
                with col2:
                    st.metric("IMDb Score", f"⭐ {row['imdb_score']:.1f}")
                    if pd.notna(row['imdb_id']) and str(row['imdb_id']).startswith("tt"):
                        st.link_button("View on IMDb", f"https://imdb.com/title/{row['imdb_id']}/")

