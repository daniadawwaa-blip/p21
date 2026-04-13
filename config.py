import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'postgresql://dania:123456@localhost/course_app_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'secret123'