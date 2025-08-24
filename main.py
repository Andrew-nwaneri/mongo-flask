from flask import Flask, url_for, request, redirect, render_template
from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length
from flask_bootstrap import Bootstrap5
import os
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Integer, String, Float
from sqlalchemy.orm import mapped_column, Mapped, Relationship, DeclarativeBase
from flask_login import LoginManager, login_required, login_user, logout_user, UserMixin, current_user
import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017")
print(client.list_database_names())
mydb = client["userdata"]
collection = mydb["python_developers"]
mydict = {"name": "Andre", "gender": "male", "location": "Nigeria"}
out = collection.insert_one(mydict)
# .insert_many() for more than one document
print(out.inserted_id)
# print(out.inserted_ids) for more than one


app = Flask(__name__)
Bootstrap5(app)
login_manager =  LoginManager()
login_manager.init_app(app)

class Base(DeclarativeBase):
    pass
@login_manager.user_loader
def load_user(user_id):
    return db.get_or_404(User, user_id)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DB_STORE", "sqlite:///users.db")
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
db = SQLAlchemy(model_class=Base)
db.init_app(app)

class User(UserMixin, db.Model):
    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    user: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String, nullable=False)

class Register(FlaskForm):
    name = StringField("Full Name", validators=[DataRequired()])
    mail = StringField("email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=10)])
    confirm_password = PasswordField("Password", validators=[DataRequired(), Length(min=10)])
    submit = SubmitField("Submit")


class Login(FlaskForm):
    mail = StringField("email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=10)])
    submit = SubmitField("Submit")

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)