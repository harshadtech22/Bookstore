from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# ==========================================
# DATABASE CONFIGURATION
# ==========================================
# Replace the string below with your Cloud PostgreSQL URL.
# If you leave it as sqlite:///local.db, it will just run locally for testing.
CLOUD_DB_URL = os.environ.get('DATABASE_URL', 'sqlite:///local_bookstore.db')

# Fix for older postgres URI formats if deploying on some platforms
if CLOUD_DB_URL.startswith("postgres://"):
    CLOUD_DB_URL = CLOUD_DB_URL.replace("postgres://", "postgresql://", 1)

app.config['SQLALCHEMY_DATABASE_URI'] = CLOUD_DB_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ==========================================
# DATABASE MODEL (Replaces CREATE TABLE)
# ==========================================
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(200), nullable=False)
    year = db.Column(db.Integer)
    isbn = db.Column(db.String(50))

# Create tables if they don't exist
with app.app_context():
    db.create_all()

# ==========================================
# ROUTES (Replaces Tkinter Button Commands)
# ==========================================

# READ (View all)
@app.route('/')
def index():
    books = Book.query.all()
    return render_template('index.html', books=books)

# CREATE (Add entry)
@app.route('/add', methods=['POST'])
def add_book():
    title = request.form.get('title')
    author = request.form.get('author')
    year = request.form.get('year')
    isbn = request.form.get('isbn')

    new_book = Book(title=title, author=author, year=year, isbn=isbn)
    db.session.add(new_book)
    db.session.commit()
    return redirect(url_for('index'))

# UPDATE
@app.route('/update/<int:id>', methods=['POST'])
def update_book(id):
    book = Book.query.get_or_404(id)
    book.title = request.form.get('title')
    book.author = request.form.get('author')
    book.year = request.form.get('year')
    book.isbn = request.form.get('isbn')
    db.session.commit()
    return redirect(url_for('index'))

# DELETE
@app.route('/delete/<int:id>')
def delete_book(id):
    book_to_delete = Book.query.get_or_404(id)
    db.session.delete(book_to_delete)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)