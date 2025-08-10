import os

class Config:
    SECRET_KEY = 'your_secret_key'
    # Database configuration
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'data', 'data.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
