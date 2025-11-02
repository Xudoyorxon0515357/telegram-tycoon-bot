from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

db = {}  # простая база в RAM


class User(BaseModel):
    user_id: int


@app.post("/start")
def start(user: User):
    uid = user.user_id
    if uid not in db:
        db[uid] = {"balance": 0, "clicks": 0}
    return {"status": "ok"}


@app.post("/balance")
def balance(user: User):
    uid = user.user_id
    if uid not in db:
        db[uid] = {"balance": 0, "clicks": 0}
    return {"balance": db[uid]["balance"]}


@app.post("/work")
def work(user: User):
    uid = user.user_id
    if uid not in db:
        db[uid] = {"balance": 0, "clicks": 0}
    db[uid]["balance"] += 1
    return {"balance": db[uid]["balance"]}


@app.post("/click")
def click(user: User):
    uid = user.user_id
    if uid not in db:
        db[uid] = {"balance": 0, "clicks": 0}
    db[uid]["clicks"] += 1

    bonus = False
    if db[uid]["clicks"] >= 10:
        db[uid]["clicks"] = 0
        db[uid]["balance"] += 5
        bonus = True

    return {"balance": db[uid]["balance"], "bonus": bonus}


@app.post("/bonus")
def bonus(user: User):
    uid = user.user_id
    if uid not in db:
        db[uid] = {"balance": 0, "clicks": 0}
    db[uid]["balance"] += 5
    return {"balance": db[uid]["balance"]}
