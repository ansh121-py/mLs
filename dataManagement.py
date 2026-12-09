import sqlite3
import os
import json

def insert_song(response):
    with sqlite3.connect("data/songs.db") as songs:
        cursor = songs.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS songs(id TEXT PRIMARY KEY, title TEXT, artists TEXT, artist_ids TEXT, album TEXT, album_id TEXT, duration INTEGER, explicit BOOLEAN, category TEXT)")

        data = response.copy()

        data["artists"] = json.dumps(data.get("artists", []) )
        data["artist_ids"] = json.dumps(data.get("artist_ids", []) )
        
        cursor.execute("INSERT OR IGNORE INTO songs(id, title, artists, artist_ids, album, album_id, duration, explicit, category) VALUES (:id, :title, :artists, :artist_ids, :album, :album_id, :duration, :explicit, :category)",data,)
    songs.close()
    print("done")
    return None