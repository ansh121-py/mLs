from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import json
import os
import download

import dataManagement

app = FastAPI()


@app.get("/")
def home():
    print("Home")
    return "Home"

@app.get("/api/addsong/")
async def add_song(song_name: str):
    response = download.main(song_name)
    return response 
@app.get("/api/songs/")
async def get_songs_list():
    return dataManagement.get_songs()

@app.get("/api/song/")
async def get_song(song_id: str):
    return dataManagement.get_song(song_id)
