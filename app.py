import streamlit as st
import pandas as pd
import pickle
import requests

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movie=[]
    for i in movie_list:
        recommended_movie.append(movies.iloc[i[0]].title)
    return recommended_movie

def fetch_poster(movie):

    movie_pages = {
        "Aliens": "Aliens_(film)",
        "Independence Day": "Independence_Day_(1996_film)"
    }

    page_name = movie_pages.get(movie, movie.replace(" ", "_"))

    url = "https://en.wikipedia.org/api/rest_v1/page/summary/" + page_name

    headers = {
        "User-Agent": "MovieRecommenderSystem/1.0"
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)

        if response.status_code == 200:
            data = response.json()
            return data.get("thumbnail", {}).get("source")

    except Exception as e:
        print(e)

    return None


movies_list=pickle.load(open('movie.pkl','rb'))
movies_list=movies_list['title'].values
movie_dict=pickle.load(open('movie.pkl','rb'))
movies=pd.DataFrame(movie_dict)
st.title('Movie Recommender System')

similarity=pickle.load(open('similarity.pkl','rb'))
selected_movie_name = st.selectbox(
    'Select a movie to get recommendations:',
    movies_list
)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)

    cols = st.columns(5)

    for i, col in enumerate(cols):
        with col:
            st.text(recommendations[i])

            poster = fetch_poster(recommendations[i])

            if poster:
                st.image(poster, width=130)
            else:
                st.write("Poster not available")



url = "https://raw.githubusercontent.com"

try:
    response = requests.get(url, timeout=10)
    print("Connection status:", response.status_code)
except Exception as e:
    print("Connection error:", e)

url = "https://en.wikipedia.org/api/rest_v1/page/summary/Avatar_(2009_film)"

headers = {
    "User-Agent": "MovieRecommenderSystem/1.0 (your-public-project-page)"
}

try:
    response = requests.get(url, headers=headers, timeout=10)

    print("Status:", response.status_code)

    if response.status_code == 200:
        data = response.json()
        print("Image:", data.get("thumbnail", {}).get("source"))
    else:
        print("Error:", response.text[:300])

except Exception as e:
    print("Error:", e)