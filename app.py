from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String
import os

app = Flask(__name__)


# CREATE DATABASE


class Base(DeclarativeBase):
    pass

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DB_URI", "sqlite:///database.db")

# Create the extension
db = SQLAlchemy(model_class=Base)
# initialise the app with the extension
db.init_app(app)



@app.route("/")
def index():
    return render_template("p1.html")


class Message(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(
        String(250), nullable=False)
    email: Mapped[str] = mapped_column(String(250), nullable=False)
    subject: Mapped[float] = mapped_column(String(250), nullable=False)
    message: Mapped[str] = mapped_column(String(250), nullable=False)


# Create table schema in the database. Requires application context.
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    # READ ALL RECORDS
    # Construct a query to select from the database. Returns the rows in the database
    result = db.session.execute(db.select(Message).order_by(Message.name))
    # Use .scalars() to get the elements rather than entire rows from the database
    all_message = result.scalars().all()
    return render_template("p1.html", books=all_message)
@app.route('/add')
def pull():
    return render_template("Contact.html")


@app.route("/Contact", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        # CREATE RECORD
        new_message = Message(
            name=request.form["name"],
            email=request.form["email"],
            subject=request.form["subject"],
            message=request.form["message"]
        )
        db.session.add(new_message)
        db.session.commit()
        return redirect(url_for('success'))
    return render_template("Contact.html")

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=False)
