import json
import re
import subprocess
import sys
import urllib.request
import os

from ytmusicapi import YTMusic

MUSIC_DIR = "/music"
ASSETS_DIR = "/assets"
DATA_DIR = "/data"

ytmusic = YTMusic()


# download a file by making a request and writing it to the designated path
# pass url and the destination path with file name to save
def download_file(url, destination):
    request = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(request,timeout=30) as response:
        with open(destination,"wb") as file:
            file.write(response.read())
    print("done")

def download_album_art(img_url, destination):
    urllib.request.urlretrieve(img_url, "assets/"+destination)

def main(name):
    search_results = ytmusic.search(name, filter="songs")
    song = search_results[0]

    download_album_art(song["thumbnails"][-1]["url"].replace("=w120-h120-l90-rj","=w1200-h1200-l90-rj"),song["title"]+".jpg")
    return song
