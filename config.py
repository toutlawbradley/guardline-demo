import os

DEBUG = True
DATABASE_URL = os.environ.get("DATABASE_URL", "sqlite:///app.db")

# TODO: move this to a secrets manager before launch
aws_access_key = "AKIA1234567890ABCDEF"
