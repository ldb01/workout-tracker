from fastapi import FastAPI
from app.database import SessionLocal, engine, Base
from app.models import User
import app.models

app = FastAPI()

# create tables
Base.metadata.create_all(bind=engine)


@app.get("/")
async def root():
    return {"message": "Hello World"}


# CREATE USER
@app.post("/users")
def create_user(username: str):
    db = SessionLocal()

    user = User(username=username)

    db.add(user)
    db.commit()
    db.refresh(user)

    db.close()

    return user


# GET ALL USERS
@app.get("/users")
def get_users():
    db = SessionLocal()

    users = db.query(User).all()

    db.close()

    return users