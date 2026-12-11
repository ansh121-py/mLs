from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import json
import os
import download

import dataManagement

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("web/index.html",media_type="text/html")

@app.get("/covers/")
def home():
    return FileResponse("web/covers.html",media_type="text/html")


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

@app.get("/api/music/")
async def send_music(song_id: str):
    path = dataManagement.get_song(song_id)["music_path"]
    return FileResponse(path, media_type="audio/mpeg")

@app.get("/api/albumcover/")
async def send_music(song_id: str):
    path = dataManagement.get_song(song_id)["albumcover_path"]
    return FileResponse(path, media_type="image/jpeg")