import os



class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///result.db"
    SECRET_KEY = os.path.join('SECRET_KEY') or 'super-secret-key'
    SQLALCHEMY_TRACK_MODIFICATIONS = False



