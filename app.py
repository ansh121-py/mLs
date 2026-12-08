from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import json
import os

app = FastAPI()


@app.get("/")
def home():
    print("Home")
    return "Home"

