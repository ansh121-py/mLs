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
    song = download.main(song_name)
    id = song["videoId"]
    title = song["title"]
    artists = [artist["name"] for artist in song["artists"]]
    artist_ids = [artist["id"] for artist in song["artists"]]
    album = song["album"]["name"]
    album_id = song["album"]["id"]
    duration = song["duration_seconds"]
    explicit = song["isExplicit"]
    category = song["category"]
    album_art_url = song["thumbnails"][-1]["url"]
    
    response = {
        "id": id,
        "title": title,
        "artists": artists,
        "artist_ids": artist_ids,
        "album": album,
        "album_id": album_id,
        "duration": duration,
        "explicit": explicit,
        "category": category,
        "album_art_url": album_art_url
    }
    return response
