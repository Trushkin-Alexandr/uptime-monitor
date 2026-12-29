from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker 
from dotenv import load_dotenv
import os


class Base(DeclarativeBase):
    pass

load_dotenv()

database_url = str(os.environ["DATABASE_URL"])
engine = create_engine(database_url, echo=False)

SessionLocal = sessionmaker(bind=engine)

def get_db():
    with SessionLocal() as db:
        yield db