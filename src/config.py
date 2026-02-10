import os

class Config:
    DB_HOST = os.getenv('DB_HOST', 'db')
    DB_USER = os.getenv('DB_USER', 'user_gt')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'password_gt')
    DB_NAME = os.getenv('DB_NAME', 'gametracker')
    