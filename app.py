import streamlit as st
import pandas as pd
import pickle
import urllib.parse

# ---------------------- Load Data ----------------------
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

# ---------------------- Recommendation Function ----------------------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

# ---------------------- Streamlit UI Setup ----------------------
st.set_page_config(page_title="Movie Recommender", layout="wide")

# ---------------------- Custom CSS Styling ----------------------
st.markdown("""
    <style>
        .main-title {
            text-align: center;
            font-size: 48px;
            font-weight: bold;
            color: #FF4B4B;
            margin-bottom: 10px;
        }
        .sub-title {
            text-align: center;
            font-size: 20px;
            color: #6c757d;
            margin-bottom: 30px;
        }
        .movie-card {
            background-color: #1a1a1a;
            padding: 15px;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.2);
            text-align: center;
            transition: 0.3s;
        }
        .movie-card:hover {
            transform: scale(1.05);
            background-color: #111;
        }
    </style>
""", unsafe_allow_html=True)

# ---------------------- Header ----------------------
st.markdown('<div class="main-title">🎬 Movie Recommender System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Get top 5 movies similar to your favorite one</div>', unsafe_allow_html=True)
st.markdown("---")

# ---------------------- Input ----------------------
selected_movie_name = st.selectbox("🎞️ Choose a movie you like:", movies['title'].values)

# ---------------------- Output ----------------------
if st.button("🔍 Recommend"):
    recommendations = recommend(selected_movie_name)

    st.markdown("### 🎯 <span style='color:#f63366'>Recommended Movies</span>", unsafe_allow_html=True)
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            movie_name = recommendations[idx]
            encoded_name = urllib.parse.quote_plus(movie_name)

            # Set poster with black bg and white text
            poster_url = (
                f"https://placehold.co/150x220"
                f"?text={encoded_name}"
                f"&font=roboto&fontSize=18"
                f"&fontWeight=bold&bgColor=000000&textColor=FFFFFF"
            )

            # Display movie card
            st.markdown(f"""
                <div class="movie-card">
                    <img src="{poster_url}" alt="{movie_name}" style="border-radius:8px; margin-bottom: 10px;">
                    <h4 style="margin-top:0px; color: white; font-weight: bold;">{movie_name}</h4>
                </div>
            """, unsafe_allow_html=True)
