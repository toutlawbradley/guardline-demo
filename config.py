import os

DEBUG = True
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///app.db")
