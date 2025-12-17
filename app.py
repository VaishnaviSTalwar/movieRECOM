from flask import Flask, render_template, request
import random

app = Flask(__name__)

movies = {
    "Action": [
        {"title": "John Wick", "poster": "https://image.tmdb.org/t/p/w500/fZPSd91yGE9fCcCe6OoQr6E3Bev.jpg"},
        {"title": "Mad Max", "poster": "https://image.tmdb.org/t/p/w500/8tZYtuWezp8JbcsvHYO0O46tFbo.jpg"},
        {"title": "Avengers", "poster": "https://image.tmdb.org/t/p/w500/RYMX2wcKCBAr24UyPD7xwmjaTn.jpg"}
    ],
    "Comedy": [
        {"title": "3 Idiots", "poster": "https://image.tmdb.org/t/p/w500/66A9MqXOyVFCssoloscw79z8Tew.jpg"},
        {"title": "The Hangover", "poster": "https://image.tmdb.org/t/p/w500/uluhlXubGu1VxU63X9VHCLWDAYP.jpg"},
        {"title": "Jumanji", "poster": "https://image.tmdb.org/t/p/w500/pSgXKPU5h6U89ipF7HBYajvYt7j.jpg"}
    ],
   
    "Drama": [
    {"title": "Forrest Gump", "poster": "https://image.tmdb.org/t/p/w500/saHP97rTPS5eLmrLQEcANmKrsFl.jpg"},
    {"title": "Titanic", "poster": "https://image.tmdb.org/t/p/w500/9xjZS2rlVxm8SFx8kPC3aIGCOYQ.jpg"},
    {"title": "The Pursuit of Happyness", "poster": "https://image.tmdb.org/t/p/w500/f6l9rghSHORkWLurUGJhaKAiyjY.jpg"}
]
}


@app.route('/', methods=['GET', 'POST'])
def home():
    recommended_movie = None
    selected_genre = None

    if request.method == 'POST':
        selected_genre = request.form.get('genre')

        available_movies = movies.get(selected_genre, [])

        if available_movies:
            count = min(3, len(available_movies))
            recommended_movie = random.sample(available_movies, count)

    return render_template(
        "index.html",
        movie=recommended_movie,
        genre=selected_genre
)
if __name__ == "__main__":
    app.run(debug=True)
