from fastapi import FastAPI
from app.database import SessionLocal, engine, Base
from app.models import User, Workout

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


# GET WORKOUTS BY USER
@app.get("/workouts/{user_id}")
def get_workouts(user_id: int):
    db = SessionLocal()

    workouts = db.query(Workout).filter(Workout.user_id == user_id).all()

    db.close()

    return workouts



@app.post("/workouts")
def create_workout(
    user_id: int,
    exercise: str,
    sets: int,
    reps: int,
    weight: float 
):
    db = SessionLocal()

    workout = Workout(
        user_id=user_id,
        exercise=exercise,
        sets=sets,
        reps=reps,
        weight=weight
    )

    db.add(workout)
    db.commit()
    db.refresh(workout)

    db.close()

    return workout