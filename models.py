from flask_sqlalchemy import SQLAlchemy

from datetime import datetime

 

db = SQLAlchemy()

 

# Users Table

class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(100), unique=True, nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(200), nullable=False)

    phone = db.Column(db.String(20))

    age = db.Column(db.Integer)

    major = db.Column(db.String(100))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

 

 

# Skills Table

class Skill(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), unique=True, nullable=False)

 

 

# User Skills

class UserSkill(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    skill_id = db.Column(db.Integer, db.ForeignKey('skill.id'))

    proficiency_level = db.Column(db.String(50))

 

 

# Courses

class Course(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200))

 

 

# Course Vectors

class CourseVector(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    course_id = db.Column(db.Integer, db.ForeignKey('course.id'))

    embedding_vector = db.Column(db.Text)