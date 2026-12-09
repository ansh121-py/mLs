from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import json
import os
import download

app = FastAPI()


@app.get("/")
def home():
    print("Home")
    return "Home"

@app.get("/songs/")
async def get_song(song_name: str):
    response = download.main(song_name)
    return response 