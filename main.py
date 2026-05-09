from fastapi import FastAPI
import requests

app = FastAPI()

@app.get("/")
def home():
    return {"status": "cricket API running"}

@app.get("/live/{match_id}")
def live(match_id: str):
    url = f"https://www.cricbuzz.com/api/mcenter/livescore/{match_id}"
    return requests.get(url).json()

@app.get("/comm/{match_id}")
def comm(match_id: str):
    url = f"https://www.cricbuzz.com/api/mcenter/comm/{match_id}"
    return requests.get(url).json()
