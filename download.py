import json
import re
import subprocess
import sys
import urllib.request
import os
import yt_dlp

from ytmusicapi import YTMusic

import dataManagement

MUSIC_DIR = "music/"
ASSETS_DIR = "assets/"
DATA_DIR = "data/"

ytmusic = YTMusic()

os.makedirs(MUSIC_DIR,exist_ok=True)
os.makedirs(ASSETS_DIR,exist_ok=True)
os.makedirs(DATA_DIR,exist_ok=True)


# download a file by making a request and writing it to the designated path
# pass url and the destination path with file name to save
def download_file(url, destination):
    request = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(request,timeout=30) as response:
        with open(destination,"wb") as file:
            file.write(response.read())
    print("done")

def download_song(id,name):
    path = MUSIC_DIR + str(name) + ".mp3"
    if os.path.exists(path):
        return None
    
    yt_dlp_options = {
        "format" : "bestaudio/best",
        "paths" : {"home" : MUSIC_DIR},
        "outtmpl" : f"{name}.%(ext)s",
        "noplaylist" : True,
        "postprocessors" : [{
            "key" : "FFmpegExtractAudio",
            "preferredcodec" : "mp3",
            "preferredquality" : "0"
        }]
    }

    with yt_dlp.YoutubeDL(yt_dlp_options) as ytdlp:
        ytdlp.download("https://www.youtube.com/watch?v=" + id)

def download_album_art(img_url, destination):
    if os.path.exists(destination):
        return None
    urllib.request.urlretrieve(img_url, ASSETS_DIR+destination)

def main(name):
    search_results = ytmusic.search(name, filter="songs")
    song = search_results[0]

    id = song["videoId"]
    title = song["title"]
    artists = [artist["name"] for artist in song["artists"]]
    artist_ids = [artist["id"] for artist in song["artists"]]
    album = song["album"]["name"]
    album_id = song["album"]["id"]
    duration = song["duration_seconds"]
    explicit = song["isExplicit"]
    category = song["category"]
    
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
        "albumcover_path" : ASSETS_DIR + title + ".jpg",
        "music_path" : MUSIC_DIR + title + ".mp3"
    }


    
    download_song(id, title)
    download_album_art(song["thumbnails"][-1]["url"].replace("=w120-h120-l90-rj","=w1200-h1200-l90-rj"),title+".jpg")
    dataManagement.insert_song(response)
    return response
