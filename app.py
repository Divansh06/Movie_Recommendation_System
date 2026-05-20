import streamlit as st
import pickle
import requests

# ---- PAGE CONFIG ----
st.set_page_config(
    page_title="CineMatch",
    page_icon="🎬",
    layout="wide"
)

# ---- CUSTOM CSS ----
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;900&display=swap');

* { font-family: 'Outfit', sans-serif; }

.stApp {
    background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    color: white;
}

.hero {
    text-align: center;
    padding: 3rem 0 2rem 0;
}

.hero h1 {
    font-size: 4rem;
    font-weight: 900;
    background: linear-gradient(90deg, #f72585, #7209b7, #4361ee, #4cc9f0);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
}

.hero p {
    color: #888;
    font-size: 1.2rem;
    font-weight: 300;
}

.movie-card {
    background: rgba(255,255,255,0.05);
    border-radius: 16px;
    padding: 12px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.1);
    transition: all 0.3s ease;
    backdrop-filter: blur(10px);
}

.movie-card:hover {
    transform: translateY(-8px);
    border-color: #f72585;
    background: rgba(247,37,133,0.1);
}

.movie-title {
    color: white;
    font-size: 0.85rem;
    font-weight: 600;
    margin-top: 10px;
    line-height: 1.3;
}

.recommend-btn {
    display: flex;
    justify-content: center;
    margin: 1.5rem 0;
}

div.stButton > button {
    background: linear-gradient(90deg, #f72585, #7209b7);
    color: white;
    border: none;
    padding: 0.8rem 3rem;
    border-radius: 50px;
    font-size: 1.1rem;
    font-weight: 700;
    font-family: 'Outfit', sans-serif;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 20px rgba(247,37,133,0.4);
}

div.stButton > button:hover {
    transform: scale(1.05);
    box-shadow: 0 8px 30px rgba(247,37,133,0.6);
}

div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    border-radius: 12px !important;
    color: white !important;
    font-family: 'Outfit', sans-serif !important;
}

.section-title {
    font-size: 1.5rem;
    font-weight: 700;
    color: white;
    margin: 2rem 0 1rem 0;
    padding-left: 0.5rem;
    border-left: 4px solid #f72585;
}

.tag {
    display: inline-block;
    background: rgba(247,37,133,0.2);
    color: #f72585;
    padding: 2px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    margin-bottom: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---- LOAD DATA ----
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ---- POSTER FUNCTION ----
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("TMDB_API_KEY")

def get_poster(movie_id):
    try:
        url = "https://api.themoviedb.org/3/movie/{}?api_key={}".format(movie_id, API_KEY)
        data = requests.get(url, timeout=15).json()
        if 'poster_path' in data and data['poster_path']:
            return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        return "https://via.placeholder.com/500x750?text=No+Poster"
    except:
        return "https://via.placeholder.com/500x750?text=No+Poster"
# ---- RECOMMEND FUNCTION ----
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),
                         key=lambda x: x[1],
                         reverse=True)[1:6]
    recommended_movies = []
    recommended_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(get_poster(movie_id))
    return recommended_movies, recommended_posters

# ---- HERO SECTION ----
st.markdown("""
<div class="hero">
    <h1>🎬 CineMatch</h1>
    <p>Discover movies you'll love — powered by ML</p>
</div>
""", unsafe_allow_html=True)

# ---- DIVIDER ----
st.markdown("---")

# ---- SEARCH SECTION ----
col_left, col_mid, col_right = st.columns([1, 2, 1])

with col_mid:
    st.markdown('<p style="color:#aaa; font-size:1rem; margin-bottom:8px;">🎯 Choose a movie you like:</p>', 
                unsafe_allow_html=True)
    selected_movie = st.selectbox("", movies['title'].values, label_visibility="collapsed")
    
    st.markdown('<div class="recommend-btn">', unsafe_allow_html=True)
    recommend_btn = st.button("✨ Find Similar Movies")
    st.markdown('</div>', unsafe_allow_html=True)

# ---- RESULTS ----
if recommend_btn:
    names, posters = recommend(selected_movie)
    
    st.markdown('<p class="section-title">🍿 Recommended For You</p>', 
                unsafe_allow_html=True)
    
    cols = st.columns(5)
    
    for idx, col in enumerate(cols):
        with col:
            st.markdown(f"""
            <div class="movie-card">
                <img src="{posters[idx]}" 
                     style="width:100%; border-radius:10px;" 
                     onerror="this.src='https://via.placeholder.com/500x750?text=No+Poster'">
                <div class="tag">Recommended</div>
                <p class="movie-title">{names[idx]}</p>
            </div>
            """, unsafe_allow_html=True)

# ---- FOOTER ----
st.markdown("""
<div style="text-align:center; padding:3rem 0 1rem 0; color:#444; font-size:0.85rem;">
    Built with ❤️ by <strong style="color:#f72585">Divanshu Sharma</strong> 
    · Powered by TMDB API · ML Recommendation Engine
</div>
""", unsafe_allow_html=True)