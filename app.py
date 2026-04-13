import jwt

from datetime import datetime, timedelta

from flask import request, jsonify

from flask import Flask, render_template

from flask_sqlalchemy import SQLAlchemy

from flask_migrate import Migrate

from config import Config

from models import db, User, Skill, UserSkill, Course, CourseVector

from api import api

 

app = Flask(__name__)

app.config.from_object(Config)

app.register_blueprint(api)

 

db.init_app(app)

migrate = Migrate(app, db)

 



@app.route('/')

@app.route('/login')

def login():

    return render_template('login.html')

 

 


@app.route('/register')

def register():

    return render_template('register.html')

 

 



@app.route('/courses')

def courses():

    return render_template('courses.html')

 

 

# Course details page

@app.route('/course-details')

def course_details():

    return render_template('course-details.html')

 

 

# Recommendations page

@app.route('/recommendations')

def recommendations():

    return render_template('recommendations.html')

 

 

# Profile page

@app.route('/profile')

def profile():

    return render_template('profile.html')

 

 

# =========================

# Run App

# =========================

 

if __name__ == '__main__':

    app.run(debug=True)

 