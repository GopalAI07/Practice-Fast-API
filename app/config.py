import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    ORIGINS=os.getenv("ORIGINS")
    SECRET_KEY=os.getenv("SECRET_KEY")
    DB_URL=os.getenv("sqlite:///.test.db")

setting=Settings