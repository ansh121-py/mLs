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

def download_album_art():
    print("Downloaded")

def main(name):
    search_results = ytmusic.search(name, filter="songs", limit=1)
    print(search_results[0])
    return search_results[0]

