# Import necessary libraries
import sqlite3
import os
import json

# Function to insert song data into the database
def insert_song(response):
    with sqlite3.connect("data/songs.db") as songs:
        cursor = songs.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS songs(id TEXT PRIMARY KEY, title TEXT, artists TEXT, artist_ids TEXT, album TEXT, album_id TEXT, duration INTEGER, explicit BOOLEAN, category TEXT, albumcover_path TEXT, music_path TEXT)")

        data = response.copy()

        data["artists"] = json.dumps(data.get("artists", []) )
        data["artist_ids"] = json.dumps(data.get("artist_ids", []) )
        
        cursor.execute("INSERT OR IGNORE INTO songs(id, title, artists, artist_ids, album, album_id, duration, explicit, category, albumcover_path, music_path) VALUES (:id, :title, :artists, :artist_ids, :album, :album_id, :duration, :explicit, :category, :albumcover_path, :music_path)",data,)
    songs.close()
    print("Successfully inserted song into database")
    return None

def get_song(song_id):
    with sqlite3.connect("data/songs.db") as songs:
        songs.row_factory = sqlite3.Row
        cursor = songs.cursor()

        cursor.execute("SELECT * FROM songs WHERE id = ?" ,(song_id,))
        song = cursor.fetchone()
        song = dict(song)
        song["artists"] = json.loads(song["artists"]) if song["artists"] else []
        song["artist_ids"] = json.loads(song["artist_ids"]) if song["artist_ids"] else []

        return song

def get_songs():
    with sqlite3.connect("data/songs.db") as songs:
        songs.row_factory = sqlite3.Row
        cursor = songs.cursor()
        
        cursor.execute("SELECT * FROM songs")

        songslist = cursor.fetchall()

        result = []
        for song in songslist:
            song_dict = dict(song)
            song_dict["artists"] = json.loads(song_dict["artists"]) if song_dict["artists"] else []
            song_dict["artist_ids"] = json.loads(song_dict["artist_ids"]) if song_dict["artist_ids"] else []
            result.append(song_dict)

        return result