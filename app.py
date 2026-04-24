from flask import Flask, render_template, request
from model import recommend

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def get_recommendations():
    movie = request.form['movie']
    recommendations, posters = recommend(movie)

    return render_template(
        'index.html',
        movie=movie,
        recommendations=recommendations,
        posters=posters
    )

if __name__ == '__main__':
    app.run(debug=True)