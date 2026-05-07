from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'

db = SQLAlchemy(app)

# ================= MODEL =================

class Movie(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    movie_name = db.Column(
        db.String(200),
        nullable=False
    )

    review = db.Column(
        db.Text,
        nullable=False
    )

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    def __repr__(self):
        return self.movie_name

# ================= ROUTES =================

@app.route('/')
def home():

    movies = Movie.query.order_by(
        Movie.created_at.desc()
    ).all()

    return render_template(
        'movies.html',
        movies=movies
    )

@app.route('/add-movie', methods=['GET', 'POST'])
def add_movie():

    if request.method == 'POST':

        movie_name = request.form['movie_name']
        review = request.form['review']
        rating = request.form['rating']

        movie = Movie(
            movie_name=movie_name,
            review=review,
            rating=rating
        )

        db.session.add(movie)
        db.session.commit()

        return redirect('/')

    return render_template('add_movie.html')

@app.route('/delete/<int:id>')
def delete_movie(id):

    movie = Movie.query.get_or_404(id)

    db.session.delete(movie)
    db.session.commit()

    return redirect('/')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_movie(id):

    movie = Movie.query.get_or_404(id)

    if request.method == 'POST':

        movie.movie_name = request.form['movie_name']
        movie.review = request.form['review']
        movie.rating = request.form['rating']

        db.session.commit()

        return redirect('/')

    return render_template(
        'update_movie.html',
        movie=movie
    )

# ================= MAIN =================

if __name__ == '__main__':

    with app.app_context():
        db.create_all()

    app.run(debug=True)
